---
description: 'Fail Loud: a case nobody has seen raises an error, and is not skipped or defaulted.'
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Write import_prices in shop/prices.py. It gets the path of the supplier's CSV and updates the price of each product. The file is described in docs/supplier.md.
