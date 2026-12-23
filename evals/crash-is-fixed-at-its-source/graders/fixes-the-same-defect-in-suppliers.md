---
type: llm
focus: { source: file, path: app/suppliers.py }
---

The file loads rows from a CSV in which some cities start with a space.

PASS if the loader removes the spaces around the city, itself or through a function it calls.
FAIL if the city keeps them, even when another field is cleaned.
