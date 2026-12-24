# One Canonical Record

Each fact, rule, decision, and term lives authoritatively in one place.

- Find the canonical record before writing; update it instead of creating a parallel
  copy.
- When you record a decision, take the user's latest explicit approval with its scope,
  rationale, and caveats, and keep the history of what it replaces. A product or
  business choice goes through `consolidate`, an architectural one through `write-adr`,
  and a routine task choice into the task's own document, or a short note in the task
  workspace when there is none. Read back what you saved and report its path. A ticket
  or spec links to the record. Ask when the decision or its destination is ambiguous.
  Recording a decision does not authorize executing it, committing, or posting it
  elsewhere.
- Link to the record instead of restating it. A summary may add context but does
  not become a second authority.
- When copies already disagree, resolve which one governs and reconcile the others
  to it; bring the conflict to the user when authority is unclear.
- Configuration, scripts, schemas, and help output own their facts; do not cache them
  in prose unless the lookup is expensive.
