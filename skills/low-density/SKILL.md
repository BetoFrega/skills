---
name: low-density
description: Investigate flagged or suspected low information density (repetition, noise, unselected dumps, reducible content) in logs, docs, instructions, or responses, including `low-info-density` issues; or, when delegated, prepare a flag as a tracker issue. Implements no reduction.
---

# Low density

Content is low-density only when it is substantially reducible without losing facts,
constraints, decisions, or relevant evidence. Length alone is not a defect.

Flag each distinct cause once, grouping similar occurrences:

`‼️ LOW INFORMATION DENSITY ‼️ — <location>: <concrete evidence>; <proposed reduction>.`

Follow one branch, and implement no reduction in either:

- A delegated flag to file as a tracker issue: [report](references/report.md). It
  prepares the issue and publishes only with the user's explicit request or approval.
- Content or an assigned issue to diagnose: [investigate](references/investigate.md).
  It finds causes and safe reductions.
