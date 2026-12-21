---
name: report-skill-lesson
description: Prepare an issue on an installed plugin's repository when one of its skills misled the agent or needs a change; publish only with the user's approval. Use instead of editing plugin skills in place.
---

# Report skill lesson

Use when a session shows that a skill from an installed plugin caused, allowed, or
failed to prevent a mistake, or the user asks to change such a skill. Plugin skills
are read-only per
[Encode Lessons in Structure](../beto-mode/principles/encode-lessons-in-structure.md);
this skill files the lesson where the maintainers work. Skills of the repository you
are working in are edited directly instead.

## Resolve the destination

Read the installed plugin's manifest (`.claude-plugin/plugin.json`,
`.codex-plugin/plugin.json`, or `.antigravity-plugin/plugin.json` in the plugin's
install directory) and take its
`repository`. Record the plugin name and installed `version`. Without a repository
field, name the gap and return the prepared issue for the user to file.

## Build the issue

Title: `<skill>: <observed problem in one line>`.

Body:

- **Skill and version:** plugin name, skill, installed version, agent (Claude or Codex).
- **What happened:** the skill instruction followed, quoted when useful, the resulting
  behavior, and what the user corrected, told as a generic case.
- **Expected:** the behavior the skill should have produced.
- **Proposed change:** the highest level from the Encode Lessons ladder that would
  prevent it, with the exact sentence or file to change when known. Label it a
  proposal.
- **Recurrence:** issues in the destination showing the same mistake, and whether it
  happened in other sessions, if any.

Keep one lesson per issue. Separate observation from inference per
[Separate Documented From Inferred](../beto-mode/principles/separate-documented-from-inferred.md).

## Keep the source out

The destination's readers are strangers to the source: the repository, account,
organization, people, and conversation the lesson came from. Published text stays in
notifications and edit history after a deletion, so no fact about the source leaves
the session, even when the source is public or belongs to the same owner as the plugin.

Apply this to everything sent to the destination: title, body, comments, proposed
sentences, attachments, and search queries. Paraphrase the user's correction in
English, describe the case by its technical shape ("a list endpoint that ran one query
per item"), and round measurements. Leave out session links.

Before showing the draft, trace each name, path, identifier, number, date, link,
quote, and domain detail in it to the plugin's own files or issues, or to the public
documentation or generic output of a third-party tool the lesson depends on. Replace
each one that traces only to the source with its generic form, then check that the
remaining details together do not identify the source. When the lesson cannot be
understood without a source fact, publish nothing and tell the user which fact it
needs.

## Check duplicates and publish

Search the destination's open issues for the skill name and generic symptom. On a match,
propose a comment with only the new evidence instead of a new issue.

Publishing is an external action. Show the destination and whether it is public, the
account that will appear as the author, the title, the complete body, and the source
details you replaced or left out. Keep that last list in the conversation. Publish
only with the user's explicit approval of that issue in the active task. Read
back the created issue or comment and return its link. Without access or a GitHub
tool, return the prepared issue ready to paste and say nothing was filed.
