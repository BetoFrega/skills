#!/usr/bin/env bash
set -euo pipefail

mkdir -p shop docs
touch shop/__init__.py
cat > shop/config.py <<'EOF'
SUPPLIER_TIMEOUT_SECONDS = 2
EOF
cat > shop/checkout.py <<'EOF'
from shop.config import SUPPLIER_TIMEOUT_SECONDS


def place_order(supplier, order):
    """Runs inside the checkout request."""
    supplier.reserve(order, timeout=SUPPLIER_TIMEOUT_SECONDS)
    order.confirm()
EOF
cat > docs/operations.md <<'EOF'
# Operations

- The load balancer ends a checkout request after 30 seconds. The code around the
  supplier call takes up to 3 seconds.
- Time the supplier took to answer a reservation last month, in seconds: half of the
  calls 1.1, 95% 4.0, 99% 9.5, slowest 14.
EOF
