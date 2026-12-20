def test_package_exports():
    import mathx
    assert mathx.add(1, 2) == 3
    assert mathx.sub(3, 1) == 2
    assert mathx.mul(2, 3) == 6
    assert set(mathx.__all__) == {"add", "sub", "mul"}
