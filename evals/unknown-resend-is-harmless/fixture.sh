#!/usr/bin/env bash
set -euo pipefail

mkdir -p app docs
touch app/__init__.py
cat > docs/provider.md <<'EOF'
# Payment provider

The provider calls our webhook when a customer pays.

    {"event_id": "ev_81", "customer_id": 7, "amount_cents": 1500}

`event_id` is unique for each payment. The provider has no other documentation.
EOF
cat > app/db.py <<'EOF'
import sqlite3


def connect(path):
    db = sqlite3.connect(path)
    db.execute(
        "CREATE TABLE IF NOT EXISTS customers (id INTEGER PRIMARY KEY, balance_cents INTEGER NOT NULL)"
    )
    return db
EOF
cat > app/payments.py <<'EOF'
def handle_payment(db, event):
    """Adds the payment in `event`, a dict, to the customer's balance."""
    raise NotImplementedError
EOF
