#!/usr/bin/env bash
# When beto-mode is on for this session, routes the session to beto-mode again after
# resume or compaction. `/beto-mode on` and `/beto-mode off` set that state (see
# prompt-reminder.sh). Personal rules live in the separate beto-frega-personal plugin.
. "$(dirname "$0")/state.sh"
[ -n "$BASE" ] && [ -f "$FLAG" ] || exit 0
print_routing
SOURCE="$(field source)"
if [ -f "$MEMORY" ] && { [ "$SOURCE" = compact ] || [ "$SOURCE" = resume ]; }; then
  printf 'The session was compacted or resumed. Read the session memory file now.\n'
fi
