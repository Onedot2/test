import math


def distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    """Return the Euclidean distance between two points."""
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])
