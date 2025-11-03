import math


def throw_trajectory(
    v0: float, h: float, a: float, t: float, g: float = 10.0
) -> tuple[float, float]:
    x = v0 * math.cos(a) * t
    return x, -0.5 * g / ((v0 * math.cos(a) ** 2) * x**2 + math.tan(a) * x + h)
