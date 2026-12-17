import argparse
import csv
import math

def descent(x, lr, steps, beta=0.0):
    if not all(map(math.isfinite, (x, lr, beta))) or not (0 < lr <= 3 and 0 <= beta < 1 and 1 <= steps <= 500):
        raise ValueError('Use finite x, 0 < lr <= 3, 0 <= beta < 1, 1 <= steps <= 500')
    v = 0.0
    rows = []
    for i in range(steps + 1):
        err = x - 4.0
        if not math.isfinite(err) or abs(err) > 1e100:
            break
        grad = 2 * err
        rows.append((i, x, grad, err**2))
        v = beta * v + grad
        x -= lr * v
    return rows

def save_csv(path, series):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        out = csv.writer(f)
        out.writerow(('method','step','x','gradient','objective'))
        for method, rows in series.items():
            out.writerows((method,*r) for r in rows)

def main():
    p = argparse.ArgumentParser(description='Gradient descent and momentum on f(x)=(x-4)^2')
    p.add_argument('--x0', type=float, default=0.0)
    p.add_argument('--lr', type=float, default=0.1)
    p.add_argument('--steps', type=int, default=20)
    p.add_argument('--beta', type=float, default=0.8)
    p.add_argument('--csv', default='convergence.csv')
    a = p.parse_args()
    series = {m: descent(a.x0, a.lr, a.steps, b) for m,b in [('gd',0.0), ('momentum',a.beta)]}
    for method, rows in series.items():
        step,x,grad,f = rows[-1]
        print(f'{method}: step={step}, x={x:.6g}, f(x)={f:.6g}')
    save_csv(a.csv, series)

if __name__ == '__main__':
    main()
