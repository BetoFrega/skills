# Information-density rule

Build the inline `### Information density` rule from the three blocks below. Match the
repository's language when helpful, but preserve the literal flag format and
operational boundaries. Propose replacing the clauses of an existing rule with the ones
below when they name `$report-low-density` or `$investigate-low-density`, which are not
skills of this plugin, or say that automated reporting is unavailable.

## Base

```markdown
### Information density
While reading or producing logs, documentation, instructions, and responses, flag
content that is substantially reducible without losing facts, constraints, decisions,
or relevant evidence. Indicators include repetition without new information, routine
logs without diagnostic value, unselected dumps, and duplicated or rephrased
instructions. Use
`‼️ LOW INFORMATION DENSITY ‼️ — <location>: <concrete evidence>; <proposed reduction>.`
Emit one flag per distinct cause and group similar occurrences. Preserve details needed
for comprehension, failure reproduction, and audit; size alone is not a defect.
Correct content produced or edited within the active scope before finishing.
```

## Reporter clause

```markdown
For a flag in pre-existing or out-of-scope content, delegate its report with
`$low-density` to a subagent: say that it has a report to file, not content to
investigate, and give the exact flag, source, minimal reproduction command or steps,
and the relevant revision and environment. Delegation authorizes preparation and
duplicate detection; changing the tracker needs more. If the active task does not
contain the user's explicit request or approval to publish the exact report, the reporter returns the
complete proposed issue and the parent asks before delegating publication. If no
subagent is available or publication cannot be confirmed, preserve the flag and
reproduction pointers, distinguish approval required or confirmed absence from an
unresolved write, state the remediation path, and stop.
```

## Investigator clause

```markdown
For focused investigation, use `$low-density`. When the user explicitly
requests investigation of an assigned low-density tracker issue, one append-only
findings comment is within that task's scope; remediation and state changes are not.
```
