def median(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("median() requires at least one number")
    ordered = sorted(numbers)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2
