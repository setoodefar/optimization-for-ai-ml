"""Optuna TPE hyperparameter search for a Wine SVC. Runnable adaptation of Book V19, Chapter 9."""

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
parser.add_argument("--trials", type=positive_int, default=50)
parser.add_argument("--plot", action="store_true", help="show optional Plotly charts")
args = parser.parse_args()

import importlib.util
_requirements = (('optuna', 'optuna'), ('sklearn', 'scikit-learn'), ('pandas', 'pandas'))
_missing = [package for module, package in _requirements if importlib.util.find_spec(module) is None]
if _missing:
    parser.exit(2, "Missing runtime libraries. Install with: python -m pip install "
                  + " ".join(_missing) + "\n")


import optuna
optuna.logging.set_verbosity(optuna.logging.WARNING)
from sklearn.datasets import load_wine
from sklearn.model_selection import ( StratifiedKFold, cross_val_score )
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
X, y = load_wine(return_X_y=True)
cv = StratifiedKFold( n_splits=args.cv, shuffle=True, random_state=42 )
def objective(trial): 
    kernel = trial.suggest_categorical( "kernel", ["linear", "rbf"] )
    C = trial.suggest_float( "C", 1e-3, 1e3, log=True )
    if kernel == "rbf": 
        gamma = trial.suggest_float( "gamma", 1e-4, 1e1, log=True )
        svm = SVC( kernel="rbf", C=C, gamma=gamma )
    else: 
        svm = SVC(  kernel="linear", C=C )
    model = Pipeline([ ("scaler", StandardScaler()), ("svc", svm) ])
    scores = cross_val_score(  model, X, y, cv=cv,  scoring="accuracy",  n_jobs=1 )
    return scores.mean()
sampler = optuna.samplers.TPESampler(  seed=42)
study = optuna.create_study( direction="maximize", sampler=sampler)
study.optimize( objective,    n_trials=args.trials )
print("Best Parameters: ")
print(study.best_params)
print("Best CV Accuracy: ")
print(study.best_value)
results = study.trials_dataframe()
print(   results[  ["number", "value", "state"]   ].head() )
best_trial = study.best_trial
print("Best Trial Number: ")
print(best_trial.number)
print("Best Value: ")
print(best_trial.value)
print("Best Parameters: ")
print(best_trial.params)

rows = []
best = float("-inf")
for trial in study.trials:
    if trial.value is not None:
        best = max(best, trial.value)
        rows.append({"trial": trial.number + 1, "mean_cv_accuracy": trial.value,
                     "running_best_cv_accuracy": best})
write_trace(args.trace, rows)
if args.plot:
    optuna.visualization.plot_optimization_history(study).show()
    if len(rows) >= 2 and len({row["mean_cv_accuracy"] for row in rows}) > 1:
        optuna.visualization.plot_param_importances(study).show()
    else:
        print("Parameter importances need multiple completed trials with differing scores.")
