# Naming Is Hard

Readers act on a name without opening what it names, and a name outlives the change
that coined it. Give each name the thought an interface deserves: unambiguous, clear,
and no longer than it needs to be.

This covers anything the work names: identifiers, files, folders, branches, skills,
commands, options, events, terms, tickets, and PR titles.

- **Reuse before coining.** Look for the existing term first: the `CONTEXT.md`
  glossary, sibling names, and the ecosystem's conventions. One concept keeps one
  name, and one name means one concept. Settle a new or disputed domain term through
  `domain-modeling`.
- **Choose the concept, then the words.** Name what the thing is or does for whoever
  uses it, not how it works or how it came to be (Feitelson's model: select concepts,
  choose words, construct the name). Leave out what the context already says, such
  as the module, type, or folder, and words that carry nothing (`data`, `info`,
  `manager`, `util`, `new`, `v2`). For identifiers, follow Clean Code's Meaningful
  Names rules.
- **Test against neighbours.** Write two or three candidates and read each where it
  will be seen: the call site, the directory listing, the skill list, the PR list.
  Drop a candidate a reader could mistake for a sibling or read two ways.
- **Keep it honest.** The name states everything the thing does, side effects
  included. When no short, honest name fits, the thing does too much: split it, as in
  Belshee's Naming as a Process.
- **Rename completely.** A rename reaches every use, string, doc, and comment in the
  same change.

**Scope.** Apply this to names the work adds or changes. Leave other names as they
are, per Keep It Lean, and mention a misleading one in the report.

**Check:** for each name the work adds or changes, a reader who sees only the name
can say what it holds or does and tell it apart from its neighbours.
