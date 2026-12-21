# CONTRACT of moneyz package

## part 1: moneyz/add_vat.py
tests: tests/test_add_vat.py: test_add_vat_basic, test_add_vat_edge
exports: add_vat

## part 2: moneyz/round_cents.py
tests: tests/test_round_cents.py: test_round_cents_basic, test_round_cents_edge
exports: round_cents

## part 3: moneyz/split_bill.py
tests: tests/test_split_bill.py: test_split_bill_basic, test_split_bill_edge
exports: split_bill

## part 4: moneyz/__init__.py
tests: tests/test_package.py: test_init_basic, test_init_edge
exports: init
