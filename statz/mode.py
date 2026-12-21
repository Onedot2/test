from collections import Counter


def mode(numbers: list[float]) -> float:
    """Return the most frequent value in numbers."""
    if not numbers:
        raise ValueError("mode() requires at least one value")
    counts = Counter(numbers)
    return counts.most_common(1)[0][0]
