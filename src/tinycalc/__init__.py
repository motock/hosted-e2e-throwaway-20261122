"""A tiny calculator used as a throwaway pipeline test target."""


def add(left: float, right: float) -> float:
    """Return the sum of two numbers."""
    return left + right


def remainder(a, b):
    """Return a % b, raising ValueError when b is zero."""
    if b == 0:
        raise ValueError("b must not be zero")
    return a % b


def square(value):
    """Return the square of value."""
    return value * value


def absolute(value: float) -> float:
    """Return the absolute value of a number."""
    return abs(value)


def negate(value: float) -> float:
    """Return the additive inverse of a number."""
    return -value


def double(value):
    """Return value multiplied by 2."""
    return value * 2


def triple(value):
    """Return value multiplied by 3."""
    return value * 3


def quadruple(value):
    """Return value multiplied by 4."""
    return value * 4
