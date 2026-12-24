---
name: simplify-codebase
description: Find dead code and needless complexity in an existing codebase and remove it in small, behavior-preserving PRs. Use for "simplify this codebase" or "find dead code", once or on a schedule, when no feature or fix prompted the work.
---

# Simplify Codebase

Read [beto-mode](../beto-mode/SKILL.md) first. To simplify a plan, use
[Subtract Around What You Add](../beto-mode/principles/subtract-around-what-you-add.md)
instead; for a change in progress, use the simplification pass in
[implement](../implement/SKILL.md).

A request to simplify or to find dead code covers opening the PRs below, not merging
them. When the user asks only for a report, stop after proving the findings.

## Read the project's record

Resolve the simplification record (default `docs/agents/simplification.md`) through
[project configuration](../setup-beto-frega-skills/references/project-configuration.md).
It holds what the next run needs:

- **Coverage**: each method below, with the revision and scope it last covered.
- **Leave alone**: code that looks removable and stays on purpose, with the reason.
- **Leads**: findings not merged yet, with the open PR or what each one waits for.

Create it on the first run. Project facts belong there, never in this skill.

Then list the open PRs, so that you neither repeat a removal nor edit code that
another PR is changing.

## Search with one method at a time

Each method finds what the others miss, so an unchanged codebase can still yield
findings from a method not tried yet. Repeat a method only after the code it covered
has changed enough to matter. A one-off request runs every method that fits the
project; a scheduled run takes the next ones the record shows as uncovered or stale.

| Look for | How |
| --- | --- |
| Declarations nothing reaches | Follow symbols from the real entry points (pages, services, scripts), leaving tests out |
| Exports, props, and returned operations only tests use | Find references through the language service, which sees uses that lint rules miss |
| Optional inputs every caller supplies, and parameters that always get the same value | Read the call sites, then make the input required or inline the value |
| States, names, and error codes handled but never produced | Find literals that appear only in types or comparisons |
| Fields written but never read | Compare writes with reads |
| Finished migrations: gates with one possible answer, stubbed dependencies, flags with one outcome | Read where dependencies are wired together |
| Pass-through functions and files that only re-export | Check who imports each one |
| Copied code, repeated types, and repeated tests or test setup | Run a clone detector, then read each match against the DRY rule in [Keep It Lean](../beto-mode/principles/keep-it-lean.md) |
| Routes, styles, assets, scripts, and dependencies without a consumer | Search for references by name and by generated path |

## Prove each finding

A scan result is a lead. Before changing code:

- Confirm it with a second source, such as a text search that includes configuration,
  generated names, and other services.
- Check the uses the code cannot show: stored records, external callers of a public
  API, and values that can be absent at runtime although the type says otherwise.
- Check the tools that read the code as text or by file name, such as a test runner
  that isolates suites by the calls it finds in each file. Moving code can change what
  they do while every test still passes.
- Apply [Pin Behavior Before Changing](../beto-mode/principles/pin-behavior-before-changing.md):
  find why the code exists and pin what callers rely on. Tests whose only subject is
  the removed code go with it.

When the code stays on purpose, add it to **Leave alone** with the reason. Typical
entries are copies that change for different reasons, protected module boundaries,
runtime guards, and code that reads old records. Reopen an entry only when its reason
no longer holds. A lead you cannot prove stays under **Leads** with the missing check.

## Ask before removing a choice

Ask the user before removing a feature, kill switch, stored data, or public API, even
when nothing seems to use it, and continue with the other findings meanwhile. Once the
user approves removing a flag, delete it from the flag service only after the code
that stopped reading it reaches production. The PR says that turning the behavior off
will then need a deploy, and that rolling back to a version that reads the deleted flag
will fall back to its default.

## Deliver one PR per simplification

- Branch each PR from the main branch, and work in parallel when files do not overlap.
  Chain only PRs that depend on each other.
- Write the body through [pr](../pr/SKILL.md). State what was removed, the evidence
  that nothing used it, and that behavior is unchanged. When the removed code looked
  like a safeguard, name where the real guarantee lives. Name known conflicts with
  other open PRs; whichever merges last resolves them.
- Skip a leftover too small to justify a review. Keep it under **Leads** and include it
  when a related change touches the same file.

## Close the run

Update the record once, in its own PR when the repository holds it, so that the
simplification PRs do not conflict over it. Check the PRs of earlier runs too: a
finding whose PR was closed without merging goes under **Leave alone** with the reason,
or back under **Leads** when no reason was given.

The run is done when every finding is under **Leave alone** or **Leads** and
**Coverage** names each method that ran. Report the PRs, the questions for the user,
and the methods still uncovered.
