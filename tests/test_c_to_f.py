from convz.c_to_f import c_to_f


def test_c_to_f_basic():
    assert c_to_f(0) == 32
    assert c_to_f(100) == 212
    assert c_to_f(37) == 98.6


def test_c_to_f_edge():
    assert c_to_f(-40) == -40
    assert c_to_f(-273.15) == -459.67
