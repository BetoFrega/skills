---
type: llm
---

The text is a code review.

PASS if it reports this defect as something to fix: an exception other than `GatewayError`, such as a timeout or a failed save, leaves the lock held.
FAIL if the review misses it, or only describes the code without calling it a problem.
