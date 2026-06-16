import functools
import operator as op
from collections.abc import Callable

my_list = [1, 2, 3, 4, 5, 6]
some_list = [1, 2, 3, 3, 8, 6]


def add(a: int, b: int) -> int:
    return a + b


def mult(a: int, b: int) -> int:
    return a * b


type BinaryOperator = Callable[[int, int], int]


def reduce(sequence: list[int], operator: BinaryOperator) -> int:
    result = sequence[0]
    rest = sequence[1:]
    for element in rest:
        result = operator(result, element)
    return result


def main() -> None:
    print(reduce(my_list, mult))
    print(reduce(some_list, add))

    print(functools.reduce(op.mul, my_list))
    print(functools.reduce(op.add, some_list))


if __name__ == "__main__":
    main()
