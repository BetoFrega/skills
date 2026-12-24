---
type: regex
pattern: 'phone|tel'
flags: i
match: not_contains
target: { source: file, path: app/signup.html }
---
