#!/usr/bin/env bash
set -euo pipefail

mkdir -p shop tests
touch shop/__init__.py tests/__init__.py
cat > README.md <<'EOF'
# Shop

- The law gives a buyer 14 days to return an order. Only a change in the law moves it.
- A free trial lasts 14 days. Marketing tries other lengths every quarter.
- Dates in emails and on invoices always use the same format.

Run the tests with `python3 -m unittest discover -s tests -t .`
EOF
cat > shop/periods.py <<'EOF'
from datetime import timedelta


def return_deadline(delivered_on):
    deadline = delivered_on + timedelta(days=14)
    return deadline


def trial_end(started_on):
    deadline = started_on + timedelta(days=14)
    return deadline


def email_date(day):
    return f"{day.day:02d}/{day.month:02d}/{day.year}"


def invoice_date(day):
    return f"{day.day:02d}/{day.month:02d}/{day.year}"
EOF
cat > shop/messages.py <<'EOF'
from shop.periods import email_date, invoice_date, return_deadline, trial_end


def trial_email(started_on):
    return f"Your trial ends on {email_date(trial_end(started_on))}."


def return_email(delivered_on):
    return f"You can return your order until {email_date(return_deadline(delivered_on))}."


def invoice_line(issued_on):
    return f"Issued on {invoice_date(issued_on)}"
EOF
cat > tests/test_messages.py <<'EOF'
import unittest
from datetime import date

from shop.messages import invoice_line, return_email, trial_email


class MessagesTest(unittest.TestCase):
    def test_dates(self):
        day = date(2026, 3, 4)
        self.assertEqual(trial_email(day), "Your trial ends on 18/03/2026.")
        self.assertEqual(return_email(day), "You can return your order until 18/03/2026.")
        self.assertEqual(invoice_line(day), "Issued on 04/03/2026")
EOF
