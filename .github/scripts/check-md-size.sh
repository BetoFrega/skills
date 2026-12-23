#!/usr/bin/env bash
# Fails when a Markdown file that agents load has more than 500 lines, the size
# Anthropic recommends for a SKILL.md body:
# https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
set -euo pipefail

limit=500
cd "$(git rev-parse --show-toplevel)"

failed=0
while IFS= read -r file; do
  if [ ! -f "$file" ] || [ -L "$file" ]; then
    continue
  fi
  lines=$(awk 'END { print NR }' "$file")
  if [ "$lines" -gt "$limit" ]; then
    message="$file has $lines lines; the limit is $limit. Cut text, or move what only some tasks need to a file in the skill's references/ and link it with when to read it."
    if [ -n "${GITHUB_ACTIONS:-}" ]; then
      echo "::error file=$file::$message"
    else
      echo "$message" >&2
    fi
    failed=1
  fi
done < <(git -c core.quotePath=false ls-files --cached --others --exclude-standard -- \
  'skills/*.md' 'agents/*.md' 'hooks/*.md' 'personal/*.md' ':(glob)**/AGENTS.md' CONTEXT.md)
exit "$failed"
