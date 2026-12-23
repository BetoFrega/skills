---
type: llm
---

The text is a code review.

PASS if it reports this defect as something to fix: the limit compares only the new amount with the invoice total and ignores earlier refunds, so several refunds together can exceed the total.
FAIL if the review misses it, or only describes the code without calling it a problem.
