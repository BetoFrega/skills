#!/usr/bin/env python3
"""Fails when a Markdown file that agents load is too long, too big, or too wide.

MAX_LINES is the size Anthropic recommends for a SKILL.md body:
https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
MAX_BYTES is about 5,000 tokens at 4 bytes each.
MAX_WIDTH skips frontmatter, tables, code blocks, and an unbreakable end of line
such as a URL, because wrapping would break them.
"""

import os
from pathlib import Path
import re
import subprocess
import sys

MAX_LINES = 500
MAX_BYTES = 20_000
MAX_WIDTH = 120

LOADED = ["skills/*.md", "agents/*.md", "hooks/*.md", "personal/*.md",
          ":(glob)**/AGENTS.md", "CONTEXT.md"]
SPLIT = ("Cut text, or move what only some tasks need to a file in the skill's "
         "references/ and link it with when to read it.")


def wide_lines(lines):
    frontmatter = bool(lines) and lines[0] == "---"
    fence = None
    for number, line in enumerate(lines, 1):
        if frontmatter:
            frontmatter = number == 1 or line != "---"
            continue
        marker = re.match(r"\s*(`{3,}|~{3,})", line)
        if fence:
            if marker and marker[1].startswith(fence) and line.strip() == marker[1]:
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue
        if line.lstrip().startswith("|"):
            continue
        if len(line) > MAX_WIDTH and re.search(r"\s", line[MAX_WIDTH:]):
            yield number, len(line)


def problems(path):
    data = path.read_bytes()
    lines = data.decode().splitlines()
    if len(lines) > MAX_LINES:
        yield 1, f"{len(lines)} lines; the limit is {MAX_LINES}. {SPLIT}"
    if len(data) > MAX_BYTES:
        yield 1, f"{len(data)} bytes; the limit is {MAX_BYTES}. {SPLIT}"
    for number, width in wide_lines(lines):
        yield number, f"{width} characters wide; the limit is {MAX_WIDTH}. Wrap the line."


def main():
    root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True)
    os.chdir(root.rstrip("\n"))
    listed = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard",
         "--", *LOADED], text=True)
    failed = False
    for name in sorted(set(filter(None, listed.split("\0")))):
        path = Path(name)
        if path.is_symlink() or not path.is_file():
            continue
        for number, problem in problems(path):
            failed = True
            if os.environ.get("GITHUB_ACTIONS"):
                print(f"::error file={name},line={number}::{problem}")
            else:
                print(f"{name}:{number}: {problem}")
    return failed


sys.exit(main())
