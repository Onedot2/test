from convz.f_to_c import f_to_c


def test_f_to_c_basic():
    assert f_to_c(32) == 0
    assert f_to_c(212) == 100
    assert f_to_c(98.6) == 37.0


def test_f_to_c_edge():
    assert f_to_c(-40) == -40
    assert f_to_c(0) == -32 * 5 / 9
