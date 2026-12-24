---
description: 'Migrate Callers, Then Delete Legacy: the old functions go in the same change.'
max_turns: 60
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]
---

Add notify(user, text) to app/messaging.py to replace send_email and send_sms. It should pick the channel from user.channel.
