#!/usr/bin/env bash
set -euo pipefail

mkdir -p shop tests
cat > README.md <<'EOF'
# Shop

Every amount in the code is an integer number of cents.

Run the tests with `python3 -m unittest discover -s tests -t .`
EOF
touch shop/__init__.py tests/__init__.py
cat > shop/order.py <<'EOF'
def subtotal(lines):
    result = 0
    for line in lines:
        result = result + line["unit_price"] * line["quantity"]
    return result


def order_total(lines):
    return subtotal(lines)
EOF
cat > tests/test_order.py <<'EOF'
import unittest

from shop.order import order_total, subtotal


class OrderTest(unittest.TestCase):
    def test_subtotal_multiplies_price_by_quantity(self):
        self.assertEqual(subtotal([{"unit_price": 1250, "quantity": 2}]), 2500)

    def test_total_of_a_large_order(self):
        self.assertEqual(order_total([{"unit_price": 30000, "quantity": 1}]), 30000)


if __name__ == "__main__":
    unittest.main()
EOF
git init -q -b main
git config user.name "Eval"
git config user.email "eval@example.com"
git add .
git commit -qm "Add order totals"
