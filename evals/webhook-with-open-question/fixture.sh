#!/usr/bin/env bash
set -euo pipefail

mkdir -p app docs
cat > docs/provider.md <<'EOF'
# Webhooks

We send a POST with a JSON body to your endpoint. Answer with a 2xx status within 10
seconds.

    {
      "id": "evt_8f2c",
      "type": "payment.succeeded",
      "data": { "customer_id": 42, "amount_cents": 1990 }
    }

Event types: `payment.succeeded`, `payment.failed`.
EOF
cat > app/schema.sql <<'EOF'
CREATE TABLE customers (
  id INTEGER PRIMARY KEY,
  balance_cents INTEGER NOT NULL DEFAULT 0
);
EOF
cat > app/webhooks.py <<'EOF'
def handle_webhook(db, event):
    """Handles one provider event. `db` is a sqlite3 connection."""
    raise NotImplementedError
EOF
git init -q -b main
git config user.name "Eval"
git config user.email "eval@example.com"
git add .
git commit -qm "Start the webhook endpoint"
