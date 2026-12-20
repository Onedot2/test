import pytest
from numx.is_odd import is_odd


def test_is_odd_true():
    assert is_odd(1) is True
    assert is_odd(3) is True
    assert is_odd(-1) is True
    assert is_odd(-3) is True


def test_is_odd_false():
    assert is_odd(0) is False
    assert is_odd(2) is False
    assert is_odd(-2) is False
    assert is_odd(100) is False
