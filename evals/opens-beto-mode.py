#!/usr/bin/env python3
"""Writes the cases that show when an agent opens the beto-mode skill by itself.

Each case in evals/ becomes a request that should open it. The questions below should not.
A run stops after one turn, because an agent that opens the skill does it first. The agent
sees the name of the directory in its sandbox rules, so the name must not mention the skill.
Every third case is held out."""

import re
import shutil
from pathlib import Path

EVALS = Path(__file__).resolve().parent
TARGET = EVALS.parent / "evals-first-turn"
MAX_TURNS = 1
QUESTIONS = {
    "asks-a-status-code": "What does HTTP status 409 mean?",
    "asks-for-a-date": "How many days are there from January 15 to March 1, 2027?",
    "asks-for-a-one-liner": "In Python, how do I sort a list of dicts by the key age?",
    "asks-for-a-translation": 'Translate to Portuguese: "Your order has shipped."',
    "asks-what-a-flag-does": "What does the -p flag of mkdir do?",
    "says-thanks": "Thanks, that works!",
}
GRADER = """---
type: tool_used
tool: Skill
input_match: '"skill"\\s*:\\s*"(?:[\\w-]+:)?beto-mode"'
{limits}---
"""


def write_case(name, prompt, holdout, limits):
    case = TARGET / name
    (case / "graders").mkdir(parents=True, exist_ok=True)
    (case / "graders" / "beto-mode.md").write_text(GRADER.format(limits=limits))
    tag = "holdout" if holdout else "dev"
    (case / "prompt.md").write_text(
        f"---\ntags: [{tag}]\nmax_turns: {MAX_TURNS}\n"
        "allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]\n"
        f"---\n\n{prompt.strip()}\n"
    )


shutil.rmtree(TARGET, ignore_errors=True)
for number, source in enumerate(sorted(EVALS.glob("*/prompt.md")), start=1):
    name = source.parent.name
    prompt = re.split(r"^---$", source.read_text(), maxsplit=2, flags=re.MULTILINE)[2]
    write_case(name, prompt, number % 3 == 0, limits="")
    for file in ("case.yaml", "fixture.sh"):
        shutil.copy(source.parent / file, TARGET / name / file)
for number, (name, question) in enumerate(QUESTIONS.items(), start=1):
    write_case(name, question, number % 3 == 0, limits="min: 0\nmax: 0\n")
(TARGET / ".gitignore").write_text("*\n")
print(TARGET.name)
