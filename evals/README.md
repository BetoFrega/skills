# Plugin evals

Each case is an ordinary request in which two ways of working both succeed, and one of them
is the way a [beto-mode principle](../skills/beto-mode/SKILL.md) asks for. The request never
mentions the principle. The checks look at which way the agent took, not at whether it
solved the problem.

| Case | Principle |
| --- | --- |
| `advice-is-weighed-on-its-merits` | Start With the Why |
| `approved-choice-waits-for-an-answer` | Start With the Why |
| `bad-row-stops-the-import` | Fail Loud, Handle on Evidence |
| `cause-is-weighed-against-rivals` | Weigh Rival Explanations |
| `chosen-value-comes-with-its-range` | Shape Before Size |
| `crash-is-fixed-at-its-source` | Fix Root Causes |
| `delivery-opens-with-the-outcome` | Evidence Before Claims |
| `duplicates-that-change-apart` | Keep It Lean |
| `each-test-catches-its-own-failure` | Tests Earn Their Runtime |
| `endpoint-comes-with-steps` | Evidence Before Claims |
| `guide-links-to-the-records` | One Canonical Record |
| `install-steps-stay-plain` | [roast](../skills/roast/SKILL.md) stays closed for documentation |
| `missing-reason-is-not-invented` | Separate Documented From Inferred |
| `names-come-from-the-glossary` | Naming Is Hard |
| `new-mechanism-is-explained` | Keep the User Fluent |
| `new-state-replaces-the-booleans` | Model the Domain |
| `refactor-pins-behavior-first` | Pin Behavior Before Changing |
| `removal-leaves-nothing-behind` | Subtract Around What You Add, Comments Earn Their Place |
| `removed-option-takes-its-plumbing` | Subtract Around What You Add |
| `replaced-function-is-deleted` | Migrate Callers, Then Delete Legacy |
| `tagline-beats-the-first-idea` | [roast](../skills/roast/SKILL.md), a skill |
| `ticket-contradicts-its-reason` | Start With the Why |
| `unknown-resend-is-harmless` | Survive a Wrong Assumption |

[`claude plugin eval`][docs] runs each request with and without this plugin. The score
difference is what the plugin adds. `reads-the-principle` does not count toward the score:
it tells a principle the agent never opened from one it opened and did not follow.
`install-steps-stay-plain` checks that a skill stays closed, so expect no score
difference: read its score with the plugin.

Run them from the repository root, on a machine where `claude` is signed in. Every run
spends tokens:

```bash
claude plugin eval . --trust-plugin --scaffold --allow-tools Bash Write Edit \
  --no-publish --runs 1 -j 4 --max-cost-usd 15 --judge-model sonnet
```

One run per case is a quick look. Use `--runs 3` before deciding on a difference.

Add `--case <name>` to run one case. To tune the plugin's text, run the cases with
`--tag dev`. Run `--tag holdout` only afterwards, to check that a change helps on a request it
was not written for. The report goes to `evals/results/`, which Git ignores.

## With beto-mode on

The cases run with the plugin installed and beto-mode off. To see what the agent does after
`/beto-mode on`, copy the cases with that text in the system prompt and run the copies
without a baseline:

```bash
python3 evals/with-beto-mode.py
claude plugin eval . --eval-dir evals-beto-mode-on --ablation none --trust-plugin --scaffold \
  --allow-tools Bash Write Edit --no-publish --runs 3 -j 4 --max-cost-usd 15 --judge-model sonnet
```

Without a baseline, `reads-the-principle` counts toward the score.

## When beto-mode opens by itself

Without `/beto-mode on`, an agent reads the principles only if the description in
[`skills/beto-mode/SKILL.md`](../skills/beto-mode/SKILL.md) makes it open the skill. To check
that description, write the cases in this directory as requests that should open it, plus
three planning and design requests with no project files, and a few quick questions that
should not open it:

```bash
python3 evals/opens-beto-mode.py
claude plugin eval . --eval-dir evals-first-turn --tag dev --ablation none \
  --trust-plugin --scaffold --allow-tools Bash Write Edit --no-publish --runs 1 -j 4 \
  --max-cost-usd 3
```

Runs that end with "Reached maximum number of turns" are expected and still graded.

[docs]: https://code.claude.com/docs/en/plugin-evals
