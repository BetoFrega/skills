---
name: verify
description: Prove that work claimed done is done and works, with evidence the user can inspect. Use for "prove it", "show me it works", or "is it really done".
---

# Verify

Prove each claimed outcome by exercising the real artifact and showing the user the
evidence itself. Apply
[Evidence Before Claims](../beto-mode/principles/evidence-before-claims.md).

1. List the outcomes to prove: the ones the user names, otherwise every outcome
   claimed in this task, including "fixed", "works", "delivered", "merged", and
   "published". Ask which one only when the task has made no claim.
2. Exercise each outcome as its user would, on the revision and in the destination
   the claim names: run the command, call the API, drive the UI and capture
   screenshots, open the published link, fetch the remote branch. Reading code,
   passing tests, and your own earlier report do not show that a feature works; run
   tests only as extra evidence, or when the tests are the claim.
3. Report one line per outcome, verified, contradicted, or unproven, followed by its
   evidence: the exact command and its real output, attached screenshots or video,
   the link you opened and what it showed. For unproven, say why this session
   cannot exercise it and name the check that would settle it.

Leave the work as you found it: run what proves the claim, and skip fixes, irreversible
actions, and changes others can see. Report the fix or access a contradicted or
unproven outcome needs.

For local document delivery claims, apply
[local document delivery](../consolidate/references/local-document-delivery.md)
to verify the intended version against its actual destination.
