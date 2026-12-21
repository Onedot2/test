def mean(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("mean() arg is an empty sequence")
    return sum(numbers) / len(numbers)
