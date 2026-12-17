"""Conditional grid search for a Wine SVC. Runnable adaptation of Book V19, Chapter 9."""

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
args = parser.parse_args()

import importlib.util
_requirements = (('sklearn', 'scikit-learn'),)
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

from sklearn.datasets import load_wine
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
# Load dataset
X, y = load_wine(return_X_y=True)
# Build a pipeline
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("svm", SVC())
])
# Conditional search space
param_grid = [
    {
        "svm__kernel": ["linear"],
        "svm__C": [0.1, 1, 10, 100]
    },
    {
        "svm__kernel": ["rbf"],
        "svm__C": [0.1, 1, 10, 100],
        "svm__gamma": [0.001, 0.01, 0.1]
    }
]
cv = StratifiedKFold(
    n_splits=args.cv,
    shuffle=True,
    random_state=42
)
grid_search = GridSearchCV(
    estimator=pipeline,
    param_grid=param_grid,
    scoring="accuracy",
    cv=cv,
    n_jobs=1,
    refit=True
)
grid_search.fit(X, y)
print("Best parameters: ", grid_search.best_params_)
print("Best CV accuracy: ", grid_search.best_score_)

write_trace(args.trace, cv_trace("grid", grid_search))
