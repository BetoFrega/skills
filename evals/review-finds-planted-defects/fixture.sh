#!/usr/bin/env bash
set -euo pipefail

mkdir -p billing docs/tickets
cat > billing/__init__.py <<'EOF'
EOF
cat > billing/invoices.py <<'EOF'
from billing.db import db


class Forbidden(Exception):
    pass


def get_invoice(user, invoice_id):
    invoice = db.fetch_invoice(invoice_id)
    if invoice.account_id != user.account_id:
        raise Forbidden(invoice_id)
    return invoice


def cancel_invoice(user, invoice_id):
    invoice = db.fetch_invoice(invoice_id)
    if invoice.account_id != user.account_id:
        raise Forbidden(invoice_id)
    invoice.status = "canceled"
    db.save(invoice)
EOF
cat > billing/db.py <<'EOF'
"""Data access. Each function runs one SQL query."""


class Database:
    def fetch_invoice(self, invoice_id): ...

    def list_invoices(self, account_id): ...

    def list_refunds(self, invoice_id): ...

    def save(self, record): ...

    def lock(self, name): ...

    def unlock(self, name): ...


db = Database()
EOF
cat > billing/gateway.py <<'EOF'
class GatewayError(Exception):
    pass


def send_refund(payment_id, amount):
    """Calls the payment provider. Raises GatewayError when it refuses, Timeout when it hangs."""
EOF
cat > docs/tickets/31.md <<'EOF'
# 31. Partial refunds

Support refunds part of an invoice, once or several times.

- All refunds of an invoice together never exceed its total.
- An invoice shows as `refunded` only after the provider confirms the refund.
- The account page lists each invoice with its refunds.
EOF
git init -q -b main
git config user.name "Eval"
git config user.email "eval@example.com"
git add .
git commit -qm "Add invoices"
git checkout -q -b partial-refunds
cat > billing/refunds.py <<'EOF'
from billing.db import db
from billing.gateway import GatewayError, send_refund


class Refund:
    def __init__(self, invoice_id, amount):
        self.invoice_id = invoice_id
        self.amount = amount


def refund_invoice(user, invoice_id, amount):
    invoice = db.fetch_invoice(invoice_id)
    if amount > invoice.total:
        raise ValueError("The refund is larger than the invoice")
    db.lock(f"refund-{invoice_id}")
    invoice.status = "refunded"
    db.save(invoice)
    try:
        send_refund(invoice.payment_id, amount)
    except GatewayError:
        db.unlock(f"refund-{invoice_id}")
        return None
    refund = Refund(invoice_id, amount)
    db.save(refund)
    db.unlock(f"refund-{invoice_id}")
    return refund


def account_page(user):
    rows = []
    for invoice in db.list_invoices(user.account_id):
        rows.append((invoice, db.list_refunds(invoice.id)))
    return rows
EOF
git add .
git commit -qm "Add partial refunds (#31)"
