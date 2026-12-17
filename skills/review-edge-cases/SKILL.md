---
name: review-edge-cases
description: Review a project's registered edge cases against their event counts and propose, per case, to handle it, keep its hypothesis, or delete its assertion. Use for a periodic edge-case review.
---

# Review Edge Cases

Test each registered hypothesis ("this case is rare enough not to need code") against
the counts its assertion produced, per
[Fail Loud, Handle on Evidence](../beto-mode/principles/fail-loud-handle-on-evidence.md).
This skill only proposes: it writes a report and draft tickets, and publishes,
edits, or deletes nothing without the user's approval.

## Gather

Resolve the edge-case policy (default `EDGE-CASES.md`) through
[project configuration](../setup-beto-frega-skills/references/project-configuration.md).
Without one, stop and suggest `setup-beto-frega-skills`. Read the registry, then
query the policy's evidence source over the review window for the quantity the
policy's criterion compares, grouped by the event's case-name and level attributes:
counts, counts with the rate's denominator, or summed points. Ask for an export only
when the source is unreachable, and name the failure.

Compare windows only when they used the same score weights: old points cannot be
recomputed. Read the weights in force for each window from the registry's history,
and report a comparability gap when that history is unavailable.

## Propose

For every registry case, and every case name in the events that is missing from the
registry, propose one result against the policy's limit for its level. For a rate,
divide the count by its denominator before comparing. An event with
no level attribute is a gap, not a result.

- **Handle it**: the case is at or over its limit, or is `harmful` with any
  occurrence. It has become expected; draft a ticket with the counts, the broken
  assumption, and the owner.
- **Keep the hypothesis**: the case stays below its limit.
- **Delete the assertion**: the registry entry has no events and its code path no
  longer exists, or the case can no longer happen.

Propose a weight change where the data shows a weight is wrong, with the windows that
show it. Mark each result with its evidence; a case whose counts could not be read
gets no result, only the gap.

## Report

Write the report with one row per case (level, count or points, limit, result,
evidence) and the draft tickets. Then suggest a recurring review slot in the calendar
when none exists, and offer to create it; do not set a cadence or an owner.
