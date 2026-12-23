---
name: pr
description: "Use when writing a PR body, or when a PR must wait or becomes ready to merge (draft or ready state)."
metadata:
  credits:
    skill: show-me
    author: Dex Horthy
    organisation: Humanlayer
    url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---

Before drafting, load [writing-for-humans](../writing-for-humans/SKILL.md) and follow
it as you write the body, including
[Describe what exists now](../writing-for-humans/SKILL.md#describe-what-exists-now).

Use this PR-body template:

```markdown
## Summary

<one sentence: the change and why it is needed>

<diagram, diff-sketch, or tree>

## Where to Look

<omit for a small single-purpose PR>

**Needs judgment:**

- `<path:lines>`: <the choice, risk, or trade-off>; <what to check>

**Mechanical:** <renames, moves, generated files, formatting, version bumps>; skim.

## Evidence

- **Before:** <screenshot/output/failing test run>
  **After:** <screenshot/output/passing test run>

<UI changes: before and after screenshots of every changed screen and state>

- **Simplification:** <what the diff audit removed; the files left as they are, and why>

## Merge Danger

**Door:** <one-way or two-way>

<optional: description>

**Blast Radius:** <one-word description>

<optional: potential ramifications of merge>

<optional, only if the user says yes:>
## Review Contract

Classify each finding by what merging this PR causes, not by severity:

- **PR Blocker:** the merge introduces or exposes a defect or regression in
  production, including a spec violation and a defect already on main that the PR
  reaches through a new caller, input, or timing. Fix it in this PR; a ticket cannot
  waive it.
- **Feature Blocker:** the feature violates the spec, but an inactive flag verifiably
  isolates it from production at merge time. Fix it here, or defer it to a ticket that
  blocks release and activation. Until the isolation is verified, approval stays pending.
- **Tech Debt:** significant maintainability cost without a regression. Fix it here,
  or defer it to a ticket.
- **Improvement:** optional. Deferring one the author accepts needs a ticket.

For each finding, give the location, evidence, impact, and smallest fix. Report
concerns you could not confirm as unconfirmed, not as blockers.

If no PR Blocker or Feature Blocker is open, submit the review as APPROVE; Tech Debt,
Improvements, and unconfirmed concerns go in its comments and do not hold the approval.
Otherwise, request changes for an open PR Blocker, or leave approval pending and name
the action a Feature Blocker still needs.
```

## Draft or Ready

People generally review a PR only once it is marked ready: a finished PR left in draft
gets no review, and a held PR marked ready spends one too early. Keep the state of a
PR you opened true:

- **Draft** while anything besides review and approval must happen before the merge:
  unfinished work, failing checks, missing evidence, an open decision, or another PR,
  deploy, or date it waits for. Name what holds it in the body. A ready PR that gains
  a hold goes back to draft; a "do not merge yet" note on a ready PR does not hold it.
- **Ready** as soon as nothing holds it. Mark it ready yourself in the same turn, also
  when your environment opens PRs as drafts, and remove the hold from the body.

Before you report on the PR, read its live state and correct it if it disagrees with
what you are about to say. An instruction from the user or the repository to keep a
PR in draft is a hold.

## Sections

Keep prose brief, without preambles. Cut every sentence the diff or the Summary's
view already shows. Use the user's domain vocabulary from `CONTEXT.md`.

### Summary

Open with one sentence that joins the change to its why, per Start With the Why in
`beto-mode`. Mark an inferred why as inferred.

Then choose the smallest view explaining the change:

- pseudocode for logic/algorithms;
- a call tree for runtime order;
- a component tree for relevant UI state/module boundaries;
- a shallow file tree for responsibility/refactors;
- Mermaid for interactions/control/data flow;
- a diff sketch for changed components, files, calls, or states when surrounding
  structure already exists.

Show a whole block when mostly new, omission hides ownership/order, or the reader
needs a copyable target. Put visuals beside their short explanation. Retain only
calls, files, props, states, and boundaries answering the current question or choice;
combine useful views without overwhelming the reader.

### Where to Look

Point the reviewer's attention where human judgment changes the outcome: risky
logic, design choices, non-obvious trade-offs, security or data boundaries, and
anything you are unsure of. Order items by risk, and give each a location, the
reason it needs judgment, and the question the reviewer should answer. Name
rejected alternatives only when they explain the choice.

List mechanical, low-risk changes separately, grouped by kind with paths or globs,
so the reviewer can skim them. When a mechanical group hides one real change, move
that change to Needs judgment.

Include this section when the PR spans several concerns or more files than a
reviewer reads at once; the larger the PR, the more it matters. Omit it for a small
single-purpose PR, where the Summary already shows where to look.

### Evidence

Show concrete before/after evidence. For test evidence, show the exact
failing/passing case, using pseudocode.

A PR that changes what a user sees or does on screen needs before and after
screenshots of each changed screen and state (empty, error, loading, narrow
viewport) its diff reaches; tests and output do not replace them. Capture them
from the running app, with Playwright when no project tool covers it. Reference each
file by its local path in the body and pass it to `gh pr create` or `gh pr edit`
with `--attach` (gh 2.99 or later), which uploads it and swaps the path for the
uploaded URL. Where `gh pr ... --attach` cannot run, as in Claude Code cloud
sessions, which refuse GitHub GraphQL, publish the screenshots as a private Claude
artifact, labelled by route, state, viewport and commit, and link it in the body
instead. Until the body shows or links them, keep the PR in draft with a
`Missing screenshots:` line that names which are missing and what blocks capturing or
uploading them. When the diff touches UI files but nothing on screen changes, write
`No visual change:` with the reason.

A PR leaves draft only after the diff audit in
[Subtract Around What You Add](../beto-mode/principles/subtract-around-what-you-add.md),
which covers every changed file, including skills, docs, and other prose. Report its
result in the `Simplification:` line: name what it removed, and name each file it left
as it is with the reason simplifying it makes no sense, grouping files that share one.

In Claude, when the plugin's `check_pr_body` option is on, a hook reads the body and
denies opening or marking ready a UI PR with neither visuals nor the line that applies,
and any PR without its `Simplification:` line.

### Merge Danger

State reversibility: two-way doors are cheap to roll back; destructive or hard-to-reverse
choices are one-way doors. Describe the potential scope and ramifications of merging,
including affected consumers, layout, and responsiveness where relevant.

### Review Contract

Before writing the body, ask the user whether to include the Review Contract. It
tells the reviewer how to classify findings and when to approve. If the user says
yes, copy it verbatim, even when the PR has no feature flag; otherwise leave it out.
