#!/usr/bin/env python3
"""Copies the cases to evals-beto-mode-on, with beto-mode turned on in each one.

An eval run sends one prompt, so the session cannot type `/beto-mode on` first. The copies
put the text that this command injects in the system prompt instead."""

import json
import shutil
from pathlib import Path

EVALS = Path(__file__).resolve().parent
ROUTING = EVALS.parent / "hooks" / "beto-mode-routing.md"
TARGET = EVALS.parent / "evals-beto-mode-on"

for old in TARGET.glob("*/prompt.md"):
    shutil.rmtree(old.parent)
for case in sorted(EVALS.glob("*/prompt.md")):
    copy = TARGET / case.parent.name
    shutil.copytree(case.parent, copy)
    routing = "# beto-frega-skills\n\n" + ROUTING.read_text()
    prompt = case.read_text().replace(
        "---\n", f"---\nappend_system_prompt: {json.dumps(routing)}\n", 1
    )
    (copy / "prompt.md").write_text(prompt)
(TARGET / ".gitignore").write_text("*\n")
print(TARGET.name)
