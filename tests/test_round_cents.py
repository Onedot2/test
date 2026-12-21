from moneyz.round_cents import round_cents


def test_round_cents_basic():
    assert round_cents(1.234) == 1.23
    assert round_cents(1.235) == 1.24


def test_round_cents_edge():
    assert round_cents(0) == 0
    assert round_cents(-1.005) == -1.0
    assert round_cents(2.5) == 2.5
