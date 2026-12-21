from textx.is_palindrome import is_palindrome


def test_is_palindrome_true():
    assert is_palindrome("racecar") is True


def test_is_palindrome_false():
    assert is_palindrome("hello") is False


def test_is_palindrome_empty():
    assert is_palindrome("") is True


def test_is_palindrome_ignores_case():
    assert is_palindrome("RaceCar") is True


def test_is_palindrome_ignores_spaces():
    assert is_palindrome("never odd or even") is True


def test_is_palindrome_case_and_spaces():
    assert is_palindrome("A man a plan a canal Panama") is True
