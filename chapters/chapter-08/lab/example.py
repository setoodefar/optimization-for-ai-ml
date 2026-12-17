"""ریزکردن گام یک‌بعدی PSO به سهم اینرسی، تجربهٔ فردی و تجربهٔ جمعی."""


def update(x: float, velocity: float, pbest: float, gbest: float,
           omega: float, c1: float, c2: float, r1: float, r2: float) -> tuple[float, float, tuple[float, ...]]:
    if not 0 <= r1 <= 1 or not 0 <= r2 <= 1:
        raise ValueError("r1 and r2 must be in [0,1]")
    terms = (omega*velocity, c1*r1*(pbest-x), c2*r2*(gbest-x))
    next_velocity = sum(terms)
    return x + next_velocity, next_velocity, terms


def self_check() -> None:
    args = (4, .5, 3, 1, .5, 2, 2, .5, .25)
    assert update(*args) == (1.75, -2.25, (.25, -1, -1.5))
    assert update(*args[:-2], 0, 0) == (4.25, .25, (.25, 0, 0))
    assert update(3, 0, 3, 3, .5, 2, 2, .9, .8) == (3, 0, (0, 0, 0))


if __name__ == "__main__":
    self_check()
    x, v, terms = update(4, .5, 3, 1, .5, 2, 2, .5, .25)
    print("Inertia, personal, social:", terms)
    print(f"v_next={v:g}; x_next={x:g}")
