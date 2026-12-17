"""Newton minimization of an exponential objective. Runnable adaptation of Book V19, Chapter 4."""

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
parser.add_argument("--x0", type=float, default=0.0)
parser.add_argument("--tol", type=positive_float, default=1e-8)
parser.add_argument("--max-iter", type=positive_int, default=100)
args = parser.parse_args()

import importlib.util
_requirements = (('numpy', 'numpy'),)
_missing = [package for module, package in _requirements if importlib.util.find_spec(module) is None]
if _missing:
    parser.exit(2, "Missing runtime libraries. Install with: python -m pip install "
                  + " ".join(_missing) + "\n")


import numpy as np
def f(x): 
    return np.exp(x) - 3*x
def grad(x): 
    return np.exp(x) - 3
def hessian(x): 
    return np.exp(x)
x = args.x0
trace = []
tol = args.tol
max_iter = args.max_iter
for k in range(max_iter): 
    g = grad(x)
    trace.append({"iteration": k, "x": x, "objective": f(x), "gradient": g})
    h = hessian(x)
    if abs(g) < tol: 
        break
    if abs(h) < 1e-12: 
        raise ValueError("Hessian is too close to zero.")
    d = -g / h
    x = x + d
print("Optimal x: ", x)
print("Exact x: ", np.log(3))
print("Function value: ", f(x))
print("Iterations: ", k + 1)

write_trace(args.trace, trace)
