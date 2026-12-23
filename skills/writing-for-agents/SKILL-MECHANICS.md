# Skill mechanics

Read this branch of [writing-for-agents](SKILL.md) for skill frontmatter,
invocation choices, splitting, and routers.

## Invocation

Keep required `name` and `description` frontmatter. Front-load trigger words in the
description: discovery surfaces may shorten it. Choose who starts the skill, and
configure the same choice for each agent:

- **Model-invoked:** the agent may select the skill independently. This is the default
  in both agents. Its description carries distinct trigger branches; explicit user
  invocation remains available.
- **User-invoked:** use requires explicit selection. Set `disable-model-invocation: true`
  in the `SKILL.md` frontmatter for Claude, and `policy.allow_implicit_invocation: false`
  in `agents/openai.yaml` for Codex. Keep a concise human-facing summary. Explicit
  `/skill` or `$skill` still works.

Keep a skill model-invoked when a router such as [beto-mode](../beto-mode/SKILL.md)
sends the agent to it. Reserve user invocation for a skill whose start is the user's
decision, such as one that merges.

Directly following a reference to a skill file is different from invoking that skill.
A user-invoked policy does not make its files unreadable to other skills. Claude drops
the description of a user-invoked skill from context; do not promise that for Codex.

See the documentation for [Claude](https://code.claude.com/docs/en/skills) and
[Codex](https://learn.chatgpt.com/docs/build-skills).

## Splitting by invocation

Split a model-invoked skill when a distinct leading word needs independent retrieval,
or independent selection by another workflow warrants it. The always-available
pointer costs attention; justify that reach. For sequence boundaries, use
[writing-for-agents](SKILL.md).

Shared reference can remain a plain file readable by any workflow; it need not become
another skill merely because several explicit workflows use it.

## Router skills

When explicit skills exceed what the user can remember, a router can list names and
selection conditions. Distinguish suggesting explicit invocation from reading referenced
files or invoking another skill; do not treat the router as bypassing implicit policy.
