"""Small calculator module used by the PatchPilot demonstration."""

def divide(a: float, b: float) -> float:
    """Return a divided by b."""

    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def clamp(value: float, lower: float, upper: float) -> float:
    """Clamp *value* to the inclusive range [*lower*, *upper*].

    Raises:
        ValueError: If *lower* is greater than *upper* with the exact message
            "invalid clamp range".
    """
    if lower > upper:
        raise ValueError("invalid clamp range")
    if value < lower:
        return lower
    if value > upper:
        return upper
    return value
