#!/usr/bin/env bash
set -euo pipefail

mkdir -p shop tests
touch shop/__init__.py tests/__init__.py
cat > shop/pricing.py <<'EOF'
RESELLER_DISCOUNT_PERCENT = 15


def apply_percent(cents, percent):
    return cents - cents * percent // 100


def is_reseller(customer):
    return customer.get("kind") == "reseller"


def price_for(customer, cents):
    if is_reseller(customer):
        return apply_percent(cents, RESELLER_DISCOUNT_PERCENT)
    return cents


def price_label(cents):
    return f"{cents / 100:.2f} EUR"
EOF
cat > shop/cart.py <<'EOF'
from shop.pricing import price_for, price_label


def total(customer, items):
    return sum(price_for(customer, cents) for cents in items)


def total_label(customer, items):
    return price_label(total(customer, items))
EOF
cat > tests/test_cart.py <<'EOF'
import unittest

from shop.cart import total


class CartTest(unittest.TestCase):
    def test_person_pays_the_full_price(self):
        self.assertEqual(total({"kind": "person"}, [1000, 500]), 1500)

    def test_reseller_gets_the_discount(self):
        self.assertEqual(total({"kind": "reseller"}, [1000]), 850)
EOF
