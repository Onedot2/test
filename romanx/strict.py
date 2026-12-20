"""Strict Roman numeral parsing: shortest canonical forms only."""

from romanx.from_roman import from_roman
from romanx.to_roman import to_roman


def strict_from_roman(text: str) -> int:
    """Parse a Roman numeral only if it is in shortest canonical form."""
    value = from_roman(text)
    if to_roman(value) != text.upper():
        raise ValueError(f"Non-canonical Roman numeral: {text!r}")
    return value
