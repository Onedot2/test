import math


def test_imports_all_four_functions():
    import geomz

    assert callable(geomz.circle_area)
    assert callable(geomz.rect_area)
    assert callable(geomz.triangle_area)
    assert callable(geomz.distance)


def test_functions_return_expected_values():
    import geomz

    assert geomz.circle_area(1) == math.pi
    assert geomz.rect_area(2, 3) == 6
    assert geomz.triangle_area(4, 2) == 4
    assert geomz.distance((0, 0), (3, 4)) == 5
