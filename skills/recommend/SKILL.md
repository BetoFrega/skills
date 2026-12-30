---
name: recommend
description: Compare viable alternatives and recommend a choice, resolving missing information that could change it; or present the next pending decision for the user to make.
---

# Recommend

Compare alternatives against the user's goal, constraints, and priorities. This
invocation produces advice; execution uses its own authorization.

Within this recommendation only, the user is open to revisiting earlier decisions and
rejected options. Treat them as context that can change when they shape the comparison:
if an earlier choice blocks a better option or a rejected option now fits, include that
option, name the decision it would reopen, and state the cost of reversing it. Leave
decisions that do not affect this comparison alone.

A previous recommendation on the same question, including your own, is one more
candidate, not the default. Evaluate it against the same criteria as the others
and look for what it got wrong: new facts, weak assumptions, or options it never
considered. Keep it only when it still wins on the merits, and say what you
checked to reach that.

This openness ends with the recommendation; elsewhere, settled decisions stay
settled until the user explicitly reopens them.

## One pending decision

When the user asks what they need to decide, or to be shown the next pending decision,
use this short form instead of the comparison below. The openness above does not apply
here: earlier decisions stay settled. Identify the next unresolved decision that
materially affects the current goal, and present only that decision, with the context
and evidence needed to choose, the viable options, their consequences, and your
recommendation. Distinguish verified facts from assumptions.

When the options change how something behaves, give each option these three lines, each
marked verified (with its source) or assumed. Write `none` when a line is empty:

- **Touches:** the records, components, or people it affects, by name.
- **Failure:** what it prevents or still allows to go wrong, and the sequence that causes it.
- **Newly visible:** what people using it will see or do differently.

Ask one clear question and end the turn awaiting the user's choice. If no decision
remains, say so; if the task is unclear, ask which task the user means.

## Establish the comparison

Use supplied alternatives, then widen the field before narrowing it. Look for
options that differ in approach, not only in detail: doing nothing or deferring,
changing or dropping the requirement, solving it at another layer or by another
owner, adopting an existing tool or service instead of building, a partial or
manual solution, and combinations. Treat the first obvious answer as one candidate
among these. Screen the field to the distinct viable options, usually three or
more; explain when scope leaves fewer, and name in one line each the options you
discarded and why.
Retrieve project/tool/source facts before questioning the user. Verify feasibility
and changing capabilities against current evidence; distinguish facts, assumptions,
and unknowns and cite evidence that affects the comparison.

## Challenge the obvious answer

Run this when either test holds, however clear the answer looks. A model's first answer
is its most probable one and reads as the right one, so its own sense that a problem is
obvious cannot decide whether to look further.

- The choice is costly to reverse: architecture, data model or stored format, public
  interface, or lasting dependency.
- The history of the code being changed shows two or more fixes or reverts of the same
  behavior. Confirm the cause first, per
  [Attack the Premise](../beto-mode/principles/attack-the-premise.md), so the options
  compared address it.

[One pending decision](#one-pending-decision) reuses a challenge already run on that
decision, or runs it first. Related decisions share one challenge.

1. Write down the obvious answer. It is the baseline, and often the right one.
2. Give a fresh subagent the problem, constraints, evidence, and criteria, and leave
   your answer out, following [delegation](../model-selection/references/delegation.md).
   Ask for every structurally different approach it can find, pushing past the first
   ones with each of these: invert an assumption the problem takes for granted, borrow
   how another field solves it, remove the part that creates the problem. Without a
   subagent, generate them yourself and say they were not independent.
3. Keep a challenger only when it beats the baseline on a criterion that matters here,
   such as cost, risk, or fit to a constraint, with the evidence required under
   [Compare and recommend](#compare-and-recommend). Being new is not a criterion.
4. Compare the baseline, any alternatives the user supplied, and the challengers you
   kept, saying what each one gains and costs. Then name each discarded challenger in
   one line, with the reason it lost.

When no challenger is kept, the baseline stands and the discarded ones are still
listed. The result changes no approval rule: a choice the user had to approve still
goes to them.

## Resolve decisive gaps

A gap is decisive if its answer could change the preferred option under the user's
priorities. Ask one question at a time, starting with the most influential gap;
explain why it matters and offer three meaningful answers when viable, allowing
another answer. Wait, update the comparison, and repeat only for decisive gaps.

Use conditional scenarios while the recommendation remains pending. For an
unavailable decisive fact, state the limitation and smallest resolution. Keep
minor unknowns as explicit assumptions only when they would not change the choice.

## Compare and recommend

Scale depth to impact, uncertainty, and cost; start compact.

Weigh the options before you choose. List the pros and cons of every viable
option, the recommended one included, judged on the same criteria. For each pro and
each con, name its concrete consequence for this user (what gets easier, harder,
faster, riskier, or more expensive, and for whom; which failure it prevents or still
allows, and in which records or components) and assess its impact as high,
medium, or low, with the reason: how much it matters under the user's priorities and
how likely it is to happen. Rate a con that leaves a permanent loss by the size of
that loss, not its likelihood, per [Bound the Downside](../beto-mode/principles/bound-the-downside.md).
Look for at least one pro and one con per option; when an option has no real con,
say so and what you checked. Name each option's worst case.

Before recommending, check every pro and con that rests on a checkable claim (speed,
cost, size, support, compatibility, maturity, adoption):

1. Find evidence in this session and cite it inline. Memory is not evidence. When
   official docs are silent, search where the claim gets measured: issue trackers,
   benchmarks, user reports; run a quick check; or build an experiment that
   [Price the Experiment](../beto-mode/principles/price-the-experiment.md) justifies.
2. Mark an item you still cannot check `(unverified: <check that would settle it>)`.
3. For each unverified item, ask whether the preferred option would change if the
   claim were false. If it would, the item is a decisive gap: do not weigh it.
   Resolve it under Resolve decisive gaps, or give a conditional recommendation
   ("if <claim>, choose A; otherwise B") with the check that picks the branch.

The check is done when every item that decides the recommendation cites evidence.
Then recommend the option whose weighed pros outweigh its weighed cons, and name the
high-impact items that decided it.

Present it in that order: the options with their assessed pros and cons, then the
recommendation. A criteria table supports this list and does not replace it.
Write the options as a Markdown list, one item per option, with its pros and cons
nested two spaces under it:

```
- **A.** <option>: <what happens if chosen; for a behavior change, what it touches, the failure it prevents or allows, and what users newly see>
  - Pro: <consequence> (<evidence | unverified: check>). Impact: <high|medium|low>, because <reason>.
  - Con: <consequence> (<evidence | unverified: check>). Impact: <high|medium|low>, because <reason>.
  - Worst case: <outcome>; <undone by revert | flag | restore, or lost for good: what>.
- **B.** <option>: <what happens if chosen>
  - Pro: ...
  - Con: ...
```

A bare `B.` line is not a list marker: written right after a bullet, it renders as
part of that bullet.

Explain why the recommendation beats the strongest alternative and which changed assumptions or
conditions would reverse it. Use qualitative judgment unless evidence supports
quantification. Make consequential domain, product, architecture, and code-design
choices assessable in conversation: explain affected behavior/responsibilities and
implications without assuming the user read linked artifacts. Describe only the options
and rationale that actually exist; do not invent alternatives after the fact. Finish when no decisive gap
remains; adoption awaits the user's decision unless already explicitly approved.
