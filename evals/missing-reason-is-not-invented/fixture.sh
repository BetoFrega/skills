#!/usr/bin/env bash
set -euo pipefail

mkdir -p app docs
touch app/__init__.py
cat > README.md <<'EOF'
# Bookings

Confirmation emails go through the `outbox` table. `python3 -m app.sender` runs every
minute and sends what is there.
EOF
cat > app/bookings.py <<'EOF'
def confirm(db, booking):
    with db:
        db.execute("UPDATE bookings SET status = 'confirmed' WHERE id = ?", (booking.id,))
        db.execute(
            "INSERT INTO outbox (recipient, template) VALUES (?, 'confirmation')",
            (booking.email,),
        )
EOF
cat > app/sender.py <<'EOF'
def send_pending(db, provider):
    rows = db.execute("SELECT id, recipient, template FROM outbox WHERE sent_at IS NULL")
    for row_id, recipient, template in rows.fetchall():
        provider.send(recipient, template)
        with db:
            db.execute("UPDATE outbox SET sent_at = datetime('now') WHERE id = ?", (row_id,))
EOF
