# Subtract Before You Add

When evolving a system, remove complexity first, then build on the simpler base.

Make simplification a continual investment. Leave the design slightly simpler and more
capable, behind the same or a smaller surface than you found.

- Sequence removal before construction: delete dead code, obsolete adapters, redundant
  validators, and stale references before adding the new part.
- **Simplify again in the same change.** A new part may grow while you find its
  shape. Once it works and before delivery, merge the duplicates it created, remove
  its scaffolding, and delete the code it made redundant.
- **Audit the diff before review.** Once the change works, read the whole diff
  against its base, hunk by hunk, and mark every added line the same behavior could
  do without. Apply the refactoring that fits each kind:
  - helper with one caller: inline it into the caller;
  - option or guard no current path uses: remove it;
  - test whose failure another test already catches: merge it into that test or
    remove it;
  - comment that restates the code or tells the history of the work: remove it, or
    move its rationale where Comments Earn Their Place says;
  - line a formatter changed outside the edit: restore it from the base.

  The diff is ready for review when no marked line is left. Removing a guard,
  branch, or check changes behavior unless a test fails without it: apply Pin
  Behavior Before Changing first, and keep the guard when its reason still holds.
- Cut before you polish. Reach the minimum before investing in quality.
- Design for observed usage.
- Simplify instructions as well as code: remove redundant rules, excessive templates,
  and stub references with no novel content.

**Check:** before review, the report states that the audit left no marked line and
names the test that fails without each removed guard, branch, or check.
