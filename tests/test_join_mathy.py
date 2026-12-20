def test_package_exports_clamp():
    import mathy
    assert callable(mathy.clamp)
    assert mathy.clamp(5, 0, 3) == 3
    assert mathy.clamp(-1, 0, 3) == 0


def test_package_exports_sign():
    import mathy
    assert callable(mathy.sign)
    assert mathy.sign(-2) == -1
    assert mathy.sign(0) == 0
    assert mathy.sign(2) == 1
