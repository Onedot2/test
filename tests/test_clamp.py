from mathy.clamp import clamp


def test_clamp_below_lo():
    assert clamp(-5, 0, 10) == 0


def test_clamp_within_range():
    assert clamp(5, 0, 10) == 5


def test_clamp_above_hi():
    assert clamp(15, 0, 10) == 10


def test_clamp_equal_bounds():
    assert clamp(5, 5, 5) == 5
