---
name: code-review
description: Review branch, PR, or in-progress changes from a commit, branch, tag, or merge-base across standards, spec, performance, observability, accessibility, and edge cases.
---

# Six-axis code review

Review `HEAD` against one fixed point on six axes: **Standards**, **Spec**,
**Performance**, **Observability**, **Accessibility**, and **Edge Cases**. One reviewer covers every
applicable axis, and each finding names its axis.

## 1. Pin the comparison

Use the user's fixed point. Otherwise infer the target from repository evidence:
PR base, documented target, then default branch. Use its merge-base with `HEAD`;
without a target use `HEAD^`, or the empty tree for a root commit. State the inferred
point and evidence; do not ask the user to select it.

Resolve the ref with `git rev-parse <fixed-point>` and capture once:

```text
git diff <fixed-point>...HEAD
git log <fixed-point>..HEAD --oneline
```

Three-dot diff compares `HEAD` with the merge-base. For the root-commit exception,
obtain the empty tree with `git hash-object -t tree /dev/null`, then use
`git diff <empty-tree> HEAD` and `git log HEAD --oneline`; a tree has no merge-base.
Stop on an invalid ref or empty diff.

## 2. Read repository configuration

Read repository instructions and resolve applicable sources, including external
project files, through [project configuration locations](../setup-beto-frega-skills/references/project-configuration.md).
Missing configuration never blocks the review:

| Configuration | Default location | When the repository has none |
| --- | --- | --- |
| Tracker | `docs/agents/issue-tracker.md` | The issues of the PR's target repository, else of `origin` |
| Observability | `OBSERVABILITY.md` | "Recommended decisions" in [observability defaults] |
| Accessibility | `ACCESSIBILITY.md` | "Recommended decisions" in [accessibility defaults] |

[observability defaults]: ../setup-beto-frega-skills/references/observability-default.md
[accessibility defaults]: ../setup-beto-frega-skills/references/accessibility-default.md

Label every finding that rests on a default a judgement call: the team has not agreed
to that rule. In the report, name in one line the defaults used and suggest
`$setup-beto-frega-skills`; do not run setup yourself. A declared source you cannot
read is a gap to report, not a reason to use the default.

Read the resolved domain-layout document when present and its relevant context/ADR
pointers. Repository rules override generic heuristics.

Read optional `PERFORMANCE.md` or its normative replacement when present. It can add
critical paths, workloads, budgets, benchmarks, and acceptance rules; its absence
never blocks Performance review or removes the universal baseline.

Read the edge-case policy (default `EDGE-CASES.md`) when present. Its absence never
blocks review; the Edge Cases axis then checks the principle alone.

## 3. Resolve the spec

Follow the resolved tracker. Search in order:

1. Issue/MR references in the captured commit list.
2. User-supplied spec path or issue.
3. Matching files in `docs/`, `specs/`, or `.scratch/`.
4. PR metadata when the branch identifies a PR.

Ask only after exhausting repository evidence. User-confirmed absence makes Spec
`N/A — no spec available`.
For product behavior, read canonical functionality, shared rules, accepted decisions,
and approval evidence through [consolidate](../consolidate/SKILL.md). Check the spec
against these contracts and approval evidence. Tickets/specs do not themselves
establish release or policy authority.

## 4. Resolve standards

Read applicable `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, scoped standards, and
[the smell baseline](references/standards-smells.md). Repository rules override smells;
omit findings for tooling-enforced rules.

## 5. Dispatch the reviewer

Read [review-triage](../review-triage/SKILL.md) for classification, follow-up tickets,
and approval. Dispatch one reviewer subagent with a fresh context for all applicable
axes. Split the axes across more reviewers only when the diff, its sources, and the
baselines do not fit one context, grouping axes that need the same sources. Use
[model-selection](../model-selection/SKILL.md) for each assignment; disclose each
concrete model, effort, and substitution before or alongside dispatch.

Give the reviewer the fixed point, exact diff/log commands, changed files,
repository instructions, authoritative sources, and the axis briefs below for each
applicable axis. Paste review-triage's classification and feature-isolation evidence
requirements in full. Require:

- classification, axis, location, evidence, impact, smallest credible correction;
- at most 400 words per axis, ordered by triage classification;
- only actionable findings introduced or materially exposed by the diff; no praise,
  pass lists, or speculative hardening;
- per axis: findings, `No findings`, or `N/A — <evidence-backed reason>`;
- with `No findings` for a path, the inputs and data shapes it was checked with,
  flagging a check that used only one id source or one shape.

For runner, gate, or diagnostic changes, give the Spec and Observability axes the
canonical repository command, its effective configuration, and observed output.
Verify required behavior through that command; probes with overridden configuration
qualify only the fixture. If canonical evidence is missing, report that gap rather
than infer compliance from passing probes.

### Standards

Provide all standards and paste the smell baseline in full. Cite file and controlling
rule for breaches. Smells are judgement calls: name the smell and cite the
changed hunk.

Paste in full every principle in the [beto-mode](../beto-mode/SKILL.md) Principles
index whose trigger the diff's work meets; a diff that adds tests meets Tests Earn
Their Runtime. Keep It Lean, Least Surprise, and Subtract Around What You Add always
apply. Report each hunk that breaks a pasted principle, citing the hunk, the
principle, and the rule it breaks. The paragraphs below set the minimum report for
the principles most diffs meet.

Follow failure paths. For each changed function, list every early return, `catch`,
`finally`, `await`, and `yield`
(`git diff -U0 <fixed-point>...HEAD | grep -nE 'return|catch|finally|await|yield'`),
and state what each leaves in the store, UI, logs, analytics, and server. Report a
side effect that still runs after a refusal, data a `catch` drops, and a stale value
an early return keeps.
When a failure falls between two steps that must both run (a lock and its release,
a load and its done mark, a transaction and its commit), state the finding as an
invariant over that window, such as "no call between the load and the done mark
throws unhandled", list every call in the window, and report each one that breaks it.

Compare siblings. For each new file, hook, helper, type, guard, or `catch`, find the
nearest sibling (`git ls-files '*<suffix>'`, `git grep -n '<same call>'`) and report
where the diff departs from it: a hand-written copy of an existing helper, a file
whose suffix the repository keeps for another kind of code, a guard a sibling path
doing the same job has and this one lacks (compare them line by line).

Check stale names. For every value, flag, or name the diff changes, grep the touched
files for comments that still name the old one. For every ordering or lifecycle
dependency found, require a one-line comment stating it alongside any reorder.

Also paste [Describe what exists now](../writing-for-humans/SKILL.md#describe-what-exists-now)
in full. Report as findings the commit messages in the reviewed range, and the PR
body when the target is a PR, that narrate the history of the work instead of the
change: earlier iterations, review rounds, who asked, failed attempts. Cite the
message and the sentence.

When the target is a PR whose diff changes what a user sees or does on screen,
report as a finding each changed screen or state that the PR body neither shows nor
links a before and after screenshot of.

For [Tests Earn Their Runtime](../beto-mode/principles/tests-earn-their-runtime.md),
require for each added test the failure only it catches; report as findings
tests with none, tests at a slower level than their failure needs, one case per value
where one per class suffices, real waits or network, and tests the diff made
redundant but kept. Cite the test and the rule it breaks.

Run the "Audit the diff before review" step of
[Subtract Around What You Add](../beto-mode/principles/subtract-around-what-you-add.md) on the
whole diff yourself, whatever the author reports. Report as findings every line it
marks and what else the diff could delete or flatten with the same behavior:
duplicates it created, leftover scaffolding, dead code, layers with one caller, copied
state, and hunks larger than the problem needs. Cite the hunk, the rule from
[Keep It Lean](../beto-mode/principles/keep-it-lean.md) or
[Least Surprise](../beto-mode/principles/least-surprise.md), and the simpler shape.
Before recommending a deletion, grep sibling files for the construct; one that two or
more siblings use, such as typed event names or an explicit interface, is the
convention, so keep it. A deletion that removes a guard, branch, or check changes
behavior unless a test fails without it: name that test, or report the deletion as a
behavior change with the input that now takes another path. Report hunks that only
reformat, reorder, or rename lines the change did not need to touch.

For [Comments Earn Their Place](../beto-mode/principles/comments-earn-their-place.md),
report as findings comments that restate the code, carry task history, hold a
`TODO` without a ticket link, keep commented-out code, or are false against the code,
and removed comments whose rationale has no new home. Cite the comment, the rule, and
the fact's destination.

### Spec

Provide spec path and contents. Find missing/partial requirements, unrequested scope,
and incorrect apparent compliance; quote or precisely cite the controlling passage.

Treat earlier human review asks on the same files as requirements. Find recent PRs
with `git log --oneline -n 40 <fixed-point> -- <changed files>`, read the human
review comments on the last three (`gh api repos/<owner>/<repo>/pulls/<n>/comments`),
and report each ask this diff repeats the cause of.

### Performance

Provide the spec, [universal baseline](references/performance-baseline.md) in full,
repository performance sources, and available author acknowledgements from chat,
PR, issue, or spec. Return `N/A` only if runtime, build, tests, distribution, and
feedback loops are all unaffected; `No findings` requires an applicable review.
Apply relevant rules, cite controlling rule and hunk, preserve baseline evidence and
acknowledgement labels, and explain the complete causal mechanism. Use
`Author acknowledgement: Not found` only after checking supplied and other accessible
acknowledgement sources.

### Observability

Provide the complete resolved baseline. Check applicability to runtime behavior,
failure modes, operational dependencies, or diagnostics. Examine lost failure
visibility, unusable context/correlation, unsafe data, unbounded cardinality/volume,
and unverifiable operation. For each new or changed log call, check that the message
is a constant string with variables only in the context, the context carries the
entity id and stack, a log that can repeat goes through the repository's existing
once-only guard, and the `try` block covers only the operation the message names.
Cite the baseline rule for every finding, or label it a judgement call when the
baseline is silent.

### Accessibility

Provide the complete resolved baseline. Check applicability to user-facing surfaces,
content, interaction, accessibility APIs, or assistive technology. Review the whole
journey, states, and errors against applicable rules; cite each controlling rule.
Automated checks do not prove requirements needing human or assistive verification.

### Edge Cases

Provide [Fail Loud, Handle on Evidence](../beto-mode/principles/fail-loud-handle-on-evidence.md)
in full and the edge-case policy when present. Return `N/A` only when the diff
changes no runtime behavior. Check:

- A new handler for a case with no evidence (spec, observed case, the system's scale,
  or an open question the author names per
  [Survive a Wrong Assumption](../beto-mode/principles/survive-a-wrong-assumption.md)):
  a non-blocking finding that asks the author for that evidence.
- A case whose harm is irreversible and that the diff does not refuse.
- A case that would produce a wrong result with no assertion on that result.
- The PR body's exposure estimate, as an order of magnitude of users who could reach
  the condition, for each case the diff handles or leaves unhandled.

With a policy, also check each new assertion: its case name is in the registry, its
level fits the policy's definition, the entry has a hypothesis and an owner, and the
event follows the policy's shape.

## 6. Triage findings and determine approval readiness

Apply review-triage to validate dispositions and verify resolutions/required tickets
within active authorization. Group by classification, retaining axes and distinct
aspects of shared issues. Preserve reviewer meaning; clean wording lightly.
Report counts, approval readiness, outstanding actions, and activation gates.
Explain consequential findings in conversation: affected behavior/responsibility,
causal mechanism, impact, and evidence limits, even when all review was delegated.
Separate observed implementation from documented intent or inferred rationale.
Bring resolutions requiring new consequential domain/product/design choices through
[recommend](../recommend/SKILL.md) before adoption; review readiness is not user approval
of those choices. Keep routine corrections within existing authorization.
