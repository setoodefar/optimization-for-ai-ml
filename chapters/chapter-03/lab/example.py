"""مثال عددی فصل ۳: کمینه‌کردن تابع f(x)=(x-4)^2 با گرادیان نزولی."""
from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Step:
    """وضعیت الگوریتم پس از k به‌روزرسانی (k=0 یعنی نقطهٔ شروع)."""

    k: int
    x: float
    value: float
    gradient: float


def objective(x: float) -> float:
    """مقدار تابع هدف در نقطهٔ x."""
    return (x - 4.0) ** 2


def derivative(x: float) -> float:
    """مشتق تابع هدف: 2(x-4)."""
    return 2.0 * (x - 4.0)


def gradient_descent(x0: float = 0.0, alpha: float = 0.1, steps: int = 5) -> list[Step]:
    """گرادیان نزولی با نرخ ثابت؛ نقطهٔ شروع و تمام گام‌ها را برمی‌گرداند.

    نرخ‌های مثبت بزرگ هم پذیرفته می‌شوند تا بتوان واگرایی را آزمایش کرد.
    """
    if not isfinite(x0):
        raise ValueError("x0 باید متناهی باشد.")
    if not isfinite(alpha) or alpha <= 0:
        raise ValueError("alpha باید مثبت و متناهی باشد.")
    if type(steps) is not int or steps < 0:
        raise ValueError("steps باید عدد صحیح نامنفی باشد.")
    history = []
    x = float(x0)
    for k in range(steps + 1):
        try:
            value, grad = objective(x), derivative(x)
        except OverflowError as exc:
            raise OverflowError("مقدار تابع از محدودهٔ عددی خارج شد.") from exc
        if not (isfinite(x) and isfinite(value) and isfinite(grad)):
            raise OverflowError("مسیر از محدودهٔ عددی خارج شد.")
        history.append(Step(k, x, value, grad))
        if k < steps:
            x -= alpha * grad
    return history
# --- end teaching core ---


def print_history(history: list[Step]) -> None:
    """خروجی با ۴ رقم اعشار، قابل مقایسه با جدول کتاب."""
    header = ("k", "x_k", "f(x_k)", "f'(x_k)")
    print("{:>3} {:>12} {:>12} {:>12}".format(*header))
    for s in history:
        print(f"{s.k:>3d} {s.x:>12.4f} {s.value:>12.4f} {s.gradient:>12.4f}")


def show_plot(history: list[Step], alpha: float) -> None:
    """نمایش مسیر مثال کتاب و مقایسهٔ نرخ‌های یادگیری."""
    import matplotlib.pyplot as plt

    fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4))
    lo = min(4.0, *(s.x for s in history)) - 0.75
    hi = max(4.0, *(s.x for s in history)) + 0.75
    xs = [lo + (hi - lo) * k / 180 for k in range(181)]
    left.plot(xs, [objective(x) for x in xs], color="#164D74", label="f(x) = (x - 4)^2")
    left.scatter([s.x for s in history], [s.value for s in history], zorder=3,
                 color="#228B87", label=f"Run: alpha={alpha:g}")
    left.scatter([4.0], [0.0], color="#C98232", marker="*", s=120, label="Minimum")
    left.set(xlabel="x", ylabel="f(x)", title=f"The selected run ({len(history)-1} updates)")
    for sample_alpha, color in [(0.1, "#164D74"), (0.6, "#228B87"), (1.0, "#805B80"), (1.05, "#C98232")]:
        result = gradient_descent(alpha=sample_alpha, steps=12)
        right.semilogy([s.k for s in result], [abs(s.x - 4) for s in result],
                       marker=".", color=color, label=f"alpha={sample_alpha:g}")
    right.set(xlabel="Iteration k", ylabel="Distance to x* = 4", title="Effect of the step size")
    for ax in (left, right):
        ax.grid(alpha=0.22)
        ax.legend(fontsize=8, loc="best")
    fig.tight_layout()
    plt.show()


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--x0", type=float, default=0.0, help="نقطهٔ شروع")
    parser.add_argument("--alpha", type=float, default=0.1, help="نرخ یادگیری")
    parser.add_argument("--steps", type=int, default=5, help="تعداد گام")
    parser.add_argument("--plot", action="store_true", help="نمایش نمودار آموزشی")
    args = parser.parse_args()
    history = gradient_descent(x0=args.x0, alpha=args.alpha, steps=args.steps)
    print_history(history)
    if args.plot:
        show_plot(history, args.alpha)


if __name__ == "__main__":
    main()
