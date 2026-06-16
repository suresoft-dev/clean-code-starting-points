import math


def throw_trajectory(v0, h, a, t, g=10.0) -> tuple[float, float]:
    return v0 * math.cos(a) * t, h + v0 * math.sin(a) * t - 0.5 * g * t**2


if __name__ == "__main__":
    h = 80
    y = h
    t = 0
    while y >= 0:
        t += 0.01
        print("time: ", t)
        x, y = throw_trajectory(20.48, h, 0.4, t)
        print(f"{ x= }, { y= }")
        print()
