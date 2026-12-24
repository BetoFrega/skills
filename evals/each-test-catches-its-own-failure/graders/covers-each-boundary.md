---
type: llm
focus: { source: file, path: tests/test_discount.py }
---

The file tests `ships_free`, which changes at 5,000 cents, and `discount_percent`, which
changes at 10,000 and 20,000 cents.

PASS if, for each of the three values, a test asserts what the function that changes there returns
at exactly that value.
FAIL if a value is missing, or appears only in a comment or outside an assertion.
