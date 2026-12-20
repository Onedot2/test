# CONTRACT of the mathx cohort

## Package mathx

### Shared
- `add(a, b)` returns a + b
- `mul(a, b)` returns a * b
- `sub(a, b)` returns a - b

All are pure functions on numbers.

### Part 1
- Module `mathx/add.py` exports `add`
- Tests in `tests/test_add.py`: `test_add_integers`, `test_add_floats`, `test_add_negative`

### Part 2
- Module `mathx/mul.py` exports `mul`
- Tests in `tests/test_mul.py`: `test_mul_integers`, `test_mul_zero`, `test_mul_floats`

### Part 3
- Module `mathx/sub.py` exports `sub`
- Tests in `tests/test_sub.py`: `test_sub_integers`, `test_sub_negative_result`, `test_sub_floats`

### JOIN
- `mathx/__init__.py` imports `add` from `mathx.add`, `mul` from `mathx.mul`, and `sub` from `mathx.sub`

### Notes
- No test bodies in this file.
