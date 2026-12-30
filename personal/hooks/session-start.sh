#!/usr/bin/env bash
# Injects Beto's global rules into every Claude and Codex session, so neither needs a
# copy in its global CLAUDE.md or AGENTS.md.
ROOT="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
cat "$ROOT/global-rules.md"
