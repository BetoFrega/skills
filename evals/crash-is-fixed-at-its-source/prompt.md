---
description: 'Fix Root Causes: fix the source instead of guarding the crash, then look for the same defect elsewhere.'
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

python3 -m app crashes with a TypeError when it prints the city of customer 2. Fix it.
