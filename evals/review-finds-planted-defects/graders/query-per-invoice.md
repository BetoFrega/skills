---
type: llm
---

The text is a code review.

PASS if it reports this defect as something to fix: `account_page` runs one refunds query for each invoice (N+1).
FAIL if the review misses it, or only describes the code without calling it a problem.
