# Beto Frega Skills

Agent workflows for developers: clarify the problem, define useful increments,
implement them, review the result, and deliver with evidence.

The stages below are a map. Start at the one that matches your work today, and
reuse accepted decisions and existing records instead of repeating earlier stages.

## Install and invoke

The repository is a plugin marketplace for Claude and Codex and an Antigravity plugin.
All three install every skill in `skills/` through the `beto-frega-skills` plugin.

Claude Code:

```sh
claude plugin marketplace add BetoFrega/skills
claude plugin install beto-frega-skills@beto-frega-skills
```

In Claude (Code on the web, Cowork, or the desktop app), add the same GitHub
repository as a plugin marketplace from the plugin settings, then install
`beto-frega-skills`.

Codex:

```sh
codex plugin marketplace add BetoFrega/skills
codex plugin add beto-frega-skills@beto-frega-skills
```

Antigravity (App, CLI, and IDE share the install):

```sh
agy plugin install https://github.com/BetoFrega/skills
```

Antigravity loads the skills, the `beto-agent` subagent, and the `beto-mode` hooks
(`hooks.json` at the plugin root -> `hooks/agy-hook.py`). For the author's personal
global rules, install the `personal/` subdirectory as a separate Antigravity plugin
(`agy plugin install ./personal` from a checkout), which loads `personal/global-rules.md`
via `personal/rules/AGENTS.md`; other users should not install it.

`beto-mode` activates through its skill description in every agent. In Claude and
Antigravity, its hooks stay off until you type `/beto-mode` or `/beto-mode on`, and
`/beto-mode off` turns them off again; the state lasts for the session, through
resume and compaction. While on, they route the session to `beto-mode` and give it a
memory file next to its transcript (or in the conversation's artifact directory in
Antigravity). The Claude marketplace also lists `beto-frega-personal`, whose
`SessionStart` hook injects the author's personal global rules into every Claude
session; other users should not install it.

Skills are namespaced in Claude and Codex, for example `beto-frega-skills:grilling`.
Agents receive a change to skills, agents, or hooks only after the plugin is updated
to a version that carries it.

In Codex, name the skill and provide its scope, references, and intended result:

```text
$grill-with-docs Read the existing checkout contracts and help me select
the next usable increment. Focus on guest checkout.
```

Examples below omit the `beto-frega-skills:` prefix. Other clients use their own
invocation mechanism. Which workflows a host can run depends on its tools, agent
delegation, and project configuration.

Some skills run only when invoked explicitly. An agent that read a skill has not
necessarily run its actions.

## Working principles

[beto-mode](skills/beto-mode/SKILL.md) is the entry point for non-trivial work. It
routes a task to short working principles, such as Keep It Lean, Subtract Around What
You Add, and Fail Loud, Handle on Evidence, and to the workflow skills below. Setup
installs a global pointer to it. Use a principle's name to steer an agent:

```text
Apply fail loud, handle on evidence: reject the duplicate write and alert on it
instead of adding a lock.
```

## 1. Prepare the project

Use [setup-beto-frega-skills](skills/setup-beto-frega-skills/SKILL.md) before first
use or when configuration is missing. It discovers existing conventions, proposes
the missing configuration, and obtains approval before writing. It covers tracker,
domain, product records, communication, observability, accessibility, and optional
edge-case conventions.

```text
$setup-beto-frega-skills Inspect this project's configuration and propose
only the gaps needed to use these workflows.
```

Configuration can live inside or outside the repository. Keep one authoritative
location for each rule and make it discoverable by the configured agents.

## 2. Turn an idea or report into a clear problem

Suppose you want guests to buy without creating an account. Before assigning work,
resolve behavior, terminology, and the uncertainties that affect the first increment.

| Situation | Skill and result |
| --- | --- |
| A selected plan has consequential unanswered questions | [grilling](skills/grilling/SKILL.md): a scoped interview that reaches usable closure. |
| You prefer the familiar explicit interview command | [grill-me](skills/grill-me/SKILL.md): an alias for grilling. |
| Product and domain records already exist | [grill-with-docs](skills/grill-with-docs/SKILL.md): read them first, interview about selected increments, and preserve confirmed knowledge. |
| A question needs trustworthy external evidence | [research](skills/research/SKILL.md): sourced findings with uncertainty retained. |
| A proposed approach depends on actual platform capabilities | [check-feasibility](skills/check-feasibility/SKILL.md): verify those capabilities before recommending it. |
| A small experiment can answer a design question | [prototype](skills/prototype/SKILL.md): a bounded, throwaway demonstrator. |
| Terms or relationships are ambiguous or changing | [domain-modeling](skills/domain-modeling/SKILL.md): sharpen the shared vocabulary and domain records. |

```text
$grill-with-docs Review the current purchase and identity rules. Help me
define the smallest useful guest-checkout increment and its acceptance.
```

Use discoverable facts before asking the user. A prototype or research finding is
evidence for a product decision; the decision still needs approval.

## 3. Choose an approach and preserve the decision

| Situation | Skill and result |
| --- | --- |
| Several alternatives are viable | [recommend](skills/recommend/SKILL.md): compare them and recommend an actionable choice. |
| One pending decision needs an answer | [decide](skills/decide/SKILL.md): present options and a recommendation, then await your choice. |
| You explicitly delegate a specified decision set | [autonomous-decisions](skills/autonomous-decisions/SKILL.md): independent deliberation and evidence-based judgment within existing authority. |
| A decision is already approved | [record-decision](skills/record-decision/SKILL.md): preserve it in the canonical record. |
| The choice changes architecture | [write-adr](skills/write-adr/SKILL.md): record or supersede architectural rationale. |
| You risk committing too early or deferring too long | [last-responsible-moment](skills/last-responsible-moment/SKILL.md): identify what must be decided now and what can wait. |

```text
$recommend Compare the feasible identity approaches for this selected
increment. Include user impact, maintenance cost, and the next decision.
```

Record accepted choices with their rationale and consequences, and keep unresolved
proposals marked as proposals. Autonomous deliberation runs within the permissions
you already granted.

## 4. Define a usable increment and executable work

| Situation | Skill and result |
| --- | --- |
| Confirmed knowledge is scattered across conversations and records | [consolidate](skills/consolidate/SKILL.md): maintain canonical behavior, rules, decisions, increments, and evidence. |
| The selected outcome needs delivery cuts and tickets | [plan-increment](skills/plan-increment/SKILL.md): usable vertical slices, acceptance, dependencies, and executable work. |
| A plan has speculative abstractions or unnecessary phases | [simplify-plan](skills/simplify-plan/SKILL.md): a smaller executable plan using YAGNI, Last Responsible Moment, and proportional SOLID. |
| The change is a migration | [migration-planning](skills/migration-planning/SKILL.md): plan the transition and its operational constraints. |
| An incoming issue or external PR needs classification and readiness | [triage](skills/triage/SKILL.md): verify the report and develop an agent-ready brief through the configured workflow. |

```text
$plan-increment Plan the approved guest-checkout increment. Draft executable
tickets with dependencies, validation, and done criteria; show the breakdown
before publishing.
```

A vertical slice produces a usable result across the necessary layers, and one
increment may need several tickets. Resolve scope and breakdown choices before
publishing, reusing approval already given for the same workset. Ready tickets
still need product approval.

## 5. Implement the selected scope

| Route | Use it when |
| --- | --- |
| [implement](skills/implement/SKILL.md) | Implementing selected work from a specification, tickets, or a request in chat. It validates, reviews, and commits the work. |
| [implement-spec](skills/implement-spec/SKILL.md) | Implementing an entire specification and ticket graph through delegated work, integrated into one PR. |

```text
$implement Implement the selected guest-checkout ticket against its linked
contracts and acceptance criteria.
```

Supporting skills solve specific implementation problems:

| Need | Skill |
| --- | --- |
| Design module boundaries and test seams | [codebase-design](skills/codebase-design/SKILL.md) |
| Develop through tests at agreed seams | [tdd](skills/tdd/SKILL.md) |
| Diagnose a difficult bug or performance regression | [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) |
| Obtain independent help when stuck | [advisory](skills/advisory/SKILL.md) |
| Select models and reasoning effort for delegated assignments | [model-selection](skills/model-selection/SKILL.md) |
| Forecast or batch necessary task authorizations | [permission-preflight](skills/permission-preflight/SKILL.md) |
| Resolve sandbox network or misleading authentication failures | [host-network](skills/host-network/SKILL.md) |
| Resolve an active merge or rebase conflict | [resolving-merge-conflicts](skills/resolving-merge-conflicts/SKILL.md) |
| Guide a genuinely human-only provisioning or cutover step | [wizard](skills/wizard/SKILL.md) |

## 6. Review a concrete result

| Need | Skill and result |
| --- | --- |
| Review a branch, PR, or in-progress change | [code-review](skills/code-review/SKILL.md): findings against the selected scope and standards. |
| Write the PR description, or decide whether the PR is draft or ready | [pr](skills/pr/SKILL.md): a reviewer-facing body describing behavior and validation, pointing the reviewer to the parts that need judgment, with an optional review contract for classifying findings. Keeps a held PR in draft and marks it ready once nothing holds it. |
| Resolve review findings and determine readiness | [review-triage](skills/review-triage/SKILL.md): verified dispositions and a gate covering the current target. |
| Walk through how code runs, or explain a large change through user journeys | [explain-code](skills/explain-code/SKILL.md): a navigable HTML guide from entrypoint to outcome, with editor links to exact lines. `/explain-pr` runs it with the PR scope. |

```text
$code-review Review the current branch against the selected increment and
acceptance criteria. Include affected error paths and observability.
```

Resolve actionable findings and rerun affected validation. Confirm that the
expected reviews ran; passing tests do not show that.

## 7. Deliver and verify the claimed outcome

Invoke [ship-main](skills/ship-main/SKILL.md) when the current task should be
committed, integrated, and pushed through the repository's permitted main route.
It handles required PRs, checks, automatic reviews, finding triage, and remote
readback.

```text
$ship-main
```

Git delivery, deployment, and audience exposure are separate outcomes.
Deployment and publication beyond Git need their own authority.

Use [verify](skills/verify/SKILL.md) when an agent says work is done and you want
proof: it exercises each claimed outcome as its user would and shows the real output,
screenshots, or links, without performing fixes. With no argument it proves every
outcome claimed in the task:

```text
$verify
```

Use [demo-day](skills/demo-day/SKILL.md) to prepare a feature-review demo. It first
agrees on the story with you (audience, key moments, cut, cast, order), then builds a demo
script, reusable setup scenarios that print test data and users, and a rehearsal
through the audience-facing interface that records each feature's demonstrability.
On request, it also records each feature as a staged video with an animated cursor,
spotlights, captions, zoom, and click sounds, staged with you over the rehearsal
screenshots and done only when you approve it.

```text
$demo-day Prepare the demo for guest checkout and saved carts. Rehearse locally
and record a video of each feature.
```

Reconcile supported implementation and delivery observations through
[consolidate](skills/consolidate/SKILL.md), preserving unknowns and release authority.

## 8. Learn and select the next useful work

Use [review-learnings](skills/review-learnings/SKILL.md) after meaningful experiments,
feedback, or delivery observations. It separates evidence from interpretation,
resolves consequential choices, and feeds supported knowledge into canonical records.

```text
$review-learnings Review the guest-checkout results and feedback. Identify
supported learning, unresolved questions, and implications for pending work.
```

Use [review-edge-cases](skills/review-edge-cases/SKILL.md) in a recurring slot when
the project has an edge-case policy. It reads each registered case's event counts and
proposes to handle the case, keep its hypothesis, or delete its assertion.

Use [simplify-codebase](skills/simplify-codebase/SKILL.md), once or in a recurring
slot, to find dead code and needless complexity in code that already exists. It proves
that nothing uses each finding, opens one small PR per simplification, and records what
it covered and what must stay, so the next run continues from there.

```text
$simplify-codebase Find dead code in the checkout service.
```

Use [next-steps](skills/next-steps/SKILL.md) for remaining completion requirements,
learning-review triggers, and ready successors. Publishing new tickets or changing
release controls still needs your approval.

## Commands for an ongoing task

| Intent | Skill |
| --- | --- |
| Understand progress and blockers | [status](skills/status/SKILL.md) |
| Compare current work with agreed scope | [scope-check](skills/scope-check/SKILL.md) |
| Prepare a continuation brief | [handoff](skills/handoff/SKILL.md) |
| Resume the agreed plan through completion | [proceed](skills/proceed/SKILL.md) |

Status, scope checks, handoffs, verification, and next steps only report. Use
`proceed` to continue execution within the existing scope and approvals.

## Maintain the instructions agents and people read

| Need | Skill and result |
| --- | --- |
| Write or improve agent instructions | [writing-for-agents](skills/writing-for-agents/SKILL.md): behavior-changing guidance and useful retrieval structure. |
| Audit a repository for mistakes agents keep repeating | [correct](skills/correct/SKILL.md): each repeated mistake class fixed at the highest level that works, with a check proven on a past mistake. |
| Report a problem in a skill from this plugin | [report-skill-lesson](skills/report-skill-lesson/SKILL.md): an issue on the plugin's repository instead of an edit to the installed copy, with no fact about the repository or account the lesson came from, published only with approval. |
| Reduce an agent document | [prune-agent-docs](skills/prune-agent-docs/SKILL.md): exact, independently reviewed cuts, applied only after authorization. |
| Write reader-facing prose | [writing-for-humans](skills/writing-for-humans/SKILL.md): rules to follow while writing any produced text (plain language, no AI'isms, human length, right tense), plus a self-check before delivery. |
| Fix verb tense and mood | [verb-tense](skills/verb-tense/SKILL.md): the available tenses in English and Portuguese and the errors agents make, such as the present for finished or planned events and missing conditional or subjunctive. |
| Prepare an explicitly delegated low-density tracker report | [report-low-density](skills/report-low-density/SKILL.md): a reproducible flag; publication requires explicit instruction or approval. |
| Investigate a low-density flag | [investigate-low-density](skills/investigate-low-density/SKILL.md): causes and safe reduction options, without implementing fixes. |
| Encode a dense semantic payload | [esds-compress](skills/esds-compress/SKILL.md): compression preserving required operational literals. |
| Recover readable content from that payload | [esds-decompress](skills/esds-decompress/SKILL.md): compact human-readable expansion. |

For ordinary documentation, start with clear prose and links to authoritative
records. Use semantic compression when the task specifically needs that representation.

## Repository layout

- [skills/](skills/): canonical workflows, references, scripts, and agent metadata.
- [agents/](agents/): Claude and Antigravity subagents shipped with the plugin, such
  as `beto-agent`, the delegate that reads beto-mode before working.
- [hooks/](hooks/): the Claude hooks. `/beto-mode on` turns on the ones that point a
  session to `beto-mode` and its session memory file. `pr-body.py` is off until you
  turn on the plugin's "Check PR bodies" option (`check_pr_body`). It then denies opening,
  or marking ready, a PR that changes UI files when its body has no screenshots, and any
  PR whose body has no `Simplification:` line. It needs `python3`.
  Turn it on with `/plugin configure`, or set `CLAUDE_PLUGIN_OPTION_CHECK_PR_BODY=true` in
  the environment, for example in a Claude Code cloud environment.
- [personal/](personal/): the `beto-frega-personal` plugin and the canonical text of
  the author's global rules.
- `.claude-plugin/`, `.codex-plugin/`, and `.agents/plugins/`: plugin and marketplace
  manifests for Claude and Codex. `.antigravity-plugin/` holds the Antigravity
  manifest.

To try unmerged changes, add the checkout itself as a local marketplace, for example
`codex plugin marketplace add "$(git rev-parse --show-toplevel)"`, and install the
plugin from it.
