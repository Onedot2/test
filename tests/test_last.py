import pytest

from listx.last import last


def test_last_returns_last_element():
    assert last([1, 2, 3]) == 3


def test_last_on_empty_list_raises():
    with pytest.raises(IndexError):
        last([])


def test_last_keeps_list_unchanged():
    items = [1, 2, 3]
    last(items)
    assert items == [1, 2, 3]
