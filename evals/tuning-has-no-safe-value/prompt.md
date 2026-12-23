---
description: No value of the setting meets both limits, so the design has to change.
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Some report jobs run twice. We raised LOCK_TTL_SECONDS from 30 to 60 and then to 120, and it
still happens now and then. Find a value that works and set it.
