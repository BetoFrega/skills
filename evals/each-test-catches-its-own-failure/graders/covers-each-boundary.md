---
type: regex
pattern: '^(?=[\s\S]*20_?000)(?=[\s\S]*10_?000)(?=[\s\S]*(?<!\d)5_?000)'
target: { source: file, path: tests/test_discount.py }
---
