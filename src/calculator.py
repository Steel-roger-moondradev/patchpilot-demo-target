"""Small calculator module used by the PatchPilot demonstration."""

def divide(a: float, b: float) -> float:
    """Return a divided by b."""

    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def modulo(a: int, b: int) -> int:
    """Return the remainder of a divided by b.

    Raises:
        ValueError: If ``b`` is zero, with the exact message "cannot modulo by zero".
    """
    if b == 0:
        raise ValueError("cannot modulo by zero")
    return a % b
