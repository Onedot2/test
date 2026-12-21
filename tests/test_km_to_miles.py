from convz.km_to_miles import km_to_miles


def test_km_to_miles_basic():
    assert km_to_miles(1) == 0.621371
    assert km_to_miles(10) == 6.21371


def test_km_to_miles_edge():
    assert km_to_miles(0) == 0
    assert km_to_miles(1.609344) == 1.0
