"""Small calculator module used by the PatchPilot demonstration."""

def divide(a: float, b: float) -> float:
    """Return a divided by b."""

    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def sign(value: float) -> int:
    """Return 1 if value > 0, -1 if value < 0, else 0."""
    if value > 0:
        return 1
    if value < 0:
        return -1
    return 0
