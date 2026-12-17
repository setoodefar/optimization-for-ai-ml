"""اثر نقطهٔ شروع در گرادیان نزولی روی تابع هیملبلاو."""
from math import hypot, isfinite

STARTS = [(0, 0), (4, 4), (-4, 4), (-4, -4), (4, -4)]


def objective(x: float, y: float) -> float:
    return (x*x + y - 11)**2 + (x + y*y - 7)**2


def gradient(x: float, y: float) -> tuple[float, float]:
    a, b = x*x + y - 11, x + y*y - 7
    return 4*x*a + 2*b, 2*a + 4*y*b


def descend(start: tuple[float, float], rate: float = .001, max_steps: int = 50000, tol: float = 1e-8):
    """نتیجه، شمار دقیق به‌روزرسانی و پرچم توقف با معیار گرادیان."""
    x, y = start
    for k in range(max_steps + 1):
        gx, gy = gradient(x, y)
        if not isfinite(hypot(gx, gy)):
            raise ArithmeticError("nonfinite gradient")
        if hypot(gx, gy) < tol:
            return x, y, k, True
        if k < max_steps:
            x, y = x - rate*gx, y - rate*gy
    return x, y, max_steps, False


def self_check() -> None:
    assert objective(3, 2) == 0 and gradient(3, 2) == (0, 0)
    assert descend((3, 2)) == (3, 2, 0, True)
    solutions = []
    for p in STARTS:
        x, y, steps, converged = descend(p)
        assert converged and steps > 0
        assert objective(x, y) < 1e-12
        solutions.append((round(x, 3), round(y, 3)))
    assert len(set(solutions)) == 4


if __name__ == "__main__":
    self_check()
    for start in STARTS:
        x, y, steps, converged = descend(start)
        print(f"{start!s:>9} -> ({x:.6f},{y:.6f}); f={objective(x,y):.2e}, updates={steps}; converged={converged}")
