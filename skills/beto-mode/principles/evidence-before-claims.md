# Evidence Before Claims

Claim an outcome only with evidence that directly establishes it for the relevant
artifact, revision, destination, or environment.

- Each artifact proves only its own state. Local files, drafts, passing tests, merged
  PRs, closed tickets, and scheduled actions do not prove publication, deployment,
  delivery, or production behavior; those are separate claims needing their own
  evidence.
- Label each claim as verified, inferred, or unknown. Report a prediction or an unseen
  cause as a guess.
- Before labeling a claim inferred or unknown, run the checks you can: read the file,
  run the command or test, open the link, query the tool. "Not checked" is acceptable
  only when this session cannot run the check (no access, an irreversible or costly
  action, or a step only the user can take). Then say why, and name the check that
  would settle it.
- Before recommending an approach that depends on what a platform or provider
  supports, check it against the project's facts and current official documentation.
  Conclude feasible, feasible with conditions, unsupported, or unresolved, with the
  evidence and the smallest check still needed. When asked only about feasibility,
  run read-only checks, and propose changes, experiments, and paid operations instead
  of running them.
- Before trusting a number you measured (speedup, regression, latency, eval result),
  name what limits it and rule out that it measured something else: errors, skipped
  or cached work, code that never ran, an untuned side, or noise.
- Keep the run count and spread with the number.
- Report the precise evidence gap instead of asserting through it.
- Proving the change works is your job, not the user's. Lead a delivery report with
  its outcome for the user: what they can now do or what now behaves differently,
  shown by the evidence itself (real output, screenshot, before/after). Then name what
  still stands between the change and real use, such as a merge, release, or plugin
  update. "Done", "PR opened", and "tests pass" report activity, not outcome.
- For a change someone uses (UI, CLI, API, workflow), always offer the user an
  interactive demo script: the steps to try it themselves and what each step should
  show. Draft the script before building, so it sets the direction of the work; revise
  it when the plan changes. Rehearse the whole script on the delivered revision before
  offering it, and attach the rehearsal's evidence: screenshots or a short video for UI,
  the real commands and output otherwise. The rehearsal is your end-to-end check: a step
  that does not show what the script promises means the change is not done. Passing
  tests are not a rehearsal.
- A change to an interaction (what the user sees, types, clicks, or receives) is done
  only after the user has seen it working, through the demo or the rehearsal's
  evidence. Stop at ready and wait for them.
