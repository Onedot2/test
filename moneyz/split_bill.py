def split_bill(amount: float, n: int) -> list[float]:
    """Split amount into n fair shares."""
    if n <= 0:
        raise ValueError("n must be positive")
    share = amount / n
    return [share] * n
