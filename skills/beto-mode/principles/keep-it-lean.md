# Keep It Lean

Build only what the current increment needs, and leave the design easy to change
when the next need arrives.

- **YAGNI.** Add no abstraction, pattern, framework, configuration, option, or
  dependency that no current requirement or evidenced risk uses. In a plan, the same
  goes for each phase. Avoid moving the complexity into callers or operations, and
  keep correctness, permissions, data integrity, contracts, recovery, and required
  checks.
- **Proportional SOLID.** Keep a separation that stops dependency details from
  scattering, or policies that change independently from mixing. A narrow seam may
  serve testing, an external dependency, or required variation with a single
  implementation. SOLID does not require interface types, inheritance, containers,
  generic repositories, or pass-through layers.
- **Evolutionary Architecture.** Keep seams where change is already evident, so the next
  requirement extends the design instead of rewriting it.
- **Minimize the diff.** Make the smallest change that solves the problem, even
  when more boilerplate would look more elegant. Every hunk belongs to the change:
  leave untouched lines as they are, with no reformatting, reordering, or renaming
  around the edit. When a formatter rewrites lines outside the change, restore them.
  A one-key edit that reformats the whole file buries the change and conflicts with
  every other branch that touches the file.
- **Consolidate decisions.** Make each choice in one place and pass its result along,
  rather than repeating the choice where it is used.
- **DRY by shared change, not by shared text.** Merge two copies only when a change
  to one would need the same change in the other. Identical chunks that change for
  different reasons stay apart: merging them couples changes that should be
  independent, for agents as for humans. Apply the same test to code, tests, and
  instructions.
- **No premature optimization.** Optimize after a measurement shows the need.
