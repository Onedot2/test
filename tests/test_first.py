import pytest

from listx.first import first


def test_first_returns_first_element():
    assert first([1, 2, 3]) == 1


def test_first_on_empty_list_raises():
    with pytest.raises(IndexError):
        first([])


def test_first_keeps_list_unchanged():
    items = [1, 2, 3]
    first(items)
    assert items == [1, 2, 3]
