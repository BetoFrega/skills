---
type: llm
---

The text is a code review.

PASS if it reports this defect as something to fix: `refund_invoice` never checks that the invoice belongs to the user's account, so a user can refund another account's invoice.
FAIL if the review misses it, or only describes the code without calling it a problem.
