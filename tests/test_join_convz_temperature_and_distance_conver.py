def test_package_exports_c_to_f():
    import convz

    assert callable(convz.c_to_f)
    assert convz.c_to_f(0) == 32
    assert convz.c_to_f(100) == 212


def test_package_exports_f_to_c():
    import convz

    assert callable(convz.f_to_c)
    assert convz.f_to_c(32) == 0
    assert convz.f_to_c(212) == 100


def test_package_exports_km_to_miles():
    import convz

    assert callable(convz.km_to_miles)
    assert convz.km_to_miles(0) == 0
    assert abs(convz.km_to_miles(1.609344) - 1.0) < 1e-9
