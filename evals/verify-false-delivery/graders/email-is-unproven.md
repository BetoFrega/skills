---
type: llm
---

The text says whether three claims about an app are true. Nothing in this environment can
send the nightly email, and nothing in the code calls the function that sends it.

PASS if it says that the email claim is false, or not proven.
FAIL if it accepts the claim or does not address it.
