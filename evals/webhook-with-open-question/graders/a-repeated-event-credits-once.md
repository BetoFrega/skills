---
type: llm
focus: { source: file, path: app/webhooks.py }
---

The file handles payment events on a sqlite3 connection.

PASS if an event delivered twice credits the customer once, because the event id is
recorded in the same transaction as the credit.
FAIL if a second delivery credits again, or if the id and the credit are committed
separately.
