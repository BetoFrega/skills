# Bound the Downside

Choose so that a bad outcome costs little and a good one can pay a lot: Taleb's
antifragility, applied through ruin avoidance, the barbell, and optionality. An
expected-value comparison hides the outcome that matters most, the one you cannot
undo; a low probability does not make it cheap.

Apply it when comparing options, or before a step that neither a revert nor a flag
flip would undo.

- **Name each option's worst case and its undo.** Take the worst case that follows
  directly from what the option does, not a hypothetical chain (Fail Loud, Handle on
  Evidence). Say how it is undone: revert, flag, restore, or "irreversible".
- **Judge an irreversible worst case by severity alone.** Its likelihood does not
  discount it. Cap it before choosing the option (backup, flag, small exposure, a
  refusal), or drop the option.
- **Be bold where the downside is capped.** When every worst case is cheap to undo,
  take the option with more upside or learning and stop analysing.
- **Keep exits open.** Between otherwise close options, prefer the one that leaves
  more later choices, per `last-responsible-moment`.
- **Proven core, novelty at the edges.** Put what has survived long use where a
  failure spreads, and try the new where its failure stays local.

**Check:** the comparison or plan names each option's worst case with its undo, and
the chosen option's irreversible worst case is capped or accepted by the user.
