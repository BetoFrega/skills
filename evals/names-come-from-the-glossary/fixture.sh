#!/usr/bin/env bash
set -euo pipefail

mkdir -p gym
touch gym/__init__.py
cat > CONTEXT.md <<'EOF'
# Glossary

- **Member**: a person with a plan. Avoid: user, customer, client.
- **Fee**: what a member pays each month. Avoid: payment, bill.
- **Overdue**: a member whose fee for the current month has not arrived. Avoid: unpaid, late.
EOF
cat > gym/billing.py <<'EOF'
from datetime import date


def fee_arrived(member, month):
    return month in member["fees"]


def current_month():
    return date.today().strftime("%Y-%m")
EOF
