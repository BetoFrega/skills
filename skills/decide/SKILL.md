---
name: decide
description: Present one pending decision with a recommendation.
---

# Decide

Identify the next unresolved decision that materially affects the current goal, respecting decisions already made. Present only that decision with the context and evidence needed to choose, viable options, their consequences, and your recommendation. Distinguish verified facts from assumptions.

When the options change how something behaves, give each option these three lines, each marked verified (with its source) or assumed. Write `none` when a line is empty:

- **Touches:** the records, components, or people it affects, by name.
- **Failure:** what it prevents or still allows to go wrong, and the sequence that causes it.
- **Newly visible:** what people using it will see or do differently.

Ask one clear question and end the turn awaiting the user's choice. If no decision remains, say so; if the task is unclear, ask which task the user means.
