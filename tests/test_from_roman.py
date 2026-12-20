import pytest

from romanx.from_roman import from_roman


def test_from_roman_basic_values():
    assert from_roman("I") == 1
    assert from_roman("V") == 5
    assert from_roman("X") == 10
    assert from_roman("L") == 50
    assert from_roman("C") == 100
    assert from_roman("D") == 500
    assert from_roman("M") == 1000
    assert from_roman("III") == 3
    assert from_roman("VI") == 6
    assert from_roman("XV") == 15
    assert from_roman("MMMCMXCIX") == 3999


def test_from_roman_subtractive_forms():
    assert from_roman("IV") == 4
    assert from_roman("IX") == 9
    assert from_roman("XL") == 40
    assert from_roman("XC") == 90
    assert from_roman("CD") == 400
    assert from_roman("CM") == 900
    assert from_roman("MCMXCIV") == 1994


def test_from_roman_case_insensitive():
    assert from_roman("iv") == 4
    assert from_roman("mcmxciv") == 1994
    assert from_roman("Xx") == 20
    assert from_roman("mMxIx") == 2019


def test_from_roman_rejects_invalid_characters():
    with pytest.raises(ValueError):
        from_roman("A")
    with pytest.raises(ValueError):
        from_roman("ABC")
    with pytest.raises(ValueError):
        from_roman("X1")
    with pytest.raises(ValueError):
        from_roman("M I")


def test_from_roman_rejects_malformed_sequences():
    with pytest.raises(ValueError):
        from_roman("IIII")
    with pytest.raises(ValueError):
        from_roman("VV")
    with pytest.raises(ValueError):
        from_roman("IC")
    with pytest.raises(ValueError):
        from_roman("IIV")
    with pytest.raises(ValueError):
        from_roman("VX")
    with pytest.raises(ValueError):
        from_roman("IL")


def test_from_roman_rejects_empty():
    with pytest.raises(ValueError):
        from_roman("")
