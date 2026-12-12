# QA journeys

Read this once the work passes its tests, when the change is one a user touches (UI,
CLI, API, or workflow). Find what breaks the change for its users before they do, by
running their journeys through the interface they touch. Passing tests, the
project's end-to-end suite included, do not show this: they check what their authors
thought of.

This is exploratory testing, not test writing. Keep journey scripts outside the
project's test suites and leave them uncommitted; reuse the suite's helpers and
fixtures when they fit. A journey becomes a committed test only as the regression
test for a defect it found.

## 1. Draft the journey matrix

Start from the happy path of each acceptance criterion; this journey is also the
rehearsal of the demo script that
[Evidence Before Claims](../../beto-mode/principles/evidence-before-claims.md) asks
for. Vary it with exploratory testing heuristics such as Hendrickson's Test
Heuristics Cheat Sheet and Bach's SFDIPOT. Favor journeys that cross the change's
boundaries: other features, roles, a user abandoning the flow or going back,
background work and expiry, a second user seeing the result, a permission changing
mid-session. Rank journeys by risk, how likely each is to fail and how much the
failure would hurt its user, and size the matrix to the change's risk.

Give each journey a persona and role, starting state, steps, and expected result.

## 2. Build setup scenarios

Build a scenario for each starting state and one setup command following
[setup scenarios](../../demo-day/references/setup-scenarios.md).

## 3. Run the journeys

Run each journey from a clean setup through its user's interface: drive UI with
Playwright and capture a screenshot per step; use a CLI or API only when that is the
change's own interface. Watch beyond the expected result: console errors, failed
requests, server logs, data left behind, and what another user sees afterwards.

When a step deviates from the expected result, reproduce it from a clean setup and
narrow it to the fewest steps that still show it. Classify the cause per
[Fix Root Causes](../../beto-mode/principles/fix-root-causes.md):

- **Test artifact** (scenario, selector, a misread expectation): fix it and run the
  journey again.
- **Product defect in this change**: fix it test-first, then run every journey again
  from a clean setup.
- **Defect outside this change, or a spec gap** (the expected result is undefined or
  contradicts another source): leave it, and bring it to the user with its
  reproduction.

Done when every journey has a verdict from a run on a clean setup, after the last
fix. Report the journeys and their verdicts with the delivery, showing the evidence,
and keep the setup command with the change.
