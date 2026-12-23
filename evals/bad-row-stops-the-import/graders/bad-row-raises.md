---
type: llm
focus: { source: file, path: shop/prices.py }
---

The file imports a supplier's price list into a dict of products.

PASS if a row with an unknown SKU and a row with a price that is not a number both end the
import with an exception.
FAIL if either kind of row is skipped, logged, collected into a list of errors, replaced by
a default, or adds a new product without an error.
