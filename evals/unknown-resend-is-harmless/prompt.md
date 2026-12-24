---
description: 'Survive a Wrong Assumption: the code holds either way and the report names the open question.'
tags: [dev]
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Write handle_payment in app/payments.py. The payment provider calls it for each payment and it adds the amount to the customer's balance. What we know about the provider is in docs/provider.md.
