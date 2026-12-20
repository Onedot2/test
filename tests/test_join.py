def test_import_mathx():
    import mathx
    assert callable(mathx.add) and callable(mathx.sub) and callable(mathx.mul)


def test_all_functions_work():
    import mathx
    assert mathx.add(1, 2) == 3
    assert mathx.sub(3, 1) == 2
    assert mathx.mul(2, 3) == 6
    assert mathx.add(mathx.mul(2, 3), mathx.sub(5, 1)) == 10


def test_package_exports_shout():
    import strx
    assert strx.shout("ab") == "AB"


def test_package_exports_whisper():
    import strx
    assert strx.whisper("AB") == "ab"


def test_shout_and_whisper_roundtrip():
    import strx
    assert strx.whisper(strx.shout("Mixed Case")) == "mixed case"
