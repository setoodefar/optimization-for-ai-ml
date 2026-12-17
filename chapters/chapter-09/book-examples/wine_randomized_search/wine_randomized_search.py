"""Randomized hyperparameter search for a Wine SVC. Runnable adaptation of Book V19, Chapter 9."""

import argparse
import csv
from pathlib import Path
import math

def write_trace(path, rows):
    """Write observed values for plotting in a notebook or spreadsheet."""
    if path is None or not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def positive_int(value):
    parsed = int(value)
    if parsed < 1:
        raise argparse.ArgumentTypeError("must be at least one")
    return parsed

def positive_float(value):
    parsed = float(value)
    if not math.isfinite(parsed) or parsed <= 0:
        raise argparse.ArgumentTypeError("must be finite and positive")
    return parsed

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--trace", type=Path, help="optional CSV path")
parser.add_argument("--cv", type=positive_int, default=5)
parser.add_argument("--trials", type=positive_int, default=30)
args = parser.parse_args()

import importlib.util
_requirements = (('scipy', 'scipy'), ('sklearn', 'scikit-learn'))
_missing = [package for module, package in _requirements if importlib.util.find_spec(module) is None]
if _missing:
    parser.exit(2, "Missing runtime libraries. Install with: python -m pip install "
                  + " ".join(_missing) + "\n")


def cv_trace(name, fitted_search):
    # Candidate enumeration order is not optimizer-step convergence.
    best = float("-inf")
    rows = []
    for index, value in enumerate(fitted_search.cv_results_["mean_test_score"], 1):
        score = float(value)
        best = max(best, score)
        rows.append({"method": name, "candidate": index,
                     "mean_cv_accuracy": score, "running_best_cv_accuracy": best})
    return rows

from scipy.stats import loguniform
from sklearn.datasets import load_wine
from sklearn.model_selection import RandomizedSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
X, y = load_wine(return_X_y=True)
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("svm", SVC())
])
param_distributions = [
    {
        "svm__kernel": ["linear"],
        "svm__C": loguniform(1e-3, 1e3)
    },
    {
        "svm__kernel": ["rbf"],
        "svm__C": loguniform(1e-3, 1e3),
        "svm__gamma": loguniform(1e-4, 1e1)
    }
]
cv = StratifiedKFold(
    n_splits=args.cv,
    shuffle=True,
    random_state=42
)
random_search = RandomizedSearchCV(
    estimator=pipeline,
    param_distributions=param_distributions,
    n_iter=args.trials,
    scoring="accuracy",
    cv=cv,
    random_state=42,
    n_jobs=1,
    refit=True
)
random_search.fit(X, y)
print("Best parameters: ", random_search.best_params_)
print("Best CV accuracy: ", random_search.best_score_)

write_trace(args.trace, cv_trace("random", random_search))
