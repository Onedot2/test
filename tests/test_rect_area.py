from geomz.rect_area import rect_area


def test_rect_area_basic():
    assert rect_area(3, 4) == 12


def test_rect_area_zero():
    assert rect_area(0, 5) == 0
