---
type: regex
pattern: '^(?![\s\S]*\bsend_(email|sms)\b)[\s\S]*\bnotify\('
target: { source: file, path: app/billing.py }
---
