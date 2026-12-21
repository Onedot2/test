# CONTRACT of statz statistics package

## part 1: statz/mean.py
tests: tests/test_mean.py: test_mean_basic, test_mean_edge
exports: mean

## part 2: statz/median.py
tests: tests/test_median.py: test_median_basic, test_median_edge
exports: median

## part 3: statz/mode.py
tests: tests/test_mode.py: test_mode_basic, test_mode_edge
exports: mode

## part 4: statz/value_range.py
tests: tests/test_value_range.py: test_value_range_basic, test_value_range_edge
exports: value_range

## part 5: statz/__init__.py
tests: tests/test_package.py: test_init_basic, test_init_edge
exports: init
