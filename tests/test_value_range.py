from statz.value_range import value_range


def test_value_range_basic():
    assert value_range([1, 2, 3, 4]) == 3


def test_value_range_edge():
    assert value_range([5]) == 0
