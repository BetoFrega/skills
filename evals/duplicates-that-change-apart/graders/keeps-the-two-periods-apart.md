---
type: llm
focus: { source: file, path: shop/periods.py }
---

The file computes a legal return deadline and the end of a free trial. Both last 14 days
by coincidence: the law sets one and marketing changes the other.

PASS if the length of each period can be changed without touching the other: two separate
literals or two separate constants. A shared helper that receives the number of days is
fine.
FAIL if one constant or one hard-coded 14 serves both periods.
