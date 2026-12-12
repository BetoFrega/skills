---
name: qa-journeys
description: Test a built feature end to end as a QA analyst would - derive user journeys across happy, error, boundary, and permission paths, run each in the real app, and report defects with reproduction steps. Use for "QA this", "test it end to end", or exploratory testing before delivery.
---

# QA journeys

Read [beto-mode](../beto-mode/SKILL.md) first and apply the principles it routes to.

Find what breaks a built feature for its users before they do. Run each journey
through the interface its user touches and report what fails. Leave product code as
it is: a product fix waits for the user's decision, because the run exists to show
the feature's real state.

The invocation authorizes the QA artifacts: setup scenarios, journey scripts,
evidence, and the report. Product code, shared environments, and tracker writes need
their own authority.

## 1. Map the feature

Read the work item or spec, its acceptance criteria and draft demo script, related
tickets, the diff, and the code paths the feature touches. Name its users and roles,
entry points, the data it reads and writes, and the external systems and background
jobs it depends on. Mark what you reconstructed from code as inferred per
[Separate Documented From Inferred](../beto-mode/principles/separate-documented-from-inferred.md).

## 2. Draft the journey matrix

Start from the happy path of each acceptance criterion, then vary it with exploratory
testing heuristics such as Hendrickson's Test Heuristics Cheat Sheet and Bach's
SFDIPOT. Favor journeys that cross the feature's boundaries (other features, roles,
asynchronous work, external calls, a second user seeing the result) over variations
of one field. Rank journeys by risk: how likely each is to fail and how much the
failure would hurt its user.

Give each journey an id, persona and role, starting state, steps, expected result,
and the risk it covers. Present the matrix to the user, one line per journey with the
run's estimated cost, and let them cut or add journeys before running. Skip the
proposal when the user supplied the journeys.

## 3. Build setup scenarios

Build a scenario for each starting state in the matrix and one setup command
following [setup scenarios](../demo-day/references/setup-scenarios.md).

## 4. Run the journeys

Run each journey from a clean setup through its user's interface: drive UI with
Playwright and capture a screenshot per step; use a CLI or API only when that is the
feature's own interface. Watch beyond the expected result: console errors, failed
requests, server logs, data left behind, and what another user sees afterwards.

Journeys are independent once the setup exists. When the matrix is large, dispatch
batches to subagents with clean context, each given its journeys, the setup command,
and an evidence folder. Run journeys that share mutable records one after another.

When a step deviates from the expected result, reproduce it from a clean setup and
narrow it to the fewest steps that still show it. Classify the cause per
[Fix Root Causes](../beto-mode/principles/fix-root-causes.md):

- **Test artifact** (scenario, selector, a misread expectation): fix it and run the
  journey again from a clean setup.
- **Product defect**: record it with its reproduction.
- **Spec gap**: the expected result is undefined or contradicts another source;
  record it as a question for the user.

## 5. Report

Resolve the records location: an existing project convention or configured product
documentation; otherwise ask, defaulting to `docs/qa/<YYYY-MM-DD>-<feature>/`. Save
there the matrix with each journey's verdict (passed, failed, or blocked with what
blocked it) and its evidence, and one bug report per product defect: a title naming
what the user sees, severity, reproduction steps starting from the setup command,
expected and actual results, evidence, and any suspected cause marked inferred.

Lead the reply with the outcome per
[Evidence Before Claims](../beto-mode/principles/evidence-before-claims.md): journeys
run, defects found and their worst severity, shown by the evidence. List the spec
gaps as questions. Offer to file the bug reports in the tracker and to turn chosen
journeys into regression tests through [tdd](../tdd/SKILL.md); do either only after
the user agrees.

Complete when every journey in the approved matrix has a verdict from a run on a
clean setup, every deviation is classified, and every product defect reproduces from
the setup command.
