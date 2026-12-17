"""BFGS and L-BFGS-B on Rosenbrock. Runnable adaptation of Book V19, Chapter 4."""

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
parser.add_argument("--x0", nargs=2, type=float, default=[-1.2, 1.0])
parser.add_argument("--max-iter", type=positive_int, default=2000)
args = parser.parse_args()

import importlib.util
_requirements = (('numpy', 'numpy'), ('scipy', 'scipy'))
_missing = [package for module, package in _requirements if importlib.util.find_spec(module) is None]
if _missing:
    parser.exit(2, "Missing runtime libraries. Install with: python -m pip install "
                  + " ".join(_missing) + "\n")


import numpy as np
from scipy.optimize import minimize
def rosenbrock(x): 
    return 100 * (x[1] - x[0]**2)**2 + (1 - x[0])**2
def rosenbrock_grad(x): 
    dx = -400*x[0]*(x[1] - x[0]**2) - 2*(1 - x[0])
    dy = 200*(x[1] - x[0]**2)
    return np.array([dx, dy])
x0 = np.array(args.x0, dtype=float)
trace = []

def callback_for(method):
    def record(xk):
        trace.append({"method": method, "iteration": 1 + sum(row["method"] == method for row in trace),
                      "x1": float(xk[0]), "x2": float(xk[1]), "objective": float(rosenbrock(xk)),
                      "gradient_norm": float(np.linalg.norm(rosenbrock_grad(xk)))})
    trace.append({"method": method, "iteration": 0, "x1": float(x0[0]), "x2": float(x0[1]),
                  "objective": float(rosenbrock(x0)), "gradient_norm": float(np.linalg.norm(rosenbrock_grad(x0)))})
    return record
result_bfgs = minimize(
    rosenbrock,
    x0,
    method="BFGS",
    callback=callback_for("BFGS"),
    jac=rosenbrock_grad,
    options={"gtol": 1e-8, "maxiter": args.max_iter}
)
result_lbfgs = minimize(
    rosenbrock,
    x0,
    method="L-BFGS-B",
    callback=callback_for("L-BFGS-B"),
    jac=rosenbrock_grad,
    options={"gtol": 1e-8, "maxiter": args.max_iter}
)
print("BFGS")
print("Solution: ", result_bfgs.x)
print("Objective: ", result_bfgs.fun)
print("Iterations: ", result_bfgs.nit)
print("Success: ", result_bfgs.success)
print("\nL-BFGS-B")
print("Solution: ", result_lbfgs.x)
print("Objective: ", result_lbfgs.fun)
print("Iterations: ", result_lbfgs.nit)
print("Success: ", result_lbfgs.success)

write_trace(args.trace, trace)
