import pytest

from statz.mode import mode


def test_mode_basic():
    assert mode([1, 2, 2, 3]) == 2
    assert mode([4, 4, 5, 5, 5]) == 5


def test_mode_edge():
    assert mode([7]) == 7
    with pytest.raises(ValueError):
        mode([])
