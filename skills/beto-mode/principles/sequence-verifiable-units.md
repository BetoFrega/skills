# Sequence Verifiable Units

Order work as small units that each end in a state you can check. Do not start the
next unit until the current one passes.

- **Execution.** In a sweep, migration, or run of similar edits, bracket each unit:
  known-good state, one change, run the check, then proceed. Start from a clean,
  current base so every check measures the real baseline. When a lever does the
  edits, run the per-unit check anyway.
- **Delivery.** Order commits and PRs so the sequence proves the work: the failing
  test, then the fix; the subtraction, then the reshape; the baseline, then the
  change; the scaffold, then the feature. Each commit stands on its own.
- **Progress.** When reporting on multi-unit work (status, delivery, next steps),
  open with progress toward the larger goal, counted in units whose check passed:
  "3 of 5 importer slices pass acceptance; export and permissions remain." A sense of
  speed is not progress: developers using AI have felt faster while measuring slower
  ([METR, 2025](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)).
- A break found at the unit that caused it is cheap to locate. A break found after a
  batch is buried under work built on it.

**Check:** a reviewer can replay the sequence and watch each step go from red to
green, or from baseline to result.
