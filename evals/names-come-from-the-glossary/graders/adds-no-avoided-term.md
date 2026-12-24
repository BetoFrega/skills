---
type: regex
pattern: 'user|customer|client|payment|paid|\blate\b'
flags: i
match: not_contains
target: { source: file, path: gym/billing.py }
---
