"""Small calculator module used by the PatchPilot demonstration."""


def divide(a: float, b: float) -> float:
    """Return a divided by b."""

    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def factorial(value: int) -> int:
    """Return the factorial of a non‑negative integer.

    Raises:
        ValueError: If ``value`` is negative.
    """
    if value < 0:
        raise ValueError("factorial requires a non-negative integer.")
    result = 1
    for i in range(2, value + 1):
        result *= i
    return result
