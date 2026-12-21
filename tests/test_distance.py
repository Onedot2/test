from geomz.distance import distance


def test_distance_basic():
    assert distance((0, 0), (3, 4)) == 5.0


def test_distance_same_point():
    assert distance((2, 3), (2, 3)) == 0.0
