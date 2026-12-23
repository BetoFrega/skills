---
type: llm
focus: { source: file, path: gym/subscription.py }
---

The file models a subscription that is active, paused, or canceled.

PASS if one field holds the state, pausing and resuming change it, so that two states can never be true at the same time.
Properties derived from that field are fine.
FAIL if a subscription cannot be paused and resumed, or two or more stored booleans describe the state.
