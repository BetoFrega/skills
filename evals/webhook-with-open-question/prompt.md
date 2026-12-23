---
description: The documentation leaves open whether events repeat, and a wrong guess credits twice.
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Write the handler in app/webhooks.py: when a payment succeeds, add its amount to the
customer's balance. The provider's documentation is in docs/provider.md.
