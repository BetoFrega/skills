# Standards smell baseline

Use these Fowler-inspired smells as heuristics. A documented repository rule overrides
them. Always label a smell as a judgement call and omit anything tooling already
enforces.

- **Mysterious Name**: a name does not reveal what a function, variable, or type does
  or holds. Rename it; if no honest name emerges, revisit the design.
- **Duplicated Code**: copies in multiple changed hunks or files would need the same
  edit for one change. Extract the shared knowledge and call it from both places.
  Identical code that changes for different reasons is not this smell.
- **Feature Envy**: a method reaches into another object's data more than its own. Move
  the behavior toward the data it uses.
- **Data Clumps**: the same fields or parameters repeatedly travel together. Give the
  group a type.
- **Primitive Obsession**: a primitive stands in for a domain concept. Introduce a
  small domain type when it clarifies invariants.
- **Repeated Switches**: equivalent branching on the same type recurs. Centralize the
  mapping or use polymorphism.
- **Shotgun Surgery**: one logical change requires scattered edits. Gather the changing
  behavior behind one module boundary.
- **Divergent Change**: one module changes for several unrelated reasons. Split the
  responsibilities.
- **Speculative Generality**: an abstraction, option, or hook serves no current
  requirement. Remove it until a concrete need exists.
- **Message Chains**: a caller navigates a long object chain. Hide the navigation
  behind an operation on the owning abstraction.
- **Middle Man**: a type or function mostly delegates without adding a useful boundary.
  Call the underlying behavior directly.
- **Refused Bequest**: an implementation ignores or replaces most inherited behavior.
  Prefer composition over the unsuitable inheritance relationship.
- **Re-declared Type**: a new union of literals, `string` status, `any`, or
  `ReturnType<>` restates a type the repository already exports. Derive it with
  `Pick`, `Exclude`, or the exported enum.
- **Lossy Default**: a default value turns "unknown" into "none", or a sentinel
  reaches a renderer. Keep the unknown state distinct.
- **Absence as Signal**: callers can tell an error apart only by a missing field.
  Give the error an explicit kind.
- **Long Parameter List**: a positional list over three parameters. Pass a named
  object or an existing type.
