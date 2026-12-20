"""Convert integers to Roman numerals."""

_ROMAN_TABLE = (
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
)


def to_roman(value: int) -> str:
    """Convert an integer in 1..3999 to a Roman numeral string."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError("value must be an integer")
    if value < 1 or value > 3999:
        raise ValueError("value must be between 1 and 3999")

    parts = []
    remaining = value
    for number, symbol in _ROMAN_TABLE:
        count, remaining = divmod(remaining, number)
        if count:
            parts.append(symbol * count)
    return "".join(parts)
