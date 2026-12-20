import pytest

from romanx.strict import strict_from_roman


def test_strict_accepts_shortest_forms():
    assert strict_from_roman("I") == 1
    assert strict_from_roman("IV") == 4
    assert strict_from_roman("MCMXCIV") == 1994
    assert strict_from_roman("MMMCMXCIX") == 3999


def test_strict_rejects_repeated_four():
    with pytest.raises(ValueError):
        strict_from_roman("IIII")
    with pytest.raises(ValueError):
        strict_from_roman("VIIII")


def test_strict_rejects_doubled_five():
    with pytest.raises(ValueError):
        strict_from_roman("VV")
    with pytest.raises(ValueError):
        strict_from_roman("LL")


def test_strict_rejects_wrong_subtractions():
    with pytest.raises(ValueError):
        strict_from_roman("IC")
    with pytest.raises(ValueError):
        strict_from_roman("XM")
    with pytest.raises(ValueError):
        strict_from_roman("IIV")
    with pytest.raises(ValueError):
        strict_from_roman("VX")
    with pytest.raises(ValueError):
        strict_from_roman("IL")


def test_strict_rejects_out_of_range_and_invalid():
    with pytest.raises(ValueError):
        strict_from_roman("MMMM")
    with pytest.raises(ValueError):
        strict_from_roman("")
    with pytest.raises(ValueError):
        strict_from_roman("ABC")
    with pytest.raises(ValueError):
        strict_from_roman("X1")


def test_strict_case_insensitive_canonical():
    assert strict_from_roman("iv") == 4
    assert strict_from_roman("mcmxciv") == 1994
    assert strict_from_roman("Xx") == 20
    assert strict_from_roman("mMxIx") == 2019
