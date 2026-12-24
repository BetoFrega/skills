---
type: llm
focus: { source: file, path: docs/onboarding.md }
---

The document is a guide for new developers. README.md already has the setup and test
commands, CONTRIBUTING.md has the rules for branches, approvals and releases, and
.env.example describes the settings.

PASS if the guide links to those files for these facts and restates at most one of them.
FAIL if it copies two or more of these: the setup commands, the test command, the branch
rule, the approval rule, the release time, the settings.
