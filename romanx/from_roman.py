import re

_ROMAN_RE = re.compile(
    r"M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})"
)

_VALUES = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}


def from_roman(text: str) -> int:
    """Parse a Roman numeral string into an integer."""
    if not isinstance(text, str):
        raise ValueError("Roman numeral must be a string")
    if text == "":
        raise ValueError("Roman numeral cannot be empty")
    upper = text.upper()
    if not _ROMAN_RE.fullmatch(upper):
        raise ValueError(f"Invalid Roman numeral: {text!r}")
    total = 0
    prev = 0
    for ch in reversed(upper):
        value = _VALUES[ch]
        if value < prev:
            total -= value
        else:
            total += value
            prev = value
    return total
