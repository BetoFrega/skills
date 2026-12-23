---
name: tdd
description: Test-first features, bug fixes, integration tests, or red-green-refactor requests at agreed seams.
---

# Test-Driven Development

Apply every section before and during each red-green cycle. Read `CONTEXT.md` when
present and relevant ADRs; use domain vocabulary in tests and interfaces.

## What a good test is

Test behavior through public interfaces. Tests read as specifications and survive
internal rewrites. Apply
[Test Behavior, Not Implementation](../beto-mode/principles/test-behavior-not-implementation.md)
and [Tests Earn Their Runtime](../beto-mode/principles/tests-earn-their-runtime.md).
Consult [tests.md](tests.md) for examples and [mocking.md](mocking.md) for dependency
strategy.

## Seams: where tests go

Test only at public seams. Before writing any test, record seams and
confirm them with the user; reuse prior agreement. In unattended work, choose them,
report the choice at delivery, and continue. Prioritize critical paths and
complex logic instead of exhaustive edge coverage.

When interface shape, module depth, or seam placement is unresolved, consult
[codebase-design](../codebase-design/SKILL.md) as vocabulary reference.

## Anti-patterns

- **Implementation-coupled:** internal mocks, private methods, internal call counts or
  order, or side-channel verification such as querying storage past the interface;
  refactors break tests without changed behavior.
- **Horizontal slicing:** all tests before all code locks in imagined behavior.
  Use vertical tracer bullets informed by the previous cycle.

## Rules of the loop

- **Red before green:** fail first; implement only enough to pass, without anticipated
  tests or speculative features.
- **One slice:** one seam, one test, one minimal implementation per cycle.
- **Refactoring:** stays outside the red-green cycle. Once the slices pass, make a
  simplification pass per
  [Subtract Around What You Add](../beto-mode/principles/subtract-around-what-you-add.md)
  with the tests green; [code-review](../code-review/SKILL.md) checks what it missed.
