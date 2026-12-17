# Writing length

Checks whether a reply written under the writing rules keeps every fact its reader needs and spends at most 10% of its words on content the reader would not miss. The rules come from this checkout: `personal/global-rules.md`, the writing paragraph of `hooks/beto-mode-routing.md`, and `skills/writing-for-humans` with its AI'isms reference.

## Criteria

A reply passes when both hold:

- **Recall**: every required item in the scenario's rubric appears. A limit of the work counts only where it belongs: the csv-export rubric requires "staging copy" inside the sentence, heading, or caption that gives the result, and counts a separate "only measured on staging" sentence as unnecessary.
- **Unnecessary share ≤ 10%**: words inside spans the judge tags with an unnecessary id, divided by the reply's words.

The judge copies verbatim spans for each required item and each unnecessary id, and `eval.py` does the arithmetic, so a span that is not in the reply is reported as a judge error instead of being scored. Content the rubric does not cover is never scored; the judge lists it under `unlisted`, and those lists are where the rubric grows.

## Files

- `scenarios/*.md`: the conversation and work log the writer answers.
- `rubrics/*.json`: required items, unnecessary ids, and neutral content per scenario.
- `judge-prompt.md`: the judge's instructions.
- `calibration/<scenario>/*.md` and `expected.json`: hand-written replies with known verdicts (ideal, paraphrased, bloated, missing a fact, limit stated as a loose caveat).

## Running

With the `claude` CLI signed in:

```sh
python3 eval.py calibrate --reps 3        # the judge must reproduce expected.json on every rep
python3 eval.py run --reps 3              # generate replies with the current rules, judge, and score
```

`run` writes replies, judgments, and scores to `runs/<timestamp>/` (ignored by git). Defaults: writer `sonnet`, judge `opus`.

Without the CLI, an agent can run the same steps with subagents: `python3 eval.py prompts DIR` writes one judge prompt per calibration reply, each subagent writes its JSON answer to `DIR/<scenario>-<name>-<rep>.json`, and `python3 eval.py calibrate --judgments DIR` scores them. For generated replies, `python3 eval.py bundle` prints the rules to give the writer as standing instructions, `judge-prompt` builds the judge prompt for one reply, and `score` scores one judgment.

## Reliability

Calibration on 2026-12-17 (Opus judge, 3 reps per reply): all 24 judgments matched `expected.json`, and the unnecessary share of each reply varied by at most 3 points across reps. On six generated replies judged 3 times each, five got the same share every time and one varied between 19% and 27%, all with the same verdict.

Before using `run` to compare rule changes, run `calibrate`, use at least 3 replies per scenario, and read the `unlisted` spans: a rule change that moves bloat into content the rubric does not cover would pass unnoticed.
