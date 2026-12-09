#!/usr/bin/env bash
# `/beto-mode` or `/beto-mode on` turns the hooks on for this session and injects the
# routing text; `/beto-mode off` turns them off.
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
exit 0
