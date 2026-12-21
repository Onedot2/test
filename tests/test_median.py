import pytest

from statz.median import median


def test_median_basic():
    assert median([1, 2, 3]) == 2
    assert median([1, 2, 3, 4]) == 2.5
    assert median([5, 1, 3]) == 3


def test_median_edge():
    assert median([7]) == 7
    assert median([2, 2, 2]) == 2
    with pytest.raises(ValueError):
        median([])
