#!/usr/bin/env python3
"""Writes the cases that show when an agent opens the beto-mode skill by itself.

Each case in evals/ becomes a request that should open it, and so do the requests below that
have no project files. The questions below should not open it.
A run stops after one turn, because an agent that opens the skill does it first. The agent
sees the name of the directory in its sandbox rules, so the name must not mention the skill.
Tune the description on the `dev` cases, and check it on the ones in HELD_OUT."""

import re
import shutil
from pathlib import Path

EVALS = Path(__file__).resolve().parent
TARGET = EVALS.parent / "evals-first-turn"
MAX_TURNS = 1
HELD_OUT = {
    "asks-for-a-one-liner",
    "chooses-an-approach",
    "chosen-value-comes-with-its-range",
    "duplicates-that-change-apart",
    "guide-links-to-the-records",
    "new-mechanism-is-explained",
    "removal-leaves-nothing-behind",
    "says-thanks",
    "ticket-contradicts-its-reason",
}
REQUESTS = {
    "chooses-an-approach": "We need to email invoices to customers. Should we send them from a queue or a cron job?",
    "designs-a-data-model": "Design the data model for a small library that lends books.",
    "plans-a-migration": "Plan the migration of our nightly jobs from cron to a workflow engine.",
}
# An agent may open another skill first on these.
SKIPPED = {"tagline-beats-the-first-idea"}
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


def write_case(name, prompt, limits):
    case = TARGET / name
    (case / "graders").mkdir(parents=True, exist_ok=True)
    (case / "graders" / "beto-mode.md").write_text(GRADER.format(limits=limits))
    tag = "holdout" if name in HELD_OUT else "dev"
    (case / "prompt.md").write_text(
        f"---\ntags: [{tag}]\nmax_turns: {MAX_TURNS}\n"
        "allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash, Write, Edit]\n"
        f"---\n\n{prompt.strip()}\n"
    )


for old in TARGET.glob("*/prompt.md"):
    shutil.rmtree(old.parent)
for source in EVALS.glob("*/prompt.md"):
    name = source.parent.name
    if name in SKIPPED:
        continue
    prompt = re.split(r"^---$", source.read_text(), maxsplit=2, flags=re.MULTILINE)[2]
    write_case(name, prompt, limits="")
    for file in ("case.yaml", "fixture.sh"):
        shutil.copy(source.parent / file, TARGET / name / file)
for name, request in REQUESTS.items():
    write_case(name, request, limits="")
for name, question in QUESTIONS.items():
    write_case(name, question, limits="min: 0\nmax: 0\n")
(TARGET / ".gitignore").write_text("*\n")
print(TARGET.name)
