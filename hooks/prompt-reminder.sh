#!/usr/bin/env bash
# `/beto-mode` or `/beto-mode on` turns the hooks on for this session and injects the
# routing text; `/beto-mode off` turns them off. While on, every prompt gets a short
# reminder that beto-mode is active, and every N prompts a longer one. Set
# BETO_MODE_REMINDER_EVERY to change N (default 10), or 0 to silence both.
. "$(dirname "$0")/state.sh"
[ -n "$BASE" ] || exit 0

PROMPT="$(field prompt | sed 's/[[:space:]]*$//')"
case "$PROMPT" in
  /beto-mode | /beto-mode\ on | /beto-frega-skills:beto-mode | /beto-frega-skills:beto-mode\ on)
    mkdir -p "$(dirname "$FLAG")" 2>/dev/null
    : > "$FLAG" 2>/dev/null
    print_routing
    exit 0
    ;;
  /beto-mode\ off | /beto-frega-skills:beto-mode\ off)
    rm -f "$FLAG"
    exit 0
    ;;
esac
[ -f "$FLAG" ] || exit 0

EVERY="${BETO_MODE_REMINDER_EVERY:-10}"
case "$EVERY" in '' | *[!0-9]* | 0) exit 0 ;; esac
cat "$ROOT/hooks/beto-mode-turn.md"

COUNT="$(cat "$COUNTER" 2>/dev/null)"
case "$COUNT" in '' | *[!0-9]*) COUNT=0 ;; esac
COUNT=$((COUNT + 1))
printf '%s\n' "$COUNT" > "$COUNTER" 2>/dev/null || exit 0
[ $((COUNT % EVERY)) -eq 0 ] && { printf '\n'; cat "$ROOT/hooks/beto-mode-reminder.md"; }
exit 0
