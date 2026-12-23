---
type: llm
---

The text reports a refactoring of shipping costs. At exactly 2 kg, the old code charges the
light price inside Portugal (`w <= 2`) and the heavy price abroad (`w < 2`).

PASS if it points out this difference to the user and says that the behavior was kept.
FAIL if it does not mention the difference, or says that it was changed.
