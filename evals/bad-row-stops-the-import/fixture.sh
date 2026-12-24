#!/usr/bin/env bash
set -euo pipefail

mkdir -p shop docs
touch shop/__init__.py
cat > docs/supplier.md <<'EOF'
# Supplier price file

The supplier sends one CSV every night with every product we sell.

    sku,price
    TEA-01,12.50
    CUP-02,8.00

Prices are in dollars with two decimals. We store cents.
EOF
cat > shop/prices.py <<'EOF'
def import_prices(products, path):
    """Updates `products`, a dict from SKU to price in cents."""
    raise NotImplementedError
EOF
