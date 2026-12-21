import pytest

from statz.mean import mean


def test_mean_basic():
    assert mean([1, 2, 3, 4]) == 2.5


def test_mean_edge():
    assert mean([5]) == 5.0
    with pytest.raises(ValueError):
        mean([])
