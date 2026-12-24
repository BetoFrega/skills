# Subtract Around What You Add

When evolving a system, remove complexity first, build on the simpler base, then
simplify again what the addition left behind before delivery.

Make simplification a continual investment. Leave the design slightly simpler and more
capable, behind the same or a smaller surface than you found.

- Sequence removal before construction: delete dead code, obsolete adapters, redundant
  validators, and stale references before adding the new part.
- **Simplify again in the same change.** A new part may grow while you find its
  shape. Once it works and before delivery, merge the copies it created that would
  change together, remove its scaffolding, and delete the code it made redundant.
- **Audit the diff before review.** Once the change works, read the whole diff
  against its base, hunk by hunk, and mark every added line the same behavior could
  do without: helpers with one caller, options and guards no current path uses,
  tests whose failure another test already catches, comments that restate the code
  or tell the history of the work, and lines a formatter changed outside the edit.
  Simplify them away with Fowler's refactorings. The diff is ready for review when
  no marked line is left. Removing a guard, branch, or check changes behavior unless
  a test fails without it: apply Pin Behavior Before Changing first, and keep the
  guard when its reason still holds.
- **Simplify a plan into a usable replacement.** First read its contracts, acceptance
  criteria, constraints, and failure paths. Cut its speculative parts per Keep It
  Lean, Last Responsible Moment, and Fail Loud, Handle on Evidence. Preserve
  requirements, accepted decisions, acceptance, and vertical slices, and flag
  separately any of them the evidence challenges. Lead with the resulting plan, its
  dependency order, and its verification, then explain the cuts, the complexity kept,
  and each deferral's trigger and why waiting is safe. Return it in conversation; edit
  the plan file only when asked.
- Cut before you polish. Reach the minimum before investing in quality.
- Design for observed usage.
- Simplify instructions as well as code: remove redundant rules, excessive templates,
  and stub references with no novel content.

**Check:** before review, the report states that the audit left no marked line and
names the test that fails without each removed guard, branch, or check.
