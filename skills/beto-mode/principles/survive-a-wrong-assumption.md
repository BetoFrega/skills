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
- **Prefer a design where the answer does not matter.** Recording each processed event
  ID makes a resend harmless whether or not the provider resends. When that costs about
  as much as betting on one answer, take it and skip the weighing below.
- **Otherwise weigh each outcome:** its likelihood and damage against the cost to build,
  test, and maintain its handling.
  - Likely, or handled at trivial cost: handle it as ordinary behavior.
  - Unlikely and costly to handle: leave it out, and assert the assumption so that a
    wrong one fails with a signal.
  - Unlikely but a permanent loss: likelihood does not discount it
    ([Bound the Downside](bound-the-downside.md)). Refuse the operation with the
    cheapest mechanism that prevents the loss; full handling still has to earn its cost.
- **Keep the assumption in one place,** so that a wrong one costs one edit.

**Check:** the plan or delivery report lists each open question with the outcome
assumed, what happens under the others (works, fails with a signal, or refuses), and
the handling left out because of its cost.
