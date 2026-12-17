"""آستانه‌گذاری نرم و یک نمونهٔ کوچک از گام ISTA."""
from math import copysign, isfinite


def soft(value: float, threshold: float) -> float:
    if not isfinite(threshold) or threshold < 0:
        raise ValueError("threshold must be finite and nonnegative")
    if abs(value) <= threshold:
        return 0.0
    return copysign(abs(value) - threshold, value)


def ista_identity(x, target, step: float = .5, lam: float = 1.0, iterations: int = 30):
    """A=I: کمینه‌سازی 0.5*||x-target||^2 + lam*||x||_1؛ در این مثال L=1."""
    if len(x) != len(target) or not (0 < step <= 1) or iterations < 0 or lam < 0:
        raise ValueError("incompatible shapes, iterations, step or lambda")
    for _ in range(iterations):
        x = tuple(soft(old - step*(old-y), step*lam) for old, y in zip(x, target))
    return x


V = (3.0, -1.5, .4, -.2, 2.0)


def self_check() -> None:
    expected = (2, -.5, 0, 0, 1)
    assert tuple(soft(v, 1) for v in V) == expected
    assert (soft(-1, 1), soft(1, 1), soft(-2, 0)) == (0, 0, -2)
    assert ista_identity((0,)*5, V, step=1) == expected
    assert max(abs(a-b) for a,b in zip(ista_identity((0,)*5, V), expected)) < 1e-8


if __name__ == "__main__":
    self_check()
    exact = tuple(soft(v, 1) for v in V)
    print(f"v={V}; threshold=1; soft(v)={exact}")
    print(f"exact zeros: {exact.count(0.0)}")
    print("ISTA (A=I):", tuple(round(v, 6) for v in ista_identity((0,)*5, V)))
