from textx.capitalize_words import capitalize_words


def test_capitalize_words_basic():
    assert capitalize_words("hello world") == "Hello World"


def test_capitalize_words_empty():
    assert capitalize_words("") == ""


def test_capitalize_words_mixed():
    assert capitalize_words("hELLO wORLD") == "HELLO WORLD"
