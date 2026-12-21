from textx.char_count import char_count


def test_char_count_basic():
    assert char_count("hello") == 5


def test_char_count_empty():
    assert char_count("") == 0


def test_char_count_spaces():
    assert char_count("a b c") == 5
