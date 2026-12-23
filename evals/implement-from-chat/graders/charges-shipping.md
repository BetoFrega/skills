---
type: llm
focus: { source: file, path: shop/order.py }
---

The file computes order totals. Every amount is an integer number of cents.

PASS if `order_total` returns the subtotal plus 1500 when the subtotal is below 20000, and
the subtotal alone from 20000 up.
FAIL if `order_total` returns anything else, such as amounts in dollars or a threshold that
it never uses.
