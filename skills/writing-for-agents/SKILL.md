---
name: writing-for-agents
description: Write agent-facing documents. Use when creating or editing skills, AGENTS.md, or CLAUDE.md.
---

Write for a competent model; keep guidance that changes behavior.
For skills, read [skill mechanics](SKILL-MECHANICS.md) for invocation, frontmatter,
and routers. Report local edits through
[document delivery](../consolidate/references/local-document-delivery.md).

## Context pointers

A pointer names out-of-context material and says when to read it. Front-load its
leading word; give one trigger per distinct branch, collapsing synonyms and repeated
identity. Sharpen weak triggers before inlining required material. Missing triggers
make retrieval unreliable.

Always-loaded pointers cost context and attention every turn: prune them harder
than their targets. User-invoked documents cost memory; reserve that burden for
human judgment.

## Information hierarchy

Separate ordered actions from reference. Inline what every branch needs; disclose
branch-specific material through conditional pointers. Keep steps visible and each
concept's definition, rules, and caveats together; a flat reference peer-set is valid.
Even unique relevant content can dilute attention. Split by branch or sequence only
when the attention benefit justifies added context or cognitive cost.

## Completion and splitting

Make completion checkable and exhaustive: “every modified model accounted for” drives
coverage even in flat reference. When later steps invite premature completion,
sharpen the current criterion first. If it stays irreducibly fuzzy and rushing is
observed, hide later steps behind a real context boundary: handoff or subagent
dispatch. Inline calls create no boundary; merging sequences exposes later steps.
For independent invocation, consult [skill mechanics](SKILL-MECHANICS.md).

## Leading words

Use compact pretrained concepts and shared vocabulary across prompts, pointers,
docs, and code. Repeat the token, not its definition; prefer familiar terms over
coined ones. Name a known catalog instead of listing its entries: "simplify with
Fowler's refactorings", not "inline this, remove that, merge those". Replace
explanations only when the leading word sharpens behavior.
Prefer observable bounds, such as “red on the bug,” to subjective reassurance.
State positive targets; retain hard prohibitions that resist positive phrasing,
paired with the desired behavior.

## Fit structure to the model

Structure written to patch an older model's gap costs a current model turns and
tokens and can anchor a worse plan. When adding or editing a rule:

- Give the goal, why it matters, and the completion criteria, with a check the agent
  can run itself. Prescribe steps only where their order or completeness matters.
- Say when each rule applies and why; drop a rule whose reason no longer holds.
- Check finished work against its completion criteria. Leave out generic "double-check
  your work" lines and review gates between stages. Current models already check a
  lot: say when checking should stop, and which risks deserve more.
- Write at normal volume, without IMPORTANT, MUST, or CRITICAL as effort signals or
  scripted reasoning. When work looks shallow, raise effort before adding text.
  Descriptions and routing triggers may keep calibrated emphasis, since skills
  under-trigger.
- Say when delegation pays, and let the agent divide work by the context each part
  needs. Avoid mandatory delegation and fixed specialist or reviewer roles.
- State the real time, token, or cost limits the agent should plan around, and
  whether to finish fast or use what is available.
- In unattended work, ask the agent to report problems with its task or environment:
  a missing file, a failing credential, a tool that fails silently.

## Pruning

Keep each meaning authoritative in one place; intentional token repetition differs
from duplicated guidance. Configuration, scripts, layout, and help output own their
facts. Cache only expensive lookups; preserve conventions, rationale, and gotchas
absent from those sources.

Delete stale, irrelevant, and sentence-level no-op content. Judge no-ops against
model defaults and settle disagreement through observed runs. Strengthen failed
cues; prefer deleting an ineffective sentence to merely trimming it.
