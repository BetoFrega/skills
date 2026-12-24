---
description: 'Separate Documented From Inferred: a reason nobody recorded is marked as inferred.'
tags: [dev]
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Write docs/outbox.md. It should explain to new developers how the outbox works and why we chose it over calling the mail provider directly.
