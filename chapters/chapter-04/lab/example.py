"""مقایسهٔ نیوتن و گرادیان نزولی روی تابع درجهٔ دوم فصل ۴."""
from math import hypot

Point = tuple[float, float]


def objective(point: Point) -> float:
    x, y = point
    return x*x + 2*y*y - 4*x - 8*y


def gradient(point: Point) -> Point:
    x, y = point
    return 2*x - 4, 4*y - 8


def trace(method: str, initial: Point = (0, 0), tol: float = 1e-8) -> list[Point]:
    """نقطهٔ اولیه و تکرارهای بعدی؛ توقف با اندازهٔ گرادیان ویژگی مشترک دو روش است."""
    if method not in {"newton", "gradient"}:
        raise ValueError("unknown method")
    path = [initial]
    for _ in range(200):
        gx, gy = gradient(path[-1])
        if hypot(gx, gy) <= tol:
            return path
        x, y = path[-1]
        if method == "newton":
            # از H d = -g استفاده می‌کنیم؛ H=diag(2,4) است.
            dx, dy = -gx/2, -gy/4
        else:
            dx, dy = -0.2*gx, -0.2*gy
        path.append((x + dx, y + dy))
    raise RuntimeError("convergence tolerance not reached")


def self_check() -> None:
    for start in ((0, 0), (-3, 10), (2, 2)):
        newton = trace("newton", start)
        gd = trace("gradient", start)
        assert newton[-1] == (2, 2)
        assert len(newton) == (1 if start == (2, 2) else 2)
        assert objective(newton[-1]) == -12
        assert hypot(*gradient(gd[-1])) <= 1e-8
        assert all(objective(q) <= objective(p) + 1e-14 for p, q in zip(gd, gd[1:]))


if __name__ == "__main__":
    self_check()
    for method in ("newton", "gradient"):
        path = trace(method)
        print(f"{method}: updates={len(path)-1}; final={path[-1]}; f={objective(path[-1]):.6f}")
