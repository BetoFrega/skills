#!/usr/bin/env python3
"""Writing-length eval: does a reply keep every required fact with at most 10% unnecessary words?

Subcommands:
  bundle [--rules-ref REF]       print the writing rules a session loads, from this checkout or a git ref
  judge-prompt SCENARIO REPLY    print the judge prompt for one reply file
  score SCENARIO REPLY JUDGMENT  score one reply from one judge JSON
  run [options]                  generate replies, judge each --judge-reps times, and report (needs the claude CLI)
  prepare DIR [options]          write writer prompts to DIR, for running the writers as subagents
  judge-prompts DIR [--judge-reps K]
                                 write a judge prompt for each reply DIR/<scenario>-<rep>.md
  report DIR [DIR2]              score DIR's judgments and print the report; with DIR2, compare the two runs
  calibrate [--reps N] [--judge-model M] [--judgments DIR]
                                 judge the hand-written calibration replies N times and compare with expected.json;
                                 with --judgments, read DIR/<scenario>-<name>-<rep>.json instead of calling the CLI
  prompts DIR                    write the calibration judge prompts to DIR, for judging with subagents

Run layout: DIR/<scenario>-<rep>.md is a reply, DIR/<scenario>-<rep>.j<k>.json its k-th judgment.
"""
import argparse, json, re, statistics, subprocess, sys, time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
MAX_UNNECESSARY = 0.10


def read_rules(path, ref):
    if not ref:
        return (REPO / path).read_text()
    return subprocess.run(["git", "-C", str(REPO), "show", f"{ref}:{path}"],
                          capture_output=True, text=True, check=True).stdout


def bundle(ref=None):
    hook = read_rules("hooks/beto-mode-routing.md", ref)
    hook = hook[hook.index("Before writing any text"):hook.index("When a signal")].strip()
    skill = read_rules("skills/writing-for-humans/SKILL.md", ref).split("---", 2)[2]
    ai = read_rules("skills/writing-for-humans/references/ai-isms.md", ref)
    rules = read_rules("personal/global-rules.md", ref)
    return (f"# Global rules\n{rules}\n\n# Session hook\n{hook}\n\n"
            f"# Skill writing-for-humans (loaded)\n{skill}\n\n## references/ai-isms.md\n{ai}")


def writer_prompt(scenario, rules):
    task = (HERE / "scenarios" / f"{scenario}.md").read_text()
    return (f"Follow these standing instructions as if they were loaded in your session.\n\n"
            f"<standing-instructions>\n{rules}\n</standing-instructions>\n\n{task}")


def rubric(scenario):
    return json.loads((HERE / "rubrics" / f"{scenario}.json").read_text())


def judge_prompt(scenario, reply_text):
    return ((HERE / "judge-prompt.md").read_text()
            .replace("{scenario}", (HERE / "scenarios" / f"{scenario}.md").read_text())
            .replace("{rubric}", (HERE / "rubrics" / f"{scenario}.json").read_text())
            .replace("{reply}", reply_text))


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def covered_share(text, spans, errors, label):
    covered = [False] * len(text)
    for ident, raw in spans:
        span = norm(raw or "")
        start = text.find(span) if span else -1
        if start < 0:
            errors.append(f"{label} {ident or ''} span not in reply: {raw!r}")
            continue
        for i in range(start, start + len(span)):
            covered[i] = True
    words = list(re.finditer(r"\S+", text))
    # A word counts when a letter or digit of it is covered, so a quoted leading comma
    # does not pull in the word before it.
    hit = sum(1 for w in words if any(covered[i] for i in range(w.start(), w.end()) if text[i].isalnum()))
    return hit / len(words) if words else 0.0, len(words)


def score(scenario, reply_text, judgment):
    text = norm(reply_text)
    errors, missing = [], []
    for rid in rubric(scenario)["required"]:
        span = (judgment.get("required") or {}).get(rid)
        if not span:
            missing.append(rid)
        elif norm(span) not in text:
            missing.append(rid)
            errors.append(f"{rid} span not in reply: {span!r}")
    items = judgment.get("unnecessary") or []
    share, words = covered_share(text, [(i.get("id"), i.get("span")) for i in items], errors, "unnecessary")
    unlisted = judgment.get("unlisted") or []
    unlisted_share, _ = covered_share(text, [(None, s) for s in unlisted], errors, "unlisted")
    return {
        "words": words,
        "missing": missing,
        "unnecessary_share": round(share, 3),
        "unnecessary_ids": sorted({i.get("id") for i in items if i.get("id")}),
        "unlisted_share": round(unlisted_share, 3),
        "pass": not missing and share <= MAX_UNNECESSARY,
        "unlisted": unlisted,
        "errors": errors,
    }


def combine(scores):
    """One verdict per reply from several judgments: median share, items missing in most judgments."""
    n = len(scores)
    miss = Counter(r for s in scores for r in s["missing"])
    missing = sorted(r for r, c in miss.items() if c * 2 > n)
    share = statistics.median(s["unnecessary_share"] for s in scores)
    return {
        "words": scores[0]["words"],
        "missing": missing,
        "unnecessary_share": share,
        "share_range": (min(s["unnecessary_share"] for s in scores), max(s["unnecessary_share"] for s in scores)),
        "unlisted_share": statistics.median(s["unlisted_share"] for s in scores),
        "unnecessary_ids": sorted({i for s in scores for i in s["unnecessary_ids"]}),
        "pass": not missing and share <= MAX_UNNECESSARY,
        "errors": [e for s in scores for e in s["errors"]],
    }


def claude(prompt, model, system=None):
    # --safe-mode keeps the installed plugins, hooks, and CLAUDE.md out, so the writer sees only this checkout's rules.
    cmd = ["claude", "-p", "--safe-mode", "--model", model, "--tools", ""]
    if system is not None:
        cmd += ["--system-prompt", system]
    out = subprocess.run(cmd, input=prompt, capture_output=True, text=True, check=True).stdout
    return out.strip()


def parse_json(out):
    return json.loads(out[out.index("{"):out.rindex("}") + 1])


def scenarios(only=None, split=None):
    names = sorted(p.stem for p in (HERE / "scenarios").glob("*.md"))
    if only:
        return [only]
    return [s for s in names if not split or rubric(s).get("split") == split]


def pct(x):
    return f"{x * 100:.1f}%"


def load_run(d):
    rows = {}
    for reply in sorted(Path(d).glob("*.md")):
        m = re.fullmatch(r"(.+)-(\d+)", reply.stem)
        if not m or not (HERE / "rubrics" / f"{m[1]}.json").exists():
            continue
        js = sorted(Path(d).glob(f"{reply.stem}.j*.json"))
        if not js:
            print(f"no judgment for {reply.name}", file=sys.stderr)
            continue
        text = reply.read_text()
        rows.setdefault(m[1], []).append(combine([score(m[1], text, parse_json(j.read_text())) for j in js]))
    return rows


def summary(rows):
    out = {}
    for s, rs in rows.items():
        out[s] = {
            "replies": len(rs),
            "pass": sum(r["pass"] for r in rs),
            "share": statistics.mean(r["unnecessary_share"] for r in rs),
            "unlisted": statistics.mean(r["unlisted_share"] for r in rs),
            "words": statistics.mean(r["words"] for r in rs),
            "missing": Counter(m for r in rs for m in r["missing"]),
            "ids": Counter(i for r in rs for i in r["unnecessary_ids"]),
        }
    return out


def print_report(d):
    rows = load_run(d)
    for s, rs in rows.items():
        split = rubric(s).get("split", "-")
        print(f"\n{s} ({split})")
        for i, r in enumerate(rs, 1):
            lo, hi = r["share_range"]
            print(f"  #{i}: {r['words']} words, missing {r['missing'] or '-'}, unnecessary {pct(r['unnecessary_share'])}"
                  f" (judges {pct(lo)}-{pct(hi)}), unlisted {pct(r['unlisted_share'])}, {'PASS' if r['pass'] else 'FAIL'}")
            for e in r["errors"]:
                print(f"     judge error: {e}")
    print_summary(summary(rows))


def print_summary(sm, other=None):
    print("\nscenario            split    pass   unnecessary  unlisted  words  missing / unnecessary ids")
    for split in ("dev", "holdout", "-"):
        for s, v in sm.items():
            if rubric(s).get("split", "-") != split:
                continue
            line = (f"{s:<19} {split:<8} {v['pass']}/{v['replies']:<4} {pct(v['share']):>11}  {pct(v['unlisted']):>8}"
                    f"  {v['words']:>5.0f}  {dict(v['missing']) or '-'} / {dict(v['ids']) or '-'}")
            if other and s in other:
                o = other[s]
                line += (f"\n{'':<19} {'before':<8} {o['pass']}/{o['replies']:<4} {pct(o['share']):>11}  "
                         f"{pct(o['unlisted']):>8}  {o['words']:>5.0f}")
            print(line)
    for split in ("dev", "holdout"):
        vs = [v for s, v in sm.items() if rubric(s).get("split") == split]
        if vs:
            print(f"{split}: {sum(v['pass'] for v in vs)}/{sum(v['replies'] for v in vs)} pass, "
                  f"mean unnecessary {pct(statistics.mean(v['share'] for v in vs))}, "
                  f"replies missing a required item {sum(sum(v['missing'].values()) for v in vs)}")


def cmd_report(a):
    if a.before:
        before = summary(load_run(a.before))
        print(f"after = {a.dir}, before = {a.before}")
        print_summary(summary(load_run(a.dir)), before)
    else:
        print_report(a.dir)


def cmd_run(a):
    out_dir = HERE / "runs" / time.strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True)
    system = bundle(a.rules_ref)
    for s in scenarios(a.scenario, a.split):
        task = (HERE / "scenarios" / f"{s}.md").read_text()
        for r in range(1, a.reps + 1):
            reply = claude(task, a.model, system=system)
            (out_dir / f"{s}-{r}.md").write_text(reply + "\n")
            for k in range(1, a.judge_reps + 1):
                (out_dir / f"{s}-{r}.j{k}.json").write_text(claude(judge_prompt(s, reply), a.judge_model))
            print(f"{s} #{r} judged", file=sys.stderr)
    print_report(out_dir)
    print(f"\nOutputs in {out_dir}")


def cmd_prepare(a):
    out = Path(a.dir); out.mkdir(parents=True, exist_ok=True)
    rules = bundle(a.rules_ref)
    for s in scenarios(a.scenario, a.split):
        (out / f"{s}.writer.txt").write_text(writer_prompt(s, rules))
    print(f"writer prompts in {out}; write {a.reps} independent replies per scenario to {out}/<scenario>-<rep>.md, "
          f"then run judge-prompts {out}")


def cmd_judge_prompts(a):
    out = Path(a.dir)
    n = 0
    for reply in sorted(out.glob("*.md")):
        m = re.fullmatch(r"(.+)-(\d+)", reply.stem)
        if m and (HERE / "rubrics" / f"{m[1]}.json").exists():
            (out / f"{reply.stem}.judge.txt").write_text(judge_prompt(m[1], reply.read_text()))
            n += 1
    print(f"{n} judge prompts in {out}; write {a.judge_reps} independent judgments of each to "
          f"{out}/<scenario>-<rep>.j<k>.json, then run report {out}")


def load_or_judge(a, scenario, name, rep, reply):
    if a.judgments:
        return parse_json((Path(a.judgments) / f"{scenario}-{name}-{rep}.json").read_text())
    return parse_json(claude(judge_prompt(scenario, reply), a.judge_model))


def cmd_prompts(a):
    out = Path(a.dir); out.mkdir(parents=True, exist_ok=True)
    for s in scenarios():
        for name in json.loads((HERE / "calibration" / s / "expected.json").read_text()):
            reply = (HERE / "calibration" / s / f"{name}.md").read_text()
            (out / f"{s}-{name}.prompt.md").write_text(judge_prompt(s, reply))
    print(f"judge prompts in {out}; write each judgment to {out}/<scenario>-<name>-<rep>.json")


def cmd_calibrate(a):
    ok = True
    for s in scenarios(a.scenario):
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
                  f"unnecessary {pct(min(shares))}-{pct(max(shares))} {'ok' if agree else 'MISMATCH'}")
            for r in results:
                for e in r["errors"]:
                    print(f"  judge error: {e}")
    print("\ncalibration", "agrees with expected.json" if ok else "has mismatches")
    sys.exit(0 if ok else 1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    bp = sub.add_parser("bundle"); bp.add_argument("--rules-ref")
    jp = sub.add_parser("judge-prompt"); jp.add_argument("scenario"); jp.add_argument("reply")
    sp = sub.add_parser("score"); sp.add_argument("scenario"); sp.add_argument("reply"); sp.add_argument("judgment")
    for name in ("run", "prepare"):
        rp = sub.add_parser(name)
        if name == "prepare":
            rp.add_argument("dir")
        rp.add_argument("--reps", type=int, default=3); rp.add_argument("--scenario")
        rp.add_argument("--split", choices=["dev", "holdout"])
        rp.add_argument("--rules-ref", help="git ref to read the rules from instead of the checkout")
        rp.add_argument("--judge-reps", type=int, default=3)
        rp.add_argument("--model", default="sonnet"); rp.add_argument("--judge-model", default="opus")
    jps = sub.add_parser("judge-prompts"); jps.add_argument("dir"); jps.add_argument("--judge-reps", type=int, default=3)
    rep = sub.add_parser("report"); rep.add_argument("dir"); rep.add_argument("before", nargs="?")
    cp = sub.add_parser("calibrate")
    cp.add_argument("--reps", type=int, default=3); cp.add_argument("--judge-model", default="opus")
    cp.add_argument("--judgments"); cp.add_argument("--scenario")
    pp = sub.add_parser("prompts"); pp.add_argument("dir")
    a = p.parse_args()
    if a.cmd == "bundle":
        print(bundle(a.rules_ref))
    elif a.cmd == "judge-prompt":
        print(judge_prompt(a.scenario, Path(a.reply).read_text()))
    elif a.cmd == "score":
        print(json.dumps(score(a.scenario, Path(a.reply).read_text(), json.loads(Path(a.judgment).read_text())),
                         ensure_ascii=False, indent=1))
    else:
        {"prompts": cmd_prompts, "run": cmd_run, "prepare": cmd_prepare, "judge-prompts": cmd_judge_prompts,
         "report": cmd_report, "calibrate": cmd_calibrate}[a.cmd](a)


if __name__ == "__main__":
    main()
