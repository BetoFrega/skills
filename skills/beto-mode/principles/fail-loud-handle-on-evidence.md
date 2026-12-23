# Fail Loud, Handle on Evidence

Handle what normal operation will hit. Make everything else fail loudly.

Handling a case nobody has seen is a guess about the right behavior. A wrong guess
hides the signal: a loud failure becomes a silent wrong behavior, so nobody can test
the guess. Rare paths rarely run, so their bugs stay hidden. Leaving a case
unhandled is a hypothesis, "this case is rare enough not to need code"; the
assertion tests it and the signal's count holds the result.

- A case is expected when the spec requires it, it has been observed, or it follows
  directly from the system's known scale and frequency (a multi-million-row backfill
  will be interrupted; a production network call will time out). Handle expected
  cases as ordinary behavior.
- When the code depends on a specific question you could not settle, weigh its possible
  answers per [Survive a Wrong Assumption](survive-a-wrong-assumption.md).
- Everything else is an edge case. Do not search for edge cases or reason through
  hypothetical chains to justify handling one.
- Fix an edge case now only when the fix is small and the spec, a type, or a business
  rule says what the correct behavior is. Otherwise add an assertion that emits a
  signal under the project's observability baseline, and let the operation fail or
  continue.
- Refuse the operation only where the edge case would cause irreversible harm (data
  loss or corruption, security, money, privacy). A refusal blocks the user on purpose,
  so use the cheapest mechanism that refuses: a constraint, a version check, an
  assertion, a rejected write. Do not add retries, locks, queues, or reconciliation.
- When an edge case would produce a wrong result instead of an error, assert on the
  result: check the output's invariants and fail when they do not hold. Otherwise
  "let it fail" becomes "never find out."
- Every refusal, assertion, or unexpected failure emits a signal, so someone learns
  it happened. When the project has an edge-case policy (default `EDGE-CASES.md`,
  resolved through
  [project configuration](../../setup-beto-frega-skills/references/project-configuration.md)),
  register the case and emit the policy's event.
- When a signal shows an edge case recurring, it has become expected; handle it then.
- In plans and reviews, ask for the assertion and its signal instead of handling for
  a hypothetical case. When a change handles a case or leaves one unhandled, state the
  evidence and the exposure: the order of magnitude of users who could reach the
  condition.
