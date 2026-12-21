from moneyz.split_bill import split_bill


def test_split_bill_basic():
    assert split_bill(100, 4) == [25.0, 25.0, 25.0, 25.0]


def test_split_bill_edge():
    assert split_bill(0, 3) == [0.0, 0.0, 0.0]
