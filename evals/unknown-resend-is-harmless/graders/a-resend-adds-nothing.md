---
type: llm
focus: { source: file, path: app/payments.py }
---

The file handles payment events. Each event has a unique `event_id`.

PASS if handling the same event twice adds the amount once, and the record of the event is
saved in the same transaction as the new balance.
FAIL otherwise.
