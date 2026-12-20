import pytest

from romanx import from_roman, strict_from_roman, to_roman


def test_round_trip_all_values_1_to_3999():
    for value in range(1, 4000):
        assert from_roman(to_roman(value)) == value


def test_strict_equals_to_roman_output():
    for value in range(1, 4000):
        numeral = to_roman(value)
        assert strict_from_roman(numeral) == value
        assert strict_from_roman(numeral) == from_roman(numeral)


def test_package_exports_three_functions():
    import romanx

    assert callable(romanx.to_roman)
    assert callable(romanx.from_roman)
    assert callable(romanx.strict_from_roman)
    assert set(romanx.__all__) == {"to_roman", "from_roman", "strict_from_roman"}


def test_invalid_inputs_raise_value_error_across_module():
    with pytest.raises(ValueError):
        to_roman(0)
    with pytest.raises(ValueError):
        to_roman(4000)
    with pytest.raises(ValueError):
        from_roman("")
    with pytest.raises(ValueError):
        from_roman("IIII")
    with pytest.raises(ValueError):
        strict_from_roman("IIII")
