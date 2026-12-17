"""Linear regression trained by PyTorch Adam. Runnable adaptation of Book V19, Chapter 3."""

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
parser.add_argument("--epochs", type=positive_int, default=1000)
parser.add_argument("--lr", type=positive_float, default=0.01)
args = parser.parse_args()

import importlib.util
_requirements = (('torch', 'torch'),)
_missing = [package for module, package in _requirements if importlib.util.find_spec(module) is None]
if _missing:
    parser.exit(2, "Missing runtime libraries. Install with: python -m pip install "
                  + " ".join(_missing) + "\n")


import torch

torch.manual_seed(42)
torch.set_num_threads(1)
trace = []
# Training data
X_tensor = torch.tensor( [[1.0], [2.0], [3.0], [4.0], [5.0]])
y_tensor = torch.tensor([[3.0], [5.0], [7.0], [9.0], [11.0]])
model = torch.nn.Linear(1, 1)
criterion = torch.nn.MSELoss()
optimizer = torch.optim.Adam( model.parameters(),  lr=args.lr)
for epoch in range(args.epochs): 
    optimizer.zero_grad()
    predictions = model(X_tensor)
    loss = criterion(predictions, y_tensor)
    loss.backward()
    optimizer.step()
    trace.append({"epoch": epoch + 1, "mse_before_update": float(loss.detach())})
print("Learned weight: ", model.weight.item())
print("Learned bias: ", model.bias.item())

with torch.no_grad():
    final_mse = float(criterion(model(X_tensor), y_tensor))
print("Final training MSE:", final_mse)
write_trace(args.trace, trace)
