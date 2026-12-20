import pytest
from mathx.add import add


def test_add_integers():
    assert add(2, 3) == 5


def test_add_floats():
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_add_negative():
    assert add(-4, 1) == -3
