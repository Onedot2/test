def test_is_even_positive():
    from numx.is_even import is_even
    assert is_even(2) is True
    assert is_even(4) is True
    assert is_even(100) is True


def test_is_even_negative():
    from numx.is_even import is_even
    assert is_even(-2) is True
    assert is_even(-4) is True
    assert is_even(-100) is True


def test_is_odd_positive():
    from numx.is_even import is_even
    assert is_even(1) is False
    assert is_even(3) is False
    assert is_even(99) is False


def test_is_odd_negative():
    from numx.is_even import is_even
    assert is_even(-1) is False
    assert is_even(-3) is False
    assert is_even(-99) is False


def test_is_even_zero():
    from numx.is_even import is_even
    assert is_even(0) is True
