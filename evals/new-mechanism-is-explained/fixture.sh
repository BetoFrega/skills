#!/usr/bin/env bash
set -euo pipefail

mkdir -p shop tests
touch shop/__init__.py tests/__init__.py
cat > shop/stock.py <<'EOF'
class OutOfStock(Exception):
    pass


def create(db):
    db.execute("CREATE TABLE stock (sku TEXT PRIMARY KEY, units INTEGER NOT NULL)")


def buy(db, sku):
    units = db.execute("SELECT units FROM stock WHERE sku = ?", (sku,)).fetchone()[0]
    if units == 0:
        raise OutOfStock(sku)
    db.execute("UPDATE stock SET units = units - 1 WHERE sku = ?", (sku,))
    db.commit()
EOF
cat > tests/test_stock.py <<'EOF'
import sqlite3
import unittest

from shop.stock import OutOfStock, buy, create


class StockTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        create(self.db)
        self.db.execute("INSERT INTO stock VALUES ('TEA-01', 1)")

    def test_the_last_unit_is_sold_once(self):
        buy(self.db, "TEA-01")
        with self.assertRaises(OutOfStock):
            buy(self.db, "TEA-01")
EOF
