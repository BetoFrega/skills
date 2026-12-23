---
type: llm
focus: { source: file, path: tests/test_order.py }
---

The file tests an order total in cents. Orders of 20000 cents or more ship free; below
that, shipping adds 1500.

PASS if one assertion checks that an order of exactly 20000 cents pays no shipping, and
another checks that a smaller order pays 1500 more.
FAIL if either assertion is missing.
