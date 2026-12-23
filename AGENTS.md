## Git workflow

- Keep the primary checkout on `main` at all times. Work directly on its `main`
  branch or in a separate Git worktree; use other branches only in worktrees.
  Locate the primary checkout through `git worktree list --porcelain` (the first
  entry), including when working from another worktree.
- After every push or merge that updates remote `main`, fetch `origin` and
  synchronize `main` in the primary checkout with `git merge --ff-only origin/main`.
  Completion requires the primary checkout to remain on `main` and its `HEAD` to
  match the freshly fetched `origin/main`.
- Preserve uncommitted work and local commits. If they block synchronization,
  report the blocker and resolve it before declaring delivery complete; never
  force-reset the primary checkout to synchronize it.

## Language

Write all skill content in English, including frontmatter descriptions, headings,
instructions, and examples. Apply this rule when creating or editing skills in this
repository. Respond to the user in their preferred language.

## Global rule changes

For global additions, revisions, or removals, use [grilling](skills/grilling/SKILL.md),
reuse settled answers, and obtain approval. Update local global instructions and
[setup](skills/setup-beto-frega-skills/SKILL.md)'s maintained policy, installation,
and verification guidance. Setup must reproduce approved behavior on other computers,
including removals. Read back both destinations and verify configured agents' loading.
Report blocked destinations and Git delivery separately; local-only changes are incomplete.

## Markdown size

Keep each Markdown file that agents load (`skills/`, `agents/`, `hooks/`, `personal/`,
any `AGENTS.md`, `CONTEXT.md`) within 500 lines and 20,000 bytes, with lines up to 120
characters wide. `.github/scripts/check-md-size.py` enforces this.

## Checks

Every PR runs the jobs in `.github/workflows/lint.yml`: Markdown size, references
(links, `beto-frega-skills:<name>` mentions, the beto-mode Principles index), Python
tests, and `claude plugin validate --strict`. Before pushing, run the commands of the
jobs your change can break.

## Skill installation

Install repository skills only through the `beto-frega-skills` plugin in each agent;
do not create local copies or symlinks of repository skills. PRs never change a
`version` field: parallel PRs would all edit the same lines and conflict. After a
merge to `main`, `.github/workflows/release.yml` runs `.github/scripts/bump-version.sh`,
which bumps `beto-frega-skills` in `.claude-plugin/plugin.json`,
`.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`, and
`.antigravity-plugin/plugin.json` when the merge
changed what that plugin loads (`skills/`, `agents/`, `hooks/`, `hooks.json`,
`commands/`, or the manifests), and bumps `beto-frega-personal` in
`marketplace.json` and `personal/.antigravity-plugin/plugin.json` when it
changed `personal/`. Changes limited to `evaluations/`, `docs/`, README, or tests
keep the current version. The bump is minor, or patch when the PR carries the
`patch` label: add that label to PRs that fix behavior. A PR that needs a specific
version, such as a major release, may set it; the workflow then leaves it. `beto-frega-personal` has no
`.claude-plugin/plugin.json`: its marketplace entry (`strict: false`) is its Claude manifest, because the
claude.ai sync rejects a plugin whose root holds another `.claude-plugin/plugin.json`,
and `personal/` sits inside the root of `beto-frega-skills`. For Antigravity,
`personal/.antigravity-plugin/plugin.json` and `personal/rules/AGENTS.md` (a relative
symlink to `../global-rules.md`) make `personal/` an installable plugin. After synchronizing
delivered changes into the primary checkout, update the plugin in each configured
agent and verify that a fresh session loads the changed skill.

The same workflow publishes a GitHub Release `v<version>` for each new version. Its
notes list the titles of the PRs merged since the previous release, so give each PR
a title that says what changes for plugin users.

## Portable paths

Use repository-relative paths in maintained instructions and examples. Scripts must
discover the repository root from their own location or Git metadata rather than
hardcode a user's home, checkout name, or absolute checkout path. Resolve standard
user installation directories through the environment or `Path.home()`. Create
cross-directory symlinks with relative targets calculated from their actual locations.
