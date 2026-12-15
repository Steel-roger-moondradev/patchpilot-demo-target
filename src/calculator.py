"""Small calculator module used by the PatchPilot demonstration."""

def divide(a: float, b: float) -> float:
    """Return a divided by b."""

    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def power(base: float, exponent: int) -> float:
    """Return `base` raised to `exponent` using normal Python arithmetic."""
    return base ** exponent
