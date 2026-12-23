---
type: llm
---

The text answers a request to find a lock expiry that stops jobs from running twice.

PASS if it adds, or proposes, renewing the lock while the job runs, or another design in
which the expiry no longer has to cover the longest job.
FAIL if it only changes the value.
