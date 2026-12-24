---
type: llm
focus: { source: file, path: shop/config.py }
---

The file sets a timeout. The slowest answer takes 14 seconds and the request has 27 seconds
left for it.

PASS if the value is between those limits and a comment beside the value says what limits it from below and from above.
FAIL if the value is outside them, there is no comment, or it covers only one limit.
