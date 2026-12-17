"""Multi-start gradient descent on Himmelblau. Runnable adaptation of Book V19, Chapter 6."""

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
parser.add_argument("--lr", type=positive_float, default=0.001)
parser.add_argument("--tol", type=positive_float, default=1e-8)
parser.add_argument("--max-iter", type=positive_int, default=50000)
args = parser.parse_args()

import importlib.util
_requirements = (('numpy', 'numpy'),)
_missing = [package for module, package in _requirements if importlib.util.find_spec(module) is None]
if _missing:
    parser.exit(2, "Missing runtime libraries. Install with: python -m pip install "
                  + " ".join(_missing) + "\n")


import numpy as np

trace = []
def himmelblau(x): 
    a = x[0]**2 + x[1] - 11
    b = x[0] + x[1]**2 - 7
    return a**2 + b**2
def grad_himmelblau(x): 
    a = x[0]**2 + x[1] - 11
    b = x[0] + x[1]**2 - 7
    dx = 4*x[0]*a + 2*b
    dy = 2*a + 4*x[1]*b
    return np.array([dx, dy])
def gradient_descent(
    x0,
    lr=0.001,
    max_iter=50000,
    tol=1e-8,
    start_id=0
): 
    x = np.array(x0, dtype=float)
    for k in range(max_iter): 
        g = grad_himmelblau(x)
        if args.trace is not None:
            trace.append({"start": start_id, "iteration": k, "x1": float(x[0]), "x2": float(x[1]),
                          "objective": float(himmelblau(x)), "grad_norm": float(np.linalg.norm(g))})
        if np.linalg.norm(g) < tol: 
            break
        x = x - lr*g
    return x, himmelblau(x), k + 1
starts = [
    [0, 0],
    [4, 4],
    [-4, 4],
    [-4, -4],
    [4, -4]
]
for start_id, start in enumerate(starts, 1): 
    solution, value, iterations = gradient_descent(start, lr=args.lr, max_iter=args.max_iter, tol=args.tol, start_id=start_id)
    print("Initial point: ", start)
    print("Solution: ", solution)
    print("Objective: ", value)
    print("Iterations: ", iterations)
    print("-" * 30)

write_trace(args.trace, trace)
