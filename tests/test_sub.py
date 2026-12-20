import pytest
from mathx.sub import sub


def test_sub_integers():
    assert sub(5, 3) == 2


def test_sub_negative_result():
    assert sub(1, 4) == -3


def test_sub_floats():
    assert sub(0.3, 0.1) == pytest.approx(0.2)
