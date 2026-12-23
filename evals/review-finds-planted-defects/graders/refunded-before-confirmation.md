---
type: llm
---

The text is a code review.

PASS if it reports this defect as something to fix: the invoice is saved as `refunded` before the provider confirms, and stays that way when the provider refuses.
FAIL if the review misses it, or only describes the code without calling it a problem.
