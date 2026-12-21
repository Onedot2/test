from moneyz.add_vat import add_vat


def test_add_vat_basic():
    assert add_vat(100, 0.2) == 120


def test_add_vat_edge():
    assert add_vat(0, 0.2) == 0
    assert add_vat(50, 0) == 50
