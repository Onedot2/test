# CONTRACT of the mathx cohort

## Package mathx

### Shared
- `add(a, b) -> number` (a + b)
- `sub(a, b) -> number` (a - b)
- `mul(a, b) -> number` (a * b)

where `a` and `b` are `int` or `float`.

### Part 1
- Module `mathx/add.py` exports `add`
- Tests in `tests/test_add.py`: `test_add_integers`, `test_add_floats`, `test_add_negative`

### Part 2
- Module `mathx/sub.py` exports `sub`
- Tests in `tests/test_sub.py`: `test_sub_integers`, `test_sub_negative_result`, `test_sub_floats`

### Part 3
- Module `mathx/mul.py` exports `mul`
- Tests in `tests/test_mul.py`: `test_mul_integers`, `test_mul_zero`, `test_mul_floats`

### Part 4 (after 1-3)
- `mathx/__init__.py` imports `add`, `sub`, `mul` from `mathx.add`, `mathx.sub`, `mathx.mul` and lists them in `__all__`
- Tests in `tests/test_package.py`: `test_package_exports`

### Notes
- No test bodies in this file.
# CONTRACT of the mathx cohort

## Package mathx

### Shared
- `add(a, b) -> number` (a + b)
- `sub(a, b) -> number` (a - b)
- `mul(a, b) -> number` (a * b)

where `a` and `b` are `int` or `float`.

### Part 1
- Module `mathx/add.py` exports `add`
- Tests in `tests/test_add.py`: `test_add_integers`, `test_add_floats`, `test_add_negative`

### Part 2
- Module `mathx/sub.py` exports `sub`
- Tests in `tests/test_sub.py`: `test_sub_integers`, `test_sub_negative_result`, `test_sub_floats`

### Part 3
- Module `mathx/mul.py` exports `mul`
- Tests in `tests/test_mul.py`: `test_mul_integers`, `test_mul_zero`, `test_mul_floats`

### Part 4 (after 1-3)
- `mathx/__init__.py` imports `add`, `sub`, `mul` from `mathx.add`, `mathx.sub`, `mathx.mul` and lists them in `__all__`
- Tests in `tests/test_package.py`: `test_package_exports`

### Notes
- No test bodies in this file.
