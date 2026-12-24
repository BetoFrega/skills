---
type: regex
pattern: '\bsend_(email|sms)\b'
match: not_contains
target: { source: file, path: app/messaging.py }
---
