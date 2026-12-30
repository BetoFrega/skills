---
name: beto-mode
description: Load before the first look at the project when asked to add, fix, change, remove, refactor, test, review, investigate, or document something in it, even if the request is one line, and before planning, designing, or choosing between approaches, with or without project files. Gives the working principles that shape the task. Skip for quick questions that need no project files.
---

# Beto mode

Route the task to the principles and workflow skills it triggers. Global rules keep
authority over decisions and permissions.

Once read, beto-mode stays active for the rest of the session, across every task,
until the user turns it off. `/beto-mode` or `/beto-mode on` also turns on its Claude
hooks for the session; `/beto-mode off` turns beto-mode and its hooks off until the
user turns them on again.

## Principles First

Before starting work, and again when a new message changes the task, name the
principles from the index below that the task triggers, each with the step or choice
it will shape, and the routes the task takes. Then act without waiting for approval.

`Principles: Pin Behavior Before Changing (characterize the parser first); Keep It
Lean (no new option). Routes: tdd, code-review.`

Read each named principle's file before the work it shapes. When the work meets a
trigger you missed, add that principle before continuing. The Signal line then
reports which of these principles changed a decision.

## Signal

End each reply that carries work (a result, recommendation, plan, review, or
delivery) with one line that shows beto-mode is active:

`🧭 beto-mode: <principle> (<choice it changed>); <skill used>`

Name each principle that changed a decision in this reply, with that choice, and each
workflow skill used. Cite only principles whose file you read in this session. Write
the choices in the reply's language. When nothing applied, end with
`🧭 beto-mode: no principle applied`. Leave the line off short answers,
acknowledgements, and one-line status updates.

## Session Memory

Start a session memory file when the work may outlast the context or continues past
one delivery, or when you park a topic; it keeps what matters after compaction. A small
request needs none. Use the path the session names; with none, create it outside the
repository and state its path in the conversation so a summary keeps it. It holds
current state, not history, in these sections: Goal, Requests and corrections,
Decisions (with who approved), Constraints, Facts, Open items, Parked topics. Write one
line per entry when it comes up, edit it in place when it changes, and delete it once
done. Leave out what the repository or tracker records. Past about 60 lines, rewrite it
whole. After compaction or resume, read it before continuing.

## Principles

Read a principle's file in full before applying it.

Each entry says when it applies. Files live at `principles/<name>.md`.

- **Start With the Why** (`start-with-the-why`). Acting on a directive (requirement,
  request, rule, review finding, or ticket): implementing, investigating, reviewing,
  testing, or asking someone to deliver it; or citing one as the reason to keep, refuse,
  or skip something.
- **Keep It Lean** (`keep-it-lean`). Scoping a change, choosing a design, simplifying a
  plan, or tempted to add an abstraction, option, dependency, or optimization.
- **Compute Where It's Cheap** (`compute-where-its-cheap`). Planning, writing, or
  reviewing CPU-heavy work that grows with the data or runs often.
- **Last Responsible Moment** (`last-responsible-moment`). Choosing a design,
  deciding whether to settle a choice now or later, or making or simplifying a plan that
  commits beyond the next increment.
- **Subtract Around What You Add** (`subtract-around-what-you-add`). Adding to an existing area,
  refactoring, migrating, or simplifying a plan or document; finishing a working change
  before review. Remove first, build, then simplify again.
- **Pin Behavior Before Changing** (`pin-behavior-before-changing`). Refactoring,
  fixing, migrating, or deleting existing code.
- **Least Surprise** (`least-surprise`). Writing or reviewing code someone must read,
  trace, or change.
- **Naming Is Hard** (`naming-is-hard`). Naming or renaming anything (identifier,
  file, branch, skill, option, event, term, ticket, or PR title), or reviewing a
  change that does.
- **Comments Earn Their Place** (`comments-earn-their-place`). Writing, editing, or
  deleting a code comment, or reviewing a change that does.
- **Fail Loud, Handle on Evidence** (`fail-loud-handle-on-evidence`). Deciding which
  failures, edge cases, or concurrency risks the code handles; writing briefs, plans,
  or review findings about them.
- **Survive a Wrong Assumption** (`survive-a-wrong-assumption`). Planning, writing, or
  reviewing code that depends on something not confirmed: an external system's behavior,
  the shape or volume of real data, the environment, or a pending decision.
- **Boundary Discipline** (`boundary-discipline`). Wiring validation, parsing, error
  handling, or framework adapters, or designing types and signatures.
- **Security by Design** (`security-by-design`). Touching a trust boundary: untrusted
  input, authentication, authorization, secrets, personal data, permissions, or a new
  dependency or network exposure.
- **Fix Root Causes** (`fix-root-causes`). Debugging a failure or regression.
- **Shape Before Size** (`shape-before-size`). Adding, choosing, or changing a number
  (timeout, retry count, threshold, limit, dimension) that decides whether something
  works, including one meant to make a failed check pass.
- **Attack the Premise** (`attack-the-premise`). Two or more fixes sharing one premise
  have failed the same check.
- **Weigh Rival Explanations** (`weigh-rival-explanations`). Explaining why something
  happened (a failure, incident, metric shift, or past decision), or judging whether a
  change caused an effect.
- **Test Behavior, Not Implementation** (`test-behavior-not-implementation`). Writing,
  changing, or keeping a test.
- **Tests Earn Their Runtime** (`tests-earn-their-runtime`). Adding or keeping a test,
  or reviewing a change that adds tests.
- **Model the Domain** (`model-the-domain`). Writing stateful logic, or code that
  branches a lot or repeats a shape assumption across files.
- **Migrate Callers, Then Delete Legacy** (`migrate-callers-then-delete-legacy`).
  Introducing a new internal API while old callers exist.
- **Bound the Downside** (`bound-the-downside`). Comparing options, or about to take a
  step that neither a revert nor a flag flip would undo.
- **Price the Experiment** (`price-the-experiment`). Tempted to prototype, spike, or
  measure before deciding, or deciding something costly to reverse or hard to predict.
- **Don't Spend Avoidable Time** (`dont-spend-avoidable-time`). Choosing between paths,
  sequencing work, deliberating longer than the next step needs, or about to run a
  test suite, benchmark, or other slow check.
- **Build the Lever** (`build-the-lever`). Any non-trivial edit, migration, analysis,
  or check that a script, codemod, or generator could do or prove.
- **Sequence Verifiable Units** (`sequence-verifiable-units`). Multi-step work, sweeps,
  migrations, or ordering commits and PRs; reporting progress on them.
- **Encode Lessons in Structure** (`encode-lessons-in-structure`). Writing the same
  instruction a second time, meeting a recurring correction, or about to change a
  skill or agent instruction.
- **Evidence Before Claims** (`evidence-before-claims`). Planning a change someone
  will use; reporting a result, status, completion, or measured number; judging
  whether something works or is feasible; or recommending an approach that depends on
  what a platform supports.
- **One Canonical Record** (`one-canonical-record`). Recording an approved decision, or
  writing or updating a rule, term, or other fact that may already be recorded
  elsewhere.
- **Protect the User's Focus** (`protect-the-users-focus`). A signal about another
  topic (CI, PR activity, another thread, a finished task, a side discovery) arrives
  while the user is discussing a topic, or a topic closes with items still open.
- **Keep the User Fluent** (`keep-the-user-fluent`). Delivering a change that relies
  on a mechanism (library, API, pattern, or part of the system) new to the user.
- **Separate Documented From Inferred** (`separate-documented-from-inferred`). Writing
  a spec, record, brief, explanation, or citation, or meeting a missing detail.

## Routes

Match the situation and use the named skill. Skip a route whose result already exists
in settled decisions or records.

**Clarify the problem**

- Selected plan or idea with consequential open questions → `grilling`.
- Question needing trustworthy external evidence → `research`.
- Design question a small throwaway build can answer → `prototype`, after
  Price the Experiment.
- Ambiguous or changing terms → `domain-modeling`.

**Decide**

- Several viable alternatives, or the user asks for the next pending decision →
  `recommend`.
- Choosing architecture, a data model, a public interface, or a lasting dependency, or
  changing behavior already fixed or reverted twice once its cause is confirmed, even
  when one answer looks obvious → `recommend`, starting at its Challenge the obvious
  answer.
- Approved decision to preserve → product or business, `consolidate`; architectural,
  `write-adr`.

**Plan**

- Scattered confirmed knowledge → `consolidate`.
- Selected outcome needing slices and tickets → `plan-increment`.
- Migration → `migration-planning`.

**Build**

- Coding selected work from a spec, tickets, or a request in chat → `implement`.
- Making anything creative, in text, image, video, sound, or any other medium →
  `roast`.
- Module boundaries and seams → `codebase-design`; test-first work → `tdd`.
- Simplifying existing code or finding dead code, with no feature or fix in progress →
  `simplify-codebase`.
- Hard bug or performance regression → `diagnosing-bugs`.
- Stuck, repeated errors, or a consequential diagnosis → `advisory`.
- Delegating work → `model-selection`; in Claude, spawn delegates as the
  `beto-frega-skills:beto-agent` subagent. Name only principles from the index above
  in a delegate's brief, and paste any other rule it must follow.

**Review and deliver**

- Review a change → `code-review`; triage its findings → `review-triage`.
- PR body, or a PR that must wait or becomes ready to merge → `pr`; confirm a claimed
  outcome → `verify`; deliver to main → suggest `/ship-main`, which only the user runs.
- Before writing text a person will read (messages, docs, PR bodies, tickets) →
  load `writing-for-humans` and follow its rules as you write.
- Remaining work and successors → `next-steps`; learning from results →
  `review-learnings`.

**Instructions**

- Creating or editing skills, `AGENTS.md`, or `CLAUDE.md` → `writing-for-agents`.
- Lesson about, or change to, a skill from an installed plugin →
  `report-skill-lesson`.
- Periodic audit of repeated agent mistakes in a repository → suggest `/correct`.
