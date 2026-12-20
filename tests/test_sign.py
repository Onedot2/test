from mathy.sign import sign


def test_sign_negative():
    assert sign(-5) == -1


def test_sign_zero():
    assert sign(0) == 0


def test_sign_positive():
    assert sign(7) == 1


def test_sign_float_input():
    assert sign(-0.5) == -1
    assert sign(0.0) == 0
    assert sign(2.5) == 1
