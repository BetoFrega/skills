---
name: implement
description: Implement selected work from a spec, tickets, or a request in chat, then simplify, review, and commit it. Use when starting to code any of them.
---

Read [beto-mode](../beto-mode/SKILL.md) first and apply the principles it routes to
throughout the work.

For product work, read affected canonical contracts through
[consolidate](../consolidate/SKILL.md), including external configuration. Preserve
functionality, shared-rule, decision, and scenario links; surface conflicts or
unresolved policy. A ready ticket still needs product approval. Carry the
configuration entry and affected record references into delegated work.

Before coding a ticket, read its related tickets: parent, siblings, dependencies, and
the tickets it blocks. Keep the code within the contracts they fix, such as
interfaces, data formats, and accepted decisions, and bring a needed change through
recommend before making it. Open the original drawings, screenshots, and sketches the
ticket links, and report where its sources disagree.

When a requirement changes midway, everything the change does not mention stays as it
was, and the earlier acceptance criteria still hold. Recheck the ones the rework touches.

Explain the intended behavior and responsibility changes in conversation without
assuming the user read the spec. Bring unresolved consequential domain, product, or
code-design choices and discovered deviations through [recommend](../recommend/SKILL.md)
before implementing them; reuse approvals and continue routine work within them.
At delivery, explain resulting behavior, actual rationale, consequences, and what
verification establishes or leaves uncertain. Keep detail proportional to significance.

Use [tdd](../tdd/SKILL.md) where possible, at pre-agreed seams. Run typechecking and
single test files regularly, then the full suite once at the end. Once the work
passes and the change is one a user touches, run its
[QA journeys](references/qa-journeys.md) and fix the defects they find. When the
change alters what a user sees on screen, run the
[visual critique](references/visual-critique.md) on the changed screens, reusing the
journeys' screenshots; when the change gives a screen a new look the user has not
accepted, [roast](../roast/SKILL.md) it instead. Fix the flaws this change
introduced or was asked to improve, and report the others. When a flaw is in what the
user accepted, leave it and tell the user. Then make a simplification pass per
[Subtract Around What You Add](../beto-mode/principles/subtract-around-what-you-add.md)'s
"Simplify again in the same change", check the comments you wrote against
[Comments Earn Their Place](../beto-mode/principles/comments-earn-their-place.md),
then finish with [code-review](../code-review/SKILL.md).

After relevant implementation, deployment, or release actions, reconcile affected
product records through consolidate: supported observations and verification gaps
for each dimension, preserving release/operational flag authority. Commit the work to the current branch.
Report remaining delivery work or the next ticket through
[next steps](../next-steps/SKILL.md).
