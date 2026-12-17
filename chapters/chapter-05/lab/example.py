"""وارسی شدنی بودن بار سرورها و محاسبهٔ جواب مثال KKT."""
from math import isfinite

CAPACITIES = (60, 40, 50)
DEMAND = 100


def feasible_load(load: tuple[float, float, float]) -> bool:
    """در این بخش فقط قیود را وارسی می‌کنیم؛ تابع هزینه‌ای در مثال داده نشده."""
    return len(load) == len(CAPACITIES) and all(0 <= v <= c for v, c in zip(load, CAPACITIES)) and sum(load) >= DEMAND


def solve_kkt(upper: float = 1) -> tuple[float, float]:
    """کمینهٔ (x-3)^2 با قید x <= upper؛ برگرداندن نقطه و ضریب."""
    if not isfinite(upper):
        raise ValueError("upper must be finite")
    x = min(3.0, upper)
    multiplier = 2 * (3 - x)
    return x, multiplier


def residuals(x: float, lam: float, upper: float = 1) -> tuple[float, ...]:
    """به‌ترتیب: بقایای ایستایی، شدنی اولیه و دوگان و مکملی."""
    g = x - upper
    return (abs(2*(x - 3) + lam), max(0, g), max(0, -lam), abs(lam * g))


def self_check() -> None:
    assert feasible_load((30, 40, 30))
    assert not feasible_load((65, 40, 30)) and not feasible_load((30, 30, 30))
    assert solve_kkt() == (1, 4)
    assert solve_kkt(5) == (3, 0)
    for bound in (1, 3, 5):
        assert residuals(*solve_kkt(bound), bound) == (0,)*4


if __name__ == "__main__":
    self_check()
    for load in ((30, 40, 30), (65, 40, 30)):
        print(f"{load}: feasible={feasible_load(load)}")
    x, lam = solve_kkt()
    print(f"x*={x:g}; lambda*={lam:g}; f(x*)={(x-3)**2:g}; KKT residuals={residuals(x, lam)}")
