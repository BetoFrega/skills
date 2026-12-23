# Survive a Wrong Assumption

When an implementation depends on something you could not confirm, make it hold up if
your assumption is wrong, and spend on each outcome only what that outcome is worth.

An uncertainty here is a specific open question the code depends on: whether a provider
resends a webhook, whether a field can be missing, which of two rules the business will
pick. An edge case that no open question points to belongs to
[Fail Loud, Handle on Evidence](fail-loud-handle-on-evidence.md).

- **Settle what is cheap to settle.** Read the documentation, inspect real data, or make
  the call. Design only for what stays open, and ask the user when the open question is
  a business rule or product choice.
- **Name the outcomes.** For each question left, write the answers it could have, how
  likely each is and on what evidence, and what breaks if the code assumes another.
- **Prefer a design where the answer does not matter.** Recording each event ID in
  the same transaction as the event's effect makes a resend harmless whether or not the
  provider resends. When that costs about as much as betting on one answer, take it and
  skip the weighing below.
- **Otherwise weigh each outcome:** its likelihood and damage against the cost to build,
  test, and maintain its handling. Handle the outcomes worth that cost. Treat the rest
  as edge cases under Fail Loud, Handle on Evidence: an assertion that signals the wrong
  assumption, or a refusal when the harm would be irreversible.
- **Keep the assumption in one place,** so that a wrong one costs one edit.

**Check:** the plan or delivery report lists each open question with the outcome
assumed, how likely the others are and on what evidence, what happens under them (works,
fails with a signal, or refuses), and the handling left out because of its cost.
