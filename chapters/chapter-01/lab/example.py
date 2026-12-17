"""مدل‌سازی تخصیص منابع: جست‌وجوی کامل روی جواب‌های صحیح و شدنی."""

def feasible_allocations(capacity: int = 10):
    """همه زوج‌های صحیح نامنفی را که قید ظرفیت را رعایت می‌کنند، تولید کن."""
    if type(capacity) is not int or capacity < 0:
        raise ValueError("capacity must be a nonnegative integer")
    for a in range(capacity + 1):
        for b in range((capacity - a) // 2 + 1):
            yield a, b


def profit(pair: tuple[int, int]) -> int:
    a, b = pair
    return 2 * a + 3 * b


def solve(capacity: int = 10) -> tuple[tuple[int, int], int]:
    best = max(feasible_allocations(capacity), key=profit)
    return best, profit(best)


def self_check() -> None:
    assert solve() == ((10, 0), 20)
    assert solve(0) == ((0, 0), 0)
    assert len(set(feasible_allocations())) == 36
    for limit in range(12):
        # مستقل از روش جست‌وجو: 2a+3b <= 2(a+2b) <= 2 capacity
        assert solve(limit)[1] == 2 * limit


if __name__ == "__main__":
    self_check()
    (a, b), value = solve()
    print(f"Feasible integer allocations: {len(list(feasible_allocations()))}")
    print(f"A={a}, B={b}; capacity used={a + 2*b}; profit={value}")
