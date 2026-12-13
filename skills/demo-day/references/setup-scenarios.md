# Setup scenarios

Seed the starting states a run needs, such as a demo day's features or a QA run's
journeys, so any run can start again from a clean state.

Target the local environment. Use staging or another shared environment only when
the user names it for this run; then isolate the seeded data under a per-run marker,
provide a cleanup command, and keep credentials out of tracked files and output
records ([Security by Design](../../beto-mode/principles/security-by-design.md)).

Give each starting state a reusable, idempotent scenario, versioned in the project
and built on its existing seed, factories, or fixtures. Extend that tooling before
adding a new mechanism; when the project has no seed entry point, add the smallest
one the scenarios need. Compose the run's setup from the scenarios: one command that
brings the environment to the starting state and prints what the operator needs:
URLs, test users and credentials, record identifiers, and the state each scenario
starts in.
