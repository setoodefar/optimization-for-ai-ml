"""شبکهٔ شرطی SVM؛ شمارش اولیه بدون کتابخانه و آموزش اختیاری روی Wine."""
import argparse
from itertools import product

C_VALUES = (.1, 1, 10, 100)
GAMMA_VALUES = (.001, .01, .1)


def candidates():
    linear = [{"svm__kernel": "linear", "svm__C": c} for c in C_VALUES]
    rbf = [{"svm__kernel": "rbf", "svm__C": c, "svm__gamma": gamma}
           for c, gamma in product(C_VALUES, GAMMA_VALUES)]
    return linear + rbf


def fit_and_evaluate():
    """مقیاس‌گذاری فقط در Pipeline؛ دادهٔ آزمون نهایی وارد جست‌وجو نمی‌شود."""
    from sklearn.datasets import load_wine
    from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import SVC

    x, y = load_wine(return_X_y=True)
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=.25, stratify=y, random_state=42,
    )
    pipeline = make_pipeline(StandardScaler(), SVC())
    # make_pipeline نام گام آخر را svc می‌گذارد؛ برچسب‌های شبکه به همان نام نگاشت می‌شوند.
    grid = [{k.replace("svm__", "svc__"): [v] for k, v in cand.items()} for cand in candidates()]
    split = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    fit = GridSearchCV(pipeline, grid, cv=split, scoring="accuracy", error_score="raise")
    fit.fit(x_train, y_train)
    assert len(fit.cv_results_["params"]) == len(grid)
    return fit.best_params_, fit.best_score_, fit.score(x_test, y_test), len(y_test)


def self_check() -> None:
    grid = candidates()
    assert len(grid) == 16 and len({tuple(sorted(x.items())) for x in grid}) == 16
    assert sum(c["svm__kernel"] == "linear" and "svm__gamma" not in c for c in grid) == 4
    assert sum(c["svm__kernel"] == "rbf" and "svm__gamma" in c for c in grid) == 12


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fit", action="store_true", help="Run the optional scikit-learn training")
    args = p.parse_args()
    self_check()
    print(f"Naive combinations: {len(C_VALUES) * 2 * len(GAMMA_VALUES)}")
    print(f"Valid combinations: {len(candidates())}; 4 linear + 12 RBF")
    if args.fit:
        params, validation, test, n_test = fit_and_evaluate()
        print(f"Selected from validation: {params}")
        print(f"Mean CV accuracy: {validation:.4f}; held-out accuracy: {test:.4f} (n={n_test})")
