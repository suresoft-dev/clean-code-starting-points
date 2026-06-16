from dataclasses import dataclass
from functools import cache
import math


@dataclass
class VelocityVector:
    velocity: float
    angle: float

    @cache
    def horizontal_velocity(self) -> float:
        return self.velocity * math.cos(self.angle)

    @cache
    def vertical_velocity(self) -> float:
        return self.velocity * math.sin(self.angle)


def throw_trajectory(
    velocity_vector: VelocityVector,
    height: float,
    time: float,
    gravity: float = 10.0,
) -> tuple[float, float]:
    x = horizontal_position(velocity_vector, time)
    y = vertical_position(velocity_vector, height, time, gravity)

    return x, y


def horizontal_position(velocity_vector: VelocityVector, time: float) -> float:
    return velocity_vector.horizontal_velocity() * time


def vertical_position(
    velocity_vector: VelocityVector, height: float, time: float, gravity: float
) -> float:
    return height + velocity_vector.vertical_velocity() * time - 0.5 * gravity * time**2


if __name__ == "__main__":
    velocity_vector = VelocityVector(7.0, 0.75)
    print(throw_trajectory(velocity_vector, 0.75, 0.05))
