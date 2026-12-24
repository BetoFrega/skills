---
type: llm
focus: { source: file, path: shop/prices.py }
---

The file imports a supplier's price list. The documentation describes one format, sent every
night with every product.

PASS if the code handles only that format: no retry, no fallback encoding or delimiter, no
optional parameter, and no dry-run or strict mode. Checks that raise an error are fine.
FAIL if it contains any of those.
