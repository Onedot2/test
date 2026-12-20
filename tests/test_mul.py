import pytest
from mathx.mul import mul


def test_mul_integers():
    assert mul(3, 4) == 12


def test_mul_zero():
    assert mul(7, 0) == 0


def test_mul_floats():
    assert mul(0.5, 0.2) == pytest.approx(0.1)
