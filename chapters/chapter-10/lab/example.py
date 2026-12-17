"""جبهه‌های نامغلوب و فاصلهٔ ازدحام، بر اساس دادهٔ جدول ۱۰-۷."""
from math import inf, isinf

SOLUTIONS = {"A": (4, 30), "B": (6, 20), "C": (8, 15), "D": (9, 25), "E": (5, 35)}


def dominates(p, q) -> bool:
    if not p or len(p) != len(q):
        raise ValueError("objective vectors must have equal nonzero lengths")
    return all(a <= b for a,b in zip(p,q)) and any(a < b for a,b in zip(p,q))


def pareto_fronts(solutions):
    remaining = list(solutions)
    while remaining:
        current = [p for p in remaining if not any(dominates(solutions[q], solutions[p])
                                                     for q in remaining if q != p)]
        yield current
        remaining = [p for p in remaining if p not in current]


def crowding(front, solutions):
    if not front:
        return {}
    distance = {p: 0.0 for p in front}
    if len(front) <= 2:
        return {p: inf for p in front}
    for idx in range(len(solutions[front[0]])):
        ordered = sorted(front, key=lambda p: solutions[p][idx])
        span = solutions[ordered[-1]][idx] - solutions[ordered[0]][idx]
        if not span:
            # یک هدف ثابت هیچ اطلاعاتی برای سنجش فاصله نمی‌دهد.
            continue
        distance[ordered[0]] = distance[ordered[-1]] = inf
        for low,p,high in zip(ordered, ordered[1:], ordered[2:]):
            distance[p] += (solutions[high][idx] - solutions[low][idx]) / span
    return distance


def self_check() -> None:
    f1, f2 = list(pareto_fronts(SOLUTIONS))
    assert f1 == ["A", "B", "C"] and f2 == ["D", "E"]
    scores = crowding(f1, SOLUTIONS)
    assert scores["B"] == 2 and isinf(scores["A"]) and isinf(scores["C"])
    assert not dominates((2,2),(2,2)) and dominates((2,1),(2,2))


if __name__ == "__main__":
    self_check()
    for i, front in enumerate(pareto_fronts(SOLUTIONS), start=1):
        print(f"Front {i}: {', '.join(front)}; crowding={crowding(front, SOLUTIONS)}")
