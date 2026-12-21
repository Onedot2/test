def test_package_exports_all_functions():
    import textx

    assert callable(textx.capitalize_words)
    assert callable(textx.char_count)
    assert callable(textx.is_palindrome)
    assert callable(textx.reverse_words)
    assert callable(textx.word_count)
    assert set(textx.__all__) == {
        "capitalize_words",
        "char_count",
        "is_palindrome",
        "reverse_words",
        "word_count",
    }


def test_functions_work_via_package():
    import textx

    assert textx.capitalize_words("hello world") == "Hello World"
    assert textx.char_count("abc") == 3
    assert textx.is_palindrome("racecar") is True
    assert textx.reverse_words("hello world") == "world hello"
    assert textx.word_count("hello world") == 2
