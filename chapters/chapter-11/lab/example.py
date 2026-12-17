"""تجمیع فدرال یک بردار پارامتر به کمک تعداد نمونه‌ها؛ داده‌ها فرضی‌اند."""
from math import fsum, isclose, isfinite

BOOK_CLIENTS = [(1000, (.60,)), (2000, (.70,)), (1500, (.50,)), (500, (.80,))]


def fedavg(clients: list[tuple[int, tuple[float, ...]]]) -> tuple[float, ...]:
    if not clients or not clients[0][1]:
        raise ValueError("at least one nonempty parameter vector is needed")
    width = len(clients[0][1])
    if any(type(n) is not int or n <= 0 or len(parameters) != width or
           not all(isfinite(x) for x in parameters) for n,parameters in clients):
        raise ValueError("counts must be positive and all vectors must have the same size")
    total = sum(n for n, _ in clients)
    return tuple(fsum((n / total) * vec[i] for n, vec in clients) for i in range(width))


def self_check() -> None:
    assert isclose(fedavg(BOOK_CLIENTS)[0], .63, abs_tol=1e-12)
    assert fedavg([(3,(2.,5.))]) == (2.,5.)
    assert fedavg([(1,(1.,3.)), (3,(3.,1.))]) == (2.5,1.5)
    assert min(v[0] for _,v in BOOK_CLIENTS) <= fedavg(BOOK_CLIENTS)[0] <= max(v[0] for _,v in BOOK_CLIENTS)


if __name__ == "__main__":
    self_check()
    print(f"Clients: {len(BOOK_CLIENTS)}; samples: {sum(n for n,_ in BOOK_CLIENTS)}")
    print(f"Sample-weighted aggregate: {fedavg(BOOK_CLIENTS)[0]:.4f}")
    print(f"Unweighted mean: {fsum(v[0] for _,v in BOOK_CLIENTS)/len(BOOK_CLIENTS):.4f}")
