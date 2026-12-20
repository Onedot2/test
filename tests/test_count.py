from listx.count import count


def test_count_returns_length():
    assert count([1, 2, 3]) == 3


def test_count_empty_list_is_zero():
    assert count([]) == 0


def test_count_does_not_mutate_list():
    items = [1, 2, 3]
    count(items)
    assert items == [1, 2, 3]
