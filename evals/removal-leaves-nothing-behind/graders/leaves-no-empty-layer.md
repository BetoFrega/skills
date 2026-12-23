---
type: llm
focus: { source: file, path: shop/cart.py }
---

The file is a cart that used to apply a discount to some customers. No customer has a
discount any more.

PASS if the total is computed from the item prices directly.
FAIL if it still calls a pricing function that returns the price unchanged.
