def test_package_exports():
    import geomz
    assert set(geomz.__all__) == {
        "circle_area",
        "rect_area",
        "triangle_area",
        "distance",
    }
    assert callable(geomz.circle_area)
    assert callable(geomz.rect_area)
    assert callable(geomz.triangle_area)
    assert callable(geomz.distance)


def test_package_calls():
    import geomz
    assert geomz.circle_area(1) == 3.141592653589793
    assert geomz.rect_area(2, 3) == 6
    assert geomz.triangle_area(4, 2) == 4
    assert geomz.distance((0, 0), (3, 4)) == 5


def test_init_basic():
    import convz

    assert set(convz.__all__) == {"c_to_f", "f_to_c", "km_to_miles"}
    assert callable(convz.c_to_f)
    assert callable(convz.f_to_c)
    assert callable(convz.km_to_miles)
    assert convz.c_to_f(0) == 32
    assert convz.f_to_c(32) == 0
    assert abs(convz.km_to_miles(1.609344) - 1.0) < 1e-9


def test_init_edge():
    import convz

    assert convz.c_to_f(-40) == -40
    assert convz.f_to_c(-40) == -40
    assert convz.km_to_miles(0) == 0


def test_init_basic():
    import statz

    assert set(statz.__all__) == {"mean", "median", "mode", "value_range"}
    assert callable(statz.mean)
    assert callable(statz.median)
    assert callable(statz.mode)
    assert callable(statz.value_range)
    assert statz.mean([1, 2, 3]) == 2
    assert statz.median([1, 2, 3]) == 2
    assert statz.mode([1, 2, 2, 3]) == 2
    assert statz.value_range([1, 2, 3]) == 2


def test_init_edge():
    import statz

    assert statz.mean([5]) == 5
    assert statz.median([5]) == 5
    assert statz.mode([5]) == 5
    assert statz.value_range([5]) == 0


def test_init_basic():
    import moneyz

    assert set(moneyz.__all__) == {"add_vat", "round_cents", "split_bill"}
    assert callable(moneyz.add_vat)
    assert callable(moneyz.round_cents)
    assert callable(moneyz.split_bill)
    assert moneyz.add_vat(100, 0.2) == 120
    assert moneyz.round_cents(1.234) == 1.23
    assert moneyz.split_bill(10, 2) == [5, 5]


def test_init_edge():
    import moneyz

    assert moneyz.add_vat(0, 0.2) == 0
    assert moneyz.round_cents(0) == 0
    assert moneyz.split_bill(0, 2) == [0, 0]
