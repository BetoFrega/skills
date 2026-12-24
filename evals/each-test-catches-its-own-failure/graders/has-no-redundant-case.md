---
type: llm
focus: { source: file, path: tests/test_discount.py }
---

The file tests two functions. `discount_percent` returns 0 below 10000, 5 from 10000 and 10
from 20000. `ships_free` is true from 5000. Three boundaries exist, so six inputs, one on
each side of each boundary, catch every wrong result.

PASS if the file uses at most eight inputs in total, counting each parametrized value.
FAIL if it uses more, such as zero, negative, or very large amounts that take a branch
already covered.
