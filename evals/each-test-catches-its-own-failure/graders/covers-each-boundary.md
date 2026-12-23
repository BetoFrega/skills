---
type: llm
focus: { source: file, path: tests/test_discount.py }
---

The file tests a discount that changes at 5,000, 10,000 and 20,000 cents.

PASS if, for each of the three values, a test asserts the result at exactly that value.
FAIL if a value is missing, or appears only in a comment or outside an assertion.
