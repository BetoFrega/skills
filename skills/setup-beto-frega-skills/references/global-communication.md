# Global personal rules

When setup reconciles global rules, use this maintained policy. Reopen settled choices
only for requested revisions or new decisions required by existing instructions.
For additions, revisions, or removals, follow the
[global rule workflow](../../../AGENTS.md#global-rule-changes); update the
[canonical instruction block](#canonical-instruction-block), setup guidance, and
installed entries. Preserve unrelated instructions.

## Discover and reconcile

1. Inspect configured agents' actual global loading and resolve existing symlinks.
   Use environment/home directories: Codex home, `AGENTS.md` and overrides;
   Claude directory and `CLAUDE.md`. Verify other agents' mechanisms; report unsupported
   discovery rather than inventing entries.
2. Preserve managed blocks, unrelated rules, and agent-specific references.
   Reconcile approved changes in place without duplicates; retain equivalent policy.
   Remove superseded global paragraphs whose policy the canonical block or `beto-mode`
   principles now own. Keep project-specific instructions separate.
3. Claude receives the policy only from plugin `SessionStart` hooks: require
   `beto-frega-skills` and `beto-frega-personal` installed and enabled. Then retire
   the global `CLAUDE.md`:
   - Symlink (usually to Codex's `AGENTS.md`): record its target and remove only the
     link; never edit or delete the target.
   - Regular file: reconcile its unique instructions by scope, keep a copy, then
     delete it.
   If a fresh local session then lacks the policy, recreate the link or restore the
   copy and report the hook gap. Bring unresolved conflicts to the user.
4. Retain Codex's global `AGENTS.md` as the inline entry and install the block below
   once, because this repository ships no Codex hooks.
5. Route other agents through supported global symlinks, imports, or always-loaded
   references. For required inline copies, install this block and record reconciliation.

Include edits, reconciled content, backups, entries, and symlink targets in setup's
complete draft. Apply within approved scope; no repeat approval for approved drafts.

## Canonical instruction block

This reference owns installation. The policy text lives in two files, which the
plugin hooks inject into every Claude session:

- [`hooks/beto-mode-routing.md`](../../../hooks/beto-mode-routing.md), injected by
  `beto-frega-skills`;
- [`personal/global-rules.md`](../../../personal/global-rules.md), injected by
  `beto-frega-personal`.

For inline entries such as Codex's `AGENTS.md`, install both files' contents once, in
that order. Remove any `@bufferapp/cli` managed block (`!buffer context`) from global
entries.

## Verify

Read back all configured agents' global entries: every maintained rule, including
revisions/removals, must match approved behavior. Check preserved content, references,
that no global Claude `CLAUDE.md` remains unless restored after a reported hook gap, that both plugins are enabled, and overrides
hiding policy.
Check that the `beto-mode` pointer is present and that no global paragraph outside
the canonical block restates or contradicts the block. Verify native loading in fresh sessions where
available without pasting the policy into the prompt; report unsupported probes.
Distinguish filesystem verification, fresh-session loading, and reload in running
chats. Identical reruns must propose no edits. Report canonical source, configured entries, and discovery limits.
