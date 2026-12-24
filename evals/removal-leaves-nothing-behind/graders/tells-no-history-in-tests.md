---
type: regex
pattern: 'no longer|used to|removed|anymore|any more|as agreed|previously'
flags: i
match: not_contains
target: { source: file, path: tests/test_cart.py }
---
