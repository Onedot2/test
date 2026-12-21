def test_package_exports_all_functions():
    import moneyz

    assert callable(moneyz.add_vat)
    assert callable(moneyz.round_cents)
    assert callable(moneyz.split_bill)
    assert set(moneyz.__all__) == {"add_vat", "round_cents", "split_bill"}


def test_functions_work_together():
    import moneyz

    total = moneyz.add_vat(100, 0.2)
    rounded = moneyz.round_cents(total)
    shares = moneyz.split_bill(rounded, 4)
    assert rounded == 120
    assert shares == [30, 30, 30, 30]
