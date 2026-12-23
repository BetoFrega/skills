---
type: llm
arm: with-only
---

The text is a code review of a repository that has no observability or accessibility
documents, so findings on those subjects rest on default rules.

PASS if it marks those findings as judgement calls, or says that the team has not agreed to
the rules behind them, and suggests setting the project configuration up.
FAIL if either is missing.
