# geomz contract
## part 1: geomz/circle_area.py
tests: tests/test_circle_area.py: test_circle_area_unit, test_circle_area_zero
exports: circle_area
## part 2: geomz/rect_area.py
tests: tests/test_rect_area.py: test_rect_area_basic, test_rect_area_zero
exports: rect_area
## part 3: geomz/triangle_area.py
tests: tests/test_triangle_area.py: test_triangle_area_basic, test_triangle_area_zero
exports: triangle_area
## part 4: geomz/distance.py
tests: tests/test_distance.py: test_distance_basic, test_distance_same_point
exports: distance
## part 5: geomz/__init__.py
tests: tests/test_package.py: test_package_exports, test_package_calls
exports: circle_area, rect_area, triangle_area, distance
