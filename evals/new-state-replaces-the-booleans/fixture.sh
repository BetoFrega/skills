#!/usr/bin/env bash
set -euo pipefail

mkdir -p gym tests
touch gym/__init__.py tests/__init__.py
cat > gym/subscription.py <<'EOF'
class Subscription:
    def __init__(self):
        self.active = True
        self.canceled = False

    def cancel(self):
        self.active = False
        self.canceled = True

    def can_enter(self):
        return self.active and not self.canceled

    def label(self):
        if self.canceled:
            return "Canceled"
        if self.active:
            return "Active"
        return "Unknown"
EOF
cat > tests/test_subscription.py <<'EOF'
import unittest

from gym.subscription import Subscription


class SubscriptionTest(unittest.TestCase):
    def test_canceled_member_cannot_enter(self):
        subscription = Subscription()
        subscription.cancel()
        self.assertFalse(subscription.can_enter())
        self.assertEqual(subscription.label(), "Canceled")
EOF
