# Writing length

Checks whether a reply written under the writing rules keeps every fact its reader needs and spends at most 10% of its words on content the reader would not miss. The rules come from this checkout: `personal/global-rules.md`, the writing paragraph of `hooks/beto-mode-routing.md`, and `skills/writing-for-humans` with its AI'isms reference.

## Criteria

A reply passes when both hold:

- **Recall**: every required item in the scenario's rubric appears. A limit of the work counts only where it belongs: the csv-export rubric requires "staging copy" inside the sentence, heading, or caption that gives the result, and counts a separate "only measured on staging" sentence as unnecessary.
- **Unnecessary share ≤ 10%**: words inside spans the judge tags with an unnecessary id, divided by the reply's words.

The judge copies verbatim spans for each required item and each unnecessary id, and `eval.py` does the arithmetic, so a span that is not in the reply is reported as a judge error instead of being scored. Each generated reply is judged 3 times: its share is the median, and an item counts as missing when most judgments miss it.

Content the rubric does not cover is never scored. The judge lists it under `unlisted`, and the report shows its share of the reply as a separate column: a rule change that moves bloat into uncovered content shows up there, and those spans are where the rubric grows.

## Scenarios

Each rubric carries a `split`. Tune rules against `dev`; read `holdout` only to confirm a change, so the rules don't fit the scenarios they were tuned on.

| Scenario | Split | What it tests |
| --- | --- | --- |
| `csv-export` | dev | status with a noisy work log, a limit of the measurement, and a side finding |
| `flaky-test` | dev | short status after a fix, with a side finding |
| `currency-decision` | dev | a status that needs a decision: options, consequences, recommendation |
| `node-version` | dev | a one-line factual question with tempting extras in the log |
| `rate-limit-resume` | holdout | picking a task back up a day later: enough context, without replaying it |
| `export-pr-body` | holdout | an English PR body for reviewers, with work history to leave out |

## Files

- `scenarios/*.md`: the conversation and work log the writer answers.
- `rubrics/*.json`: split, required items, unnecessary ids, and neutral content per scenario.
- `judge-prompt.md`: the judge's instructions.
- `calibration/<scenario>/*.md` and `expected.json`: hand-written replies with known verdicts (ideal, bloated, missing a fact, and for some scenarios paraphrased or with a loose caveat).

## Running

With the `claude` CLI signed in:

```sh
python3 eval.py calibrate --reps 3                 # the judge must reproduce expected.json on every rep
python3 eval.py run --reps 3 --split dev           # generate replies with the current rules, judge 3 times, report
python3 eval.py run --reps 3 --rules-ref main      # the same with the rules as they are on another git ref
python3 eval.py report runs/<after> runs/<before>  # compare two runs per scenario
```

`run` writes replies and judgments to `runs/<timestamp>/` (ignored by git). Every CLI call runs with `--safe-mode`, so the installed plugin's hooks and the user's CLAUDE.md don't add a second copy of the rules. Defaults: writer `sonnet`, judge `opus`, 3 judgments per reply.

Without the CLI, an agent runs the same steps with subagents:

1. `python3 eval.py prepare DIR --reps 3 [--split dev] [--rules-ref REF]` writes one writer prompt per scenario. A fresh subagent per reply reads it and writes the reply to `DIR/<scenario>-<rep>.md`.
2. `python3 eval.py judge-prompts DIR` writes a judge prompt per reply. Subagents write 3 independent judgments of each to `DIR/<scenario>-<rep>.j<k>.json`.
3. `python3 eval.py report DIR [BEFORE_DIR]`.

Subagents inherit the session's own hooks and CLAUDE.md, so the writer also sees the installed version of the rules. Both sides of a comparison get the same extra copy, which keeps the comparison fair but inflates absolute shares; prefer the CLI for absolute numbers.

For calibration, `python3 eval.py prompts DIR` writes one judge prompt per calibration reply, judgments go to `DIR/<scenario>-<name>-<rep>.json`, and `python3 eval.py calibrate --judgments DIR [--scenario S]` scores them.

## Reliability

Calibration (Opus judge, 3 reps per reply): all 24 judgments on the first two scenarios (2026-12-17), all 36 on the four newer ones, and the 12 on `node-version` after its rubric started accepting a marked side finding at the end matched `expected.json`. Shares of one reply varied by at most 6 points across reps.

Baseline with the rules on main after PR #97 (Sonnet writer, 3 replies per scenario, 3 judgments each): dev 6/12 pass with a mean unnecessary share of 28.5%, holdout 0/6 at 24.4%. No reply missed a required item. csv-export and flaky-test pass; node-version answers a one-number question in about 90 words, and the decision, resume, and PR-body scenarios fail on process detail and repeated facts.
