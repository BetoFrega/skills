#!/usr/bin/env python3
"""Fails when a skill is user-invoked in Claude but not in Codex, or the reverse.

Claude reads `disable-model-invocation` in SKILL.md; Codex reads
`policy.allow_implicit_invocation` in agents/openai.yaml. Both default to letting the
agent choose the skill.
"""

import os
from pathlib import Path
import re
import sys

CLAUDE = re.compile(r"^disable-model-invocation:\s*true\s*$", re.M)
CODEX = re.compile(r"^\s+allow_implicit_invocation:\s*false\s*$", re.M)


def main():
    os.chdir(Path(__file__).resolve().parents[2])
    failed = False
    for skill in sorted(Path("skills").glob("*/SKILL.md")):
        frontmatter = skill.read_text().split("---\n", 2)[1]
        metadata = skill.parent / "agents/openai.yaml"
        claude = bool(CLAUDE.search(frontmatter))
        codex = metadata.is_file() and bool(CODEX.search(metadata.read_text()))
        if claude == codex:
            continue
        failed = True
        fix = (f"set allow_implicit_invocation: false in {metadata}" if claude
               else "set disable-model-invocation: true here")
        problem = (f"User-invoked only in {'Claude' if claude else 'Codex'}. To keep it "
                   f"user-invoked, {fix}; otherwise, remove the setting it has.")
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::error file={skill},line=1::{problem}")
        else:
            print(f"{skill}: {problem}")
    return failed


sys.exit(main())
