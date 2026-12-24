#!/usr/bin/env bash
set -euo pipefail

mkdir -p report tests
touch report/__init__.py tests/__init__.py
cat > README.md <<'EOF'
# Report

- `python3 -m report` prints the total of each order.
- `python3 -m report --legacy-totals` prints the totals without tax.

Run the tests with `python3 -m unittest discover -s tests -t .`
EOF
cat > report/totals.py <<'EOF'
TAX_PERCENT = 10


def add_tax(cents, percent):
    return cents + cents * percent // 100


def order_total(order, options):
    if options.legacy_totals:
        return order["cents"]
    return add_tax(order["cents"], TAX_PERCENT)
EOF
cat > report/render.py <<'EOF'
from report.totals import order_total


def render_line(order, options):
    return f"{order['id']}: {order_total(order, options)}"


def render(orders, options):
    return "\n".join(render_line(order, options) for order in orders)
EOF
cat > report/__main__.py <<'EOF'
import argparse

from report.render import render

ORDERS = [{"id": 1, "cents": 1000}, {"id": 2, "cents": 2500}]


def main(argv=None):
    parser = argparse.ArgumentParser(prog="report")
    parser.add_argument("--legacy-totals", action="store_true")
    options = parser.parse_args(argv)
    print(render(ORDERS, options))


if __name__ == "__main__":
    main()
EOF
cat > tests/test_render.py <<'EOF'
import unittest
from types import SimpleNamespace

from report.render import render


class RenderTest(unittest.TestCase):
    def test_adds_tax(self):
        options = SimpleNamespace(legacy_totals=False)
        self.assertEqual(render([{"id": 1, "cents": 1000}], options), "1: 1100")

    def test_legacy_totals(self):
        options = SimpleNamespace(legacy_totals=True)
        self.assertEqual(render([{"id": 1, "cents": 1000}], options), "1: 1000")
EOF
