# Edge-case policy defaults

Use this only to recommend answers while creating the project-scoped edge-case policy
at its resolved location. Consult that document once it exists. The policy gives
[Fail Loud, Handle on Evidence](../../beto-mode/principles/fail-loud-handle-on-evidence.md)
its structure: it records which cases are unhandled, counts them, and tells the team
when a case stops being rare. It is optional; create it only when the user opts in.

## Recommended decisions

- **Impact levels**:
  - `harmful`: blocks the user or causes irreversible harm. One occurrence asks for
    review.
  - `degraded`: the user continues with a worse experience. Low limit.
  - `internal`: the user does not notice. High limit.
- **Criterion form**, one per project; recommend the simplest the evidence source can
  answer:
  - an absolute count per time window;
  - a rate;
  - a score: the app computes points from the level and the user segment before it
    sends the event, and a case above a point limit must be addressed.
- **Evidence source**: a command, an MCP tool, or an API that returns, per case name
  and level attribute for a time window, the quantity the criterion compares: the
  count, the count with its denominator and the denominator's source for a rate, or
  the summed points for a score. A user export is the fallback.
- **Registry**: one YAML file. Each entry holds the case name, level, hypothesis
  ("this case is rare enough not to need code"), owner, and score weights when the
  project uses scores. The registry stays under version control, so its history
  shows the weights in force in each window.
- **Generated types**: a project generator makes types from the registry, so an
  unknown case name does not compile. Record its command.
- **CI check**, in both directions: every case name in the code is in the registry,
  every registry entry is used in the code, and the generated file is current.
- **Event**: one event, `edge_case`. The case name is an attribute, with a key that
  follows the observability tool's conventions. Other attributes: level, points (score
  form only), the broken assumption (expected and observed), and the action the system
  took. Context follows the observability baseline. The event never carries the user
  segment, personal data, or the full payload.
- **Dashboard**, built in the project's own tool; offer to build it when setup has
  access: count or points per case over time, a split by level, new cases in the
  window, and registry cases with no events.
- **Review**: suggest a recurring slot for
  [review-edge-cases](../../review-edge-cases/SKILL.md) and offer to create it. Do not
  set a cadence or an owner for the team.
- **Adoption**: start in pilot mode, where the CI check only warns. When the team
  chooses, the registry, the CI check, and current generated types become mandatory;
  everything else stays a recommendation.

## Questions the grilling must settle

1. Do the default levels and their limits fit this project?
2. Which criterion form, and which limits per level?
3. When scores are used, which user segments and weights?
4. Which evidence source returns counts per case, and how does an agent call it?
5. Where does the registry live, and which command generates the types?
6. Which attribute key carries the case name in the observability tool?
7. Is the CI check in pilot mode or mandatory?
8. Will setup build the dashboard, and in which tool?

## Suggested document shape

1. Levels and limits
2. Criterion form and score weights
3. Evidence source
4. Registry path, generator command, and CI check
5. Event shape
6. Dashboard
7. Adoption mode
