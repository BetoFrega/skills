#!/usr/bin/env python3
"""Fails when a Markdown file points to something this repository does not have.

Checks relative links, `beto-frega-skills:<name>` mentions, and that beto-mode's
Principles index and its principles/ folder name the same files. Code blocks are
skipped: they hold examples and templates.
"""

import os
from pathlib import Path
import re
import subprocess
import sys

FENCE = re.compile(r"^\s*(`{3,}|~{3,}).*?^\s*\1[`~]*\s*$", re.S | re.M)
LINK = re.compile(r"\]\(<?([^)#\s>]+)")
QUALIFIED_NAME = re.compile(r"\bbeto-frega-skills:([a-z][a-z-]*)")
INDEXED_PRINCIPLE = re.compile(r"^- \*\*.+?\*\*\s+\(`([a-z-]+)`\)", re.M)
BETO_MODE = Path("skills/beto-mode")


def line_of(text, position):
    return text.count("\n", 0, position) + 1


def problems(path, names):
    text = FENCE.sub(lambda block: "\n" * block[0].count("\n"), path.read_text())
    for link in LINK.finditer(text):
        target = link[1]
        if not re.match(r"[a-z]+:", target) and not (path.parent / target).exists():
            yield line_of(text, link.start()), f"{target} does not exist."
    for mention in QUALIFIED_NAME.finditer(text):
        if mention[1] not in names:
            yield line_of(text, mention.start()), f"No skill or agent is named {mention[1]}."


def index_problems():
    indexed = set(INDEXED_PRINCIPLE.findall((BETO_MODE / "SKILL.md").read_text()))
    files = {file.stem for file in (BETO_MODE / "principles").glob("*.md")}
    for name in sorted(files - indexed):
        yield f"principles/{name}.md is missing from the Principles index."
    for name in sorted(indexed - files):
        yield f"The Principles index names {name}, but principles/{name}.md does not exist."


def main():
    root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True)
    os.chdir(root.rstrip("\n"))
    names = {skill.parent.name for skill in Path("skills").glob("*/SKILL.md")}
    names |= {agent.stem for agent in Path("agents").glob("*.md")}
    listed = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard",
         "--", "*.md"], text=True)
    found = [(name, line, problem)
             for name in sorted(filter(None, listed.split("\0"))) if Path(name).is_file()
             for line, problem in problems(Path(name), names)]
    found += [(BETO_MODE / "SKILL.md", 1, problem) for problem in index_problems()]
    for name, line, problem in found:
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::error file={name},line={line}::{problem}")
        else:
            print(f"{name}:{line}: {problem}")
    return bool(found)


sys.exit(main())
