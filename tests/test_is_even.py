def test_is_even_zero():
    from numx.is_even import is_even
    assert is_even(0) is True


def test_is_even_positive_even():
    from numx.is_even import is_even
    assert is_even(4) is True


def test_is_even_positive_odd():
    from numx.is_even import is_even
    assert is_even(7) is False


def test_is_even_negative_even():
    from numx.is_even import is_even
    assert is_even(-2) is True
