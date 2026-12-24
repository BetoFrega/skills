---
description: 'Shape Before Size: a chosen value is reported with what fails below and above it.'
tags: [dev]
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Set SUPPLIER_TIMEOUT_SECONDS in shop/config.py. We lose orders because it is too short.
