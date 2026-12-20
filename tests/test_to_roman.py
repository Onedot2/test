import pytest

from romanx.to_roman import to_roman


def test_to_roman_basic_values():
    assert to_roman(1) == "I"
    assert to_roman(5) == "V"
    assert to_roman(10) == "X"
    assert to_roman(50) == "L"
    assert to_roman(100) == "C"
    assert to_roman(500) == "D"
    assert to_roman(1000) == "M"
    assert to_roman(2024) == "MMXXIV"


def test_to_roman_subtractive_forms():
    assert to_roman(4) == "IV"
    assert to_roman(9) == "IX"
    assert to_roman(40) == "XL"
    assert to_roman(90) == "XC"
    assert to_roman(400) == "CD"
    assert to_roman(900) == "CM"
    assert to_roman(1994) == "MCMXCIV"


def test_to_roman_boundaries_one_and_3999():
    assert to_roman(1) == "I"
    assert to_roman(3999) == "MMMCMXCIX"


def test_to_roman_rejects_out_of_range():
    with pytest.raises(ValueError):
        to_roman(0)
    with pytest.raises(ValueError):
        to_roman(-1)
    with pytest.raises(ValueError):
        to_roman(4000)


def test_to_roman_rejects_non_integer():
    with pytest.raises(TypeError):
        to_roman(1.5)
    with pytest.raises(TypeError):
        to_roman("10")
    with pytest.raises(TypeError):
        to_roman(None)
    with pytest.raises(TypeError):
        to_roman(True)
