# geomz geometry package
## part 1: geomz/circle_area.py
tests: tests/test_circle_area.py: test_circle_area_basic, test_circle_area_zero, test_circle_area_negative
exports: circle_area

## part 2: geomz/rect_area.py
tests: tests/test_rect_area.py: <test names>
exports: <names>

## part 3: geomz/triangle_area.py
tests: tests/test_triangle_area.py: <test names>
exports: <names>

## part 4: geomz/distance.py
tests: tests/test_distance.py: <test names>
exports: <names>

## part 5: geomz/__init__.py
tests: tests/test_package.py: <test names>
exports: <names>
