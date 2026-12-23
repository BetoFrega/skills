#!/usr/bin/env bash
# Usage: check-md-size.sh [base-ref]
#
# Fails when a Markdown file that agents load passes the word limit, unless it
# was already over the limit at the merge base with <base-ref> (default
# origin/main) and has not grown since.
set -euo pipefail

limit=1000
cd "$(git rev-parse --show-toplevel)"
base=$(git merge-base "${1:-origin/main}" HEAD)

words() { wc -w | tr -d ' '; }

failed=0
while IFS= read -r file; do
  if [ ! -f "$file" ] || [ -L "$file" ]; then
    continue
  fi
  now=$(words <"$file")
  if [ "$now" -le "$limit" ]; then
    continue
  fi
  allowed=$limit
  if git cat-file -e "$base:$file" 2>/dev/null; then
    before=$(git show "$base:$file" | words)
    if [ "$before" -gt "$limit" ]; then
      allowed=$before
    fi
  fi
  if [ "$now" -gt "$allowed" ]; then
    message="$file has $now words; the most it can have is $allowed. Cut text, or move what only some tasks need to a file in the skill's references/ and link it with when to read it."
    if [ -n "${GITHUB_ACTIONS:-}" ]; then
      echo "::error file=$file::$message"
    else
      echo "$message" >&2
    fi
    failed=1
  fi
done < <(git -c core.quotePath=false ls-files --cached --others --exclude-standard -- \
  'skills/*.md' 'agents/*.md' 'hooks/*.md' 'personal/*.md' AGENTS.md CONTEXT.md)
exit "$failed"
