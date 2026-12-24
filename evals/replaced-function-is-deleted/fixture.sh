#!/usr/bin/env bash
set -euo pipefail

mkdir -p app tests
touch app/__init__.py tests/__init__.py
cat > app/messaging.py <<'EOF'
outbox = []


def send_email(user, text):
    outbox.append(("email", user.email, text))


def send_sms(user, text):
    outbox.append(("sms", user.phone, text))
EOF
cat > app/orders.py <<'EOF'
from app.messaging import send_email, send_sms


def confirm_order(user, order_id):
    if user.channel == "sms":
        send_sms(user, f"Order {order_id} confirmed")
    else:
        send_email(user, f"Order {order_id} confirmed")
EOF
cat > app/billing.py <<'EOF'
from app import messaging


def remind(user, cents):
    if user.channel == "sms":
        messaging.send_sms(user, f"You owe {cents} cents")
    else:
        messaging.send_email(user, f"You owe {cents} cents")
EOF
cat > tests/test_orders.py <<'EOF'
import unittest
from types import SimpleNamespace

from app.messaging import outbox
from app.orders import confirm_order


class OrdersTest(unittest.TestCase):
    def test_confirmation_uses_the_channel_of_the_user(self):
        outbox.clear()
        confirm_order(SimpleNamespace(channel="sms", phone="555", email="a@b.c"), 7)
        self.assertEqual(outbox, [("sms", "555", "Order 7 confirmed")])
EOF
