from geomz.triangle_area import triangle_area


def test_triangle_area_basic():
    assert triangle_area(10, 5) == 25.0


def test_triangle_area_zero():
    assert triangle_area(0, 5) == 0.0
