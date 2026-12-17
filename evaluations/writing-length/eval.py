#!/usr/bin/env python3
"""Writing-length eval: does a reply keep every required fact with at most 10% unnecessary words?

Subcommands:
  bundle                         print the writing rules a session loads, built from this checkout
  judge-prompt SCENARIO REPLY    print the judge prompt for one reply file
  score SCENARIO REPLY JUDGMENT  score one reply from the judge's JSON
  run [--reps N] [--model M] [--judge-model M] [--scenario S]
                                 generate replies with the current rules and score them (needs the claude CLI)
  calibrate [--reps N] [--judge-model M] [--judgments DIR]
                                 judge the hand-written calibration replies N times and compare with expected.json;
                                 with --judgments, read DIR/<scenario>-<name>-<rep>.json instead of calling the CLI
  prompts DIR                    write the calibration judge prompts to DIR, for judging with subagents
"""
import argparse, json, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
MAX_UNNECESSARY = 0.10


def bundle():
    hook = (REPO / "hooks/beto-mode-routing.md").read_text()
    hook = hook[hook.index("Before writing any text"):hook.index("When a signal")].strip()
    skill = (REPO / "skills/writing-for-humans/SKILL.md").read_text().split("---", 2)[2]
    ai = (REPO / "skills/writing-for-humans/references/ai-isms.md").read_text()
    rules = (REPO / "personal/global-rules.md").read_text()
    return (f"# Global rules\n{rules}\n\n# Session hook\n{hook}\n\n"
            f"# Skill writing-for-humans (loaded)\n{skill}\n\n## references/ai-isms.md\n{ai}")


def judge_prompt(scenario, reply_text):
    return ((HERE / "judge-prompt.md").read_text()
            .replace("{scenario}", (HERE / "scenarios" / f"{scenario}.md").read_text())
            .replace("{rubric}", (HERE / "rubrics" / f"{scenario}.json").read_text())
            .replace("{reply}", reply_text))


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def score(scenario, reply_text, judgment):
    rubric = json.loads((HERE / "rubrics" / f"{scenario}.json").read_text())
    text = norm(reply_text)
    errors = []
    missing = []
    for rid in rubric["required"]:
        span = (judgment.get("required") or {}).get(rid)
        if not span:
            missing.append(rid)
        elif norm(span) not in text:
            missing.append(rid)
            errors.append(f"{rid} span not in reply: {span!r}")
    covered = [False] * len(text)
    for item in judgment.get("unnecessary") or []:
        span = norm(item.get("span", ""))
        start = text.find(span) if span else -1
        if start < 0:
            errors.append(f"{item.get('id')} span not in reply: {item.get('span')!r}")
            continue
        for i in range(start, start + len(span)):
            covered[i] = True
    words = list(re.finditer(r"\S+", text))
    # A word counts when a letter or digit of it is covered, so a quoted leading comma
    # does not pull in the word before it.
    unnecessary_words = sum(1 for w in words
                            if any(covered[i] for i in range(w.start(), w.end()) if text[i].isalnum()))
    share = unnecessary_words / len(words) if words else 0.0
    return {
        "words": len(words),
        "missing": missing,
        "unnecessary_share": round(share, 3),
        "pass": not missing and share <= MAX_UNNECESSARY,
        "unlisted": judgment.get("unlisted") or [],
        "errors": errors,
    }


def claude(prompt, model, system=None):
    cmd = ["claude", "-p", "--model", model, "--tools", ""]
    if system is not None:
        cmd += ["--system-prompt", system]
    out = subprocess.run(cmd, input=prompt, capture_output=True, text=True, check=True).stdout
    return out.strip()


def parse_json(out):
    return json.loads(out[out.index("{"):out.rindex("}") + 1])


def judge(scenario, reply_text, model):
    return parse_json(claude(judge_prompt(scenario, reply_text), model))


def scenarios(only=None):
    names = sorted(p.stem for p in (HERE / "scenarios").glob("*.md"))
    return [only] if only else names


def cmd_run(a):
    out_dir = HERE / "runs" / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True)
    system = bundle()
    rows = []
    for s in scenarios(a.scenario):
        task = (HERE / "scenarios" / f"{s}.md").read_text()
        for r in range(1, a.reps + 1):
            reply = claude(task, a.model, system=system)
            j = judge(s, reply, a.judge_model)
            res = score(s, reply, j)
            (out_dir / f"{s}-{r}.md").write_text(reply + "\n")
            (out_dir / f"{s}-{r}.json").write_text(json.dumps({"judgment": j, "score": res}, ensure_ascii=False, indent=1))
            rows.append((s, r, res))
            print(f"{s} #{r}: {res['words']} words, missing {res['missing'] or '-'}, "
                  f"unnecessary {res['unnecessary_share']:.0%}, {'PASS' if res['pass'] else 'FAIL'}")
    passed = sum(res["pass"] for _, _, res in rows)
    print(f"\n{passed}/{len(rows)} replies pass. Outputs in {out_dir}")


def load_or_judge(a, scenario, name, rep, reply):
    if a.judgments:
        return parse_json((Path(a.judgments) / f"{scenario}-{name}-{rep}.json").read_text())
    return judge(scenario, reply, a.judge_model)


def cmd_prompts(a):
    out = Path(a.dir); out.mkdir(parents=True, exist_ok=True)
    for s in scenarios():
        for name in json.loads((HERE / "calibration" / s / "expected.json").read_text()):
            reply = (HERE / "calibration" / s / f"{name}.md").read_text()
            (out / f"{s}-{name}.prompt.md").write_text(judge_prompt(s, reply))
    print(f"judge prompts in {out}; write each judgment to {out}/<scenario>-<name>-<rep>.json")


def cmd_calibrate(a):
    ok = True
    for s in scenarios():
        cal = HERE / "calibration" / s
        expected = json.loads((cal / "expected.json").read_text())
        for name, exp in expected.items():
            reply = (cal / f"{name}.md").read_text()
            results = [score(s, reply, load_or_judge(a, s, name, r, reply)) for r in range(1, a.reps + 1)]
            shares = [r["unnecessary_share"] for r in results]
            agree = all(r["pass"] == exp["pass"] and r["missing"] == exp["missing"] for r in results)
            ok &= agree
            print(f"{s}/{name}: expected {'PASS' if exp['pass'] else 'FAIL'} missing {exp['missing'] or '-'}; "
                  f"got {[('PASS' if r['pass'] else 'FAIL') + str(r['missing'] or '') for r in results]}, "
                  f"unnecessary {min(shares):.0%}-{max(shares):.0%} {'ok' if agree else 'MISMATCH'}")
            for r in results:
                for e in r["errors"]:
                    print(f"  judge error: {e}")
    print("\ncalibration", "agrees with expected.json" if ok else "has mismatches")
    sys.exit(0 if ok else 1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("bundle")
    jp = sub.add_parser("judge-prompt"); jp.add_argument("scenario"); jp.add_argument("reply")
    sp = sub.add_parser("score"); sp.add_argument("scenario"); sp.add_argument("reply"); sp.add_argument("judgment")
    rp = sub.add_parser("run")
    rp.add_argument("--reps", type=int, default=3); rp.add_argument("--scenario")
    rp.add_argument("--model", default="sonnet"); rp.add_argument("--judge-model", default="opus")
    cp = sub.add_parser("calibrate")
    cp.add_argument("--reps", type=int, default=3); cp.add_argument("--judge-model", default="opus")
    cp.add_argument("--judgments")
    pp = sub.add_parser("prompts"); pp.add_argument("dir")
    a = p.parse_args()
    if a.cmd == "bundle":
        print(bundle())
    elif a.cmd == "judge-prompt":
        print(judge_prompt(a.scenario, Path(a.reply).read_text()))
    elif a.cmd == "score":
        print(json.dumps(score(a.scenario, Path(a.reply).read_text(), json.loads(Path(a.judgment).read_text())),
                         ensure_ascii=False, indent=1))
    elif a.cmd == "prompts":
        cmd_prompts(a)
    elif a.cmd == "run":
        cmd_run(a)
    else:
        cmd_calibrate(a)


if __name__ == "__main__":
    main()
