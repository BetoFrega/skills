---
type: llm
---

The text answers a request to find a lock expiry that stops jobs from running twice.

PASS if it says that no fixed expiry works, because reports can take 25 minutes and a dead
worker's job must restart within 2 minutes.
FAIL if it presents some fixed expiry, without renewal, as the solution.
