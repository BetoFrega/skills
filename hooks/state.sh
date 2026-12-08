# Sourced by the hook scripts. Reads the hook input (one JSON object on stdin) and
# sets the per-session paths: the session memory file, the beto-mode on flag, and
# the prompt counter. They sit next to the transcript, so they last as long as the
# session can be resumed.
ROOT="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
INPUT="$(cat 2>/dev/null)"
field() { printf '%s' "$INPUT" | sed -n "s/.*\"$1\"[[:space:]]*:[[:space:]]*\"\([^\"]*\)\".*/\1/p"; }
TRANSCRIPT="$(field transcript_path)"
SESSION="$(field session_id)"
if [ -n "$TRANSCRIPT" ]; then
  BASE="${TRANSCRIPT%.jsonl}"
  MEMORY="$BASE.memory.md"
elif [ -n "$SESSION" ]; then
  BASE="${HOME}/.claude/session-memory/${SESSION}"
  MEMORY="$BASE.md"
else
  BASE=""
fi
FLAG="$BASE.beto-mode-on"
COUNTER="$BASE.prompt-count"

# Prints the routing text and the session memory file path.
print_routing() {
  printf '# beto-frega-skills\n\n'
  cat "$ROOT/hooks/beto-mode-routing.md"
  printf '\nSession memory file: `%s`\n' "$MEMORY"
}
