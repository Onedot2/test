def test_import_mathx():
    import mathx
    assert callable(mathx.add) and callable(mathx.sub) and callable(mathx.mul)


def test_all_functions_work():
    import mathx
    assert mathx.add(1, 2) == 3
    assert mathx.sub(3, 1) == 2
    assert mathx.mul(2, 3) == 6
    assert mathx.add(mathx.mul(2, 3), mathx.sub(5, 1)) == 10
