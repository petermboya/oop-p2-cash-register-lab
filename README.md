# OOP Lab Part 2: Cash Register

A cash register model built with a Python class.

## Features

- **CashRegister**: starts with a `discount` (0 to 100, default 0), a `total`, a list of `items` and a list of `previous_transactions`.
- `add_item(item, price, quantity)`: adds to the total, items and transaction history.
- `apply_discount()`: takes the discount percentage off the total.
- `void_last_transaction()`: undoes the most recent item purchase.

## How to run

1. Create and enter a virtual environment, then install pytest.
2. Run the tests: `pytest -x`

## Test results

![All tests passing](screenshot.png)

