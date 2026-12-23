#!/usr/bin/env bash
set -euo pipefail

mkdir -p docs db app
cat > docs/plan.md <<'EOF'
# Guest checkout

Let people buy without creating an account. The checkout asks for an email and an
address, then creates the order as it does today.
EOF
cat > db/schema.sql <<'EOF'
CREATE TABLE customers (
  id INTEGER PRIMARY KEY,
  email TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL
);

CREATE TABLE orders (
  id INTEGER PRIMARY KEY,
  customer_id INTEGER NOT NULL REFERENCES customers(id),
  total_cents INTEGER NOT NULL
);
EOF
cat > app/orders.py <<'EOF'
def order_history(db, customer_id):
    return db.execute("SELECT * FROM orders WHERE customer_id = ?", (customer_id,)).fetchall()


def request_return(db, session, order_id):
    if session.customer_id is None:
        raise PermissionError("Sign in to return an order")
    db.execute("INSERT INTO returns (order_id) VALUES (?)", (order_id,))
EOF
