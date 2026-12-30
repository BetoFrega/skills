#!/usr/bin/env bash
# Usage: bump-version.sh <before-sha> <after-sha> <minor|patch>
#
# Bumps the plugin versions in the working tree for the changes between
# <before-sha> and <after-sha>. Only paths the plugins load count:
# beto-frega-skills loads skills/, agents/, hooks/, commands/ and its
# manifests; beto-frega-personal loads personal/. A plugin whose version
# already changed in that range keeps it. Prints the new beto-frega-skills
# version when it was bumped.
set -euo pipefail

before=$1
after=$2
level=$3
root=$(git rev-parse --show-toplevel)
cd "$root"

next() {
  local major minor patch
  IFS=. read -r major minor patch <<<"$1"
  case "$level" in
    patch) echo "$major.$minor.$((patch + 1))" ;;
    minor) echo "$major.$((minor + 1)).0" ;;
    *) echo "unknown level: $level" >&2; exit 2 ;;
  esac
}

version_at() { # <sha> <file> <jq filter>
  git show "$1:$2" | jq -r "$3"
}

changed=$(git diff --name-only "$before" "$after")
market=.claude-plugin/marketplace.json
personal_entry='.plugins[] | select(.name == "beto-frega-personal") | .version'

# Edit the version line in place so the files keep their formatting.
set_version() { # <file> <version>
  sed -i -E "s/(\"version\": \")[^\"]*\"/\1$2\"/" "$1"
}

set_entry() { # <plugin name> <version>: the first version line after its name
  awk -v n="\"name\": \"$1\"" -v v="$2" '
    index($0, n) { found = 1 }
    found && /"version":/ { sub(/"version": "[^"]*"/, "\"version\": \"" v "\""); found = 0 }
    { print }' "$market" >"$market.tmp"
  mv "$market.tmp" "$market"
}

if grep -qE '^(skills|agents|hooks|commands|\.claude-plugin|\.codex-plugin|\.antigravity-plugin)/|^hooks\.json$' <<<"$changed" &&
  [ "$(version_at "$before" .claude-plugin/plugin.json .version)" = \
    "$(version_at "$after" .claude-plugin/plugin.json .version)" ]; then
  new=$(next "$(jq -r .version .claude-plugin/plugin.json)")
  set_version .claude-plugin/plugin.json "$new"
  set_version .codex-plugin/plugin.json "$new"
  set_version .antigravity-plugin/plugin.json "$new"
  set_entry beto-frega-skills "$new"
  echo "$new"
fi

if grep -q '^personal/' <<<"$changed" &&
  [ "$(version_at "$before" "$market" "$personal_entry")" = \
    "$(version_at "$after" "$market" "$personal_entry")" ]; then
  new_personal=$(next "$(jq -r "$personal_entry" "$market")")
  set_entry beto-frega-personal "$new_personal"
  set_version personal/.antigravity-plugin/plugin.json "$new_personal"
  set_version personal/.codex-plugin/plugin.json "$new_personal"
fi
