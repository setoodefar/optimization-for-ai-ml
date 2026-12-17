"""مقادیر ویژهٔ هسین یک تابع درجهٔ دوم، بدون وابستگی بیرونی."""
from math import hypot, isclose, sqrt


def eigenvalues_2x2(a: float, b: float, d: float) -> tuple[float, float]:
    """مقادیر ویژهٔ صعودی برای ماتریس متقارن [[a,b],[b,d]]."""
    radius = hypot(a - d, 2 * b)
    return ((a + d - radius) / 2, (a + d + radius) / 2)


def curvature(eigenvalues: tuple[float, float], tol: float = 1e-10) -> str:
    lo, hi = eigenvalues
    if lo > tol:
        return "positive definite"
    if hi < -tol:
        return "negative definite"
    if lo < -tol and hi > tol:
        return "indefinite"
    if lo >= -tol:
        return "positive semidefinite"
    return "negative semidefinite"


def self_check() -> None:
    lo, hi = eigenvalues_2x2(2, 2, 4)
    assert isclose(lo, 3 - sqrt(5)) and isclose(hi, 3 + sqrt(5))
    assert isclose(lo + hi, 6) and isclose(lo * hi, 4)
    assert curvature(eigenvalues_2x2(2, 2, 4)) == "positive definite"
    assert curvature(eigenvalues_2x2(1, 0, 0)) == "positive semidefinite"
    assert curvature(eigenvalues_2x2(0, 1, 0)) == "indefinite"


if __name__ == "__main__":
    self_check()
    lo, hi = eigenvalues_2x2(a=2, b=2, d=4)
    print(f"Eigenvalues: {lo:.6f}, {hi:.6f}")
    print(f"Hessian: {curvature((lo, hi))}; strong-convexity parameter: {lo:.6f}")
