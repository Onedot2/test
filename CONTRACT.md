# CONTRACT of convz temperature and distance conver

## part 1: convz/c_to_f.py
tests: tests/test_c_to_f.py: test_c_to_f_basic, test_c_to_f_edge
exports: c_to_f

## part 2: convz/f_to_c.py
tests: tests/test_f_to_c.py: test_f_to_c_basic, test_f_to_c_edge
exports: f_to_c

## part 3: convz/km_to_miles.py
tests: tests/test_km_to_miles.py: test_km_to_miles_basic, test_km_to_miles_edge
exports: km_to_miles

## part 4: convz/__init__.py
tests: tests/test_package.py: test_init_basic, test_init_edge
exports: init
