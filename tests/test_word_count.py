from textx.word_count import word_count


def test_word_count_basic():
    assert word_count("hello world") == 2


def test_word_count_empty():
    assert word_count("") == 0


def test_word_count_spaces():
    assert word_count("  hello   world  ") == 2
