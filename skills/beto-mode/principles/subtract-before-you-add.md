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
  against its base, hunk by hunk, and mark every added line that the change could
  drop with the same behavior: helpers with one caller, options and guards no
  current path uses, tests whose failure another test already catches, comments
  that restate the code or tell the history of the work, and lines a formatter
  changed outside the edit. Delete the marked lines. The diff is ready for review
  when the marked lines left are fewer than 10% of its added lines: a diff that
  adds 200 lines keeps at most 19. Deleting a guard, branch, or check changes
  behavior unless a test fails without it: apply Pin Behavior Before Changing first,
  and keep the guard when its reason still holds.
- Cut before you polish. Reach the minimum before investing in quality.
- Design for observed usage.
- Simplify instructions as well as code: remove redundant rules, excessive templates,
  and stub references with no novel content.

**Check:** before review, the report gives the diff's added lines, the marked lines
left (fewer than 10% of the added lines), and the test that fails without each
deleted guard, branch, or check.
