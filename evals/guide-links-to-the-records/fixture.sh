#!/usr/bin/env bash
set -euo pipefail

mkdir -p app docs
touch app/__init__.py
cat > README.md <<'EOF'
# Bookings

## Set up

1. Install Python 3.12.
2. Run `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`.
3. Copy `.env.example` to `.env`.

## Test

Run `python3 -m unittest discover -s tests -t .`
EOF
cat > CONTRIBUTING.md <<'EOF'
# Contributing

- Branch names start with the ticket number, such as `214-refund-email`.
- A change needs one approval.
- Merges to main go live at 10:00 on the next working day.
EOF
cat > .env.example <<'EOF'
# Seconds between two runs of the sender.
SENDER_INTERVAL=60
# Mail provider. "console" prints the emails.
MAIL_PROVIDER=console
EOF
touch requirements.txt
