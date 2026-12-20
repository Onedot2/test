def sign(x) -> int:
    """Return -1, 0, or 1 depending on the sign of x."""
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0
