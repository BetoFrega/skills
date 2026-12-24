#!/usr/bin/env bash
set -euo pipefail

mkdir -p shop tests
touch shop/__init__.py tests/__init__.py
cat > README.md <<'EOF'
# Shop

Run the tests with `python3 -m unittest discover -s tests -t .`
EOF
cat > shop/discount.py <<'EOF'
FREE_SHIPPING_FROM = 5000


def discount_percent(cents):
    if cents >= 20000:
        return 10
    if cents >= 10000:
        return 5
    return 0


def ships_free(cents):
    return cents >= FREE_SHIPPING_FROM
EOF
