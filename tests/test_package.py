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
