#!/usr/bin/env python3
"""PreToolUse hook: a PR that changes UI files opens, or leaves draft, with screenshots.

Reads the hook input on stdin. Denies the call when the PR changes UI files and its
body neither shows nor links a visual, unless the body declares `No visual change:`
or the PR is a draft that declares `Missing screenshots:`. When it cannot read the
PR's files, it lets the call through and tells Claude to check the body itself.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import subprocess
import sys
from typing import NamedTuple

UI_FILE = re.compile(
    r"\.(tsx|jsx|vue|svelte|astro|css|scss|sass|less|styl|html?|erb|haml|slim|ejs|hbs"
    r"|liquid|cshtml|xib|storyboard)$",
    re.I,
)
NOT_SHIPPED_UI = re.compile(r"(^|/)(tests?|__tests__|__mocks__|e2e)/|\.(test|spec|stories)\.", re.I)
VISUAL = re.compile(
    r"!\[[^\]]*\]\([^)\s]+|<(img|video)\b"
    r"|https://claude\.ai/(\S*/)?artifacts?/\w|https://github\.com/user-attachments/",
    re.I,
)
MISSING = re.compile(r"missing screenshots\W{0,2}:", re.I)
NO_VISUAL_CHANGE = re.compile(r"no visual change\W{0,2}:[^\w\n]*\w", re.I)

DENIAL = """This PR changes the UI ({files}) and its body {problem}. Load \
`beto-frega-skills:pr` and do one of these:
- Show or link before and after screenshots of each changed screen and state under \
Evidence. Screenshots you already captured count once the body has them.
- Keep the PR in draft with a `Missing screenshots:` line that names which are missing \
and what blocks them.
- If nothing on screen changes, add a `No visual change:` line with the reason.
The check reads the body from this call or the file it passes; for a PR that already \
exists, update its body first."""

BODY_FILE = re.compile(
    r"(?:--body-file[= ]|-F\s|--field[= ]|--input[= ]|\bcat\s|\$\(<)"
    r"\s*[\"']?(?:body=@)?([^\s\"')]+)"
)
HEREDOC = re.compile(r"<<-?\s*([\"']?)(\w+)\1([^\n]*)\n.*?^\s*\2\b", re.S | re.M)
QUOTED_OR_COMMENT = re.compile(
    r"""'[^']*'|"(?:\\.|[^"\\])*"|\\.|(?:^|(?<=\s))#[^\n]*""", re.S | re.M
)
PULLS_PATH = re.compile(r"^/?repos/([^/]+/[^/]+)/pulls$")
READY_PATH = re.compile(r"^/?repos/([^/]+/[^/]+)/pulls/(\d+)/ccr/ready_for_review$")
PR_URL = re.compile(r"github\.com/([^/]+/[^/]+)/pull/(\d+)")


class Unreadable(Exception):
    """The PR's files or body cannot be read from here."""


class Creation(NamedTuple):
    repo: str | None
    base: str | None
    head: str | None
    draft: bool
    body: str
    cwd: str
    commits_first: bool = False


class Readying(NamedTuple):
    repo: str | None
    selector: str | None
    new_body: str | None
    cwd: str


def run(args: list[str], cwd: str) -> str:
    try:
        done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise Unreadable(f"`{args[0]}` failed: {error}") from error
    if done.returncode:
        raise Unreadable(f"`{' '.join(args[:3])}` failed: {done.stderr.strip()[:200]}")
    return done.stdout


# --- Reading the tool call ---------------------------------------------------


def shell_commands(script: str) -> list[list[str]]:
    script = HEREDOC.sub(r"\3", script).replace("\\\n", " ")
    script = QUOTED_OR_COMMENT.sub(lambda m: "" if m[0].startswith("#") else m[0], script)
    lexer = shlex.shlex(script, posix=True, punctuation_chars=";&|()\n")
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    lexer.commenters = ""
    commands: list[list[str]] = [[]]
    for token in lexer:
        if set(token) <= set(";&|()\n"):
            commands.append([])
        elif commands[-1] or not re.match(r"^\w+=", token):
            commands[-1].append(token)
    return [command for command in commands if command]


def option(args: list[str], *names: str) -> str | None:
    for index, arg in enumerate(args):
        if arg in names and index + 1 < len(args):
            return args[index + 1]
        name, equals, value = arg.partition("=")
        if equals and name in names:
            return value
    return None


def api_field(args: list[str], name: str) -> str | None:
    return next((a[len(name) + 1 :] for a in args if a.startswith(name + "=")), None)


def text_with_body_files(script: str, cwd: str) -> str:
    """The script plus every file it passes as a body: inline text and heredocs are
    already in the script."""
    texts = [script]
    for path in BODY_FILE.findall(script):
        full_path = os.path.join(cwd, os.path.expanduser(os.path.expandvars(path)))
        if os.path.isfile(full_path):
            with open(full_path, encoding="utf-8", errors="replace") as file:
                texts.append(file.read())
    return "\n".join(texts)


def literal_repo(repo: str | None) -> str | None:
    return None if repo is None or re.search(r"[{$]", repo) else repo


def ready_selector(args: list[str]) -> str | None:
    takes_value = ("-R", "--repo")
    for index, arg in enumerate(args):
        if ">" in arg:
            return None
        if not arg.startswith("-") and (index == 0 or args[index - 1] not in takes_value):
            return arg
    return None


def from_shell(script: str, cwd: str) -> list[Creation | Readying]:
    if not re.search(r"\bgh\b", script):
        return []
    try:
        commands = shell_commands(script)
    except ValueError as error:
        if re.search(r"\bgh\s+pr\s+(create|new|ready)\b", script):
            raise Unreadable(f"the command could not be parsed: {error}") from error
        return []

    found: list[Creation | Readying] = []
    edits_body = commits = False
    for command in commands:
        args = command[1:]
        if command[0] == "cd" and args:
            cwd = os.path.join(cwd, os.path.expanduser(os.path.expandvars(args[0])))
        commits = commits or (command[0] == "git" and "commit" in args)
        if os.path.basename(command[0]) != "gh":
            continue
        text = text_with_body_files(script, cwd)

        if args[:2] in (["pr", "create"], ["pr", "new"]):
            found.append(
                Creation(
                    repo=literal_repo(option(args, "-R", "--repo")),
                    base=option(args, "-B", "--base"),
                    head=option(args, "-H", "--head"),
                    draft="--draft" in args or "-d" in args,
                    body=text,
                    cwd=cwd,
                    commits_first=commits,
                )
            )
        elif args[:2] == ["pr", "edit"]:
            edits_body = True
        elif args[:2] == ["pr", "ready"] and "--undo" not in args:
            found.append(
                Readying(
                    repo=literal_repo(option(args, "-R", "--repo")),
                    selector=ready_selector(args[2:]),
                    new_body=text if edits_body else None,
                    cwd=cwd,
                )
            )
        elif args[:1] == ["api"]:
            method = (option(args, "-X", "--method") or "").upper()
            sends = any(
                a.split("=")[0] in ("-f", "-F", "--field", "--raw-field", "--input") for a in args
            )
            if any(re.match(r"^/?repos/[^/]+/[^/]+/pulls/\d+$", a) for a in args) and sends:
                edits_body = True
            if "graphql" in args and "markPullRequestReadyForReview" in text:
                found.append(Readying(None, None, text if edits_body else None, cwd))
            for arg in args:
                if (created := PULLS_PATH.match(arg)) and (method == "POST" or not method and sends):
                    found.append(
                        Creation(
                            repo=literal_repo(created[1]),
                            base=api_field(args, "base") or json_value(text, "base"),
                            head=api_field(args, "head") or json_value(text, "head"),
                            draft=api_field(args, "draft") == "true"
                            or bool(re.search(r'"draft"\s*:\s*true', text)),
                            body=text,
                            cwd=cwd,
                            commits_first=commits,
                        )
                    )
                elif readied := READY_PATH.match(arg):
                    found.append(
                        Readying(
                            literal_repo(readied[1]), readied[2], text if edits_body else None, cwd
                        )
                    )
    return found


def json_value(text: str, key: str) -> str | None:
    match = re.search(rf'"{key}"\s*:\s*"([^"]+)"', text)
    return match and match[1]


def from_mcp(tool: str, args: dict, cwd: str) -> list[Creation | Readying]:
    repo = f"{args.get('owner')}/{args.get('repo')}"
    if tool.endswith("create_pull_request"):
        draft = bool(args.get("draft"))
        return [
            Creation(repo, args.get("base"), args.get("head"), draft, args.get("body") or "", cwd)
        ]
    if args.get("draft") is False:
        return [Readying(repo, str(args.get("pullNumber")), args.get("body"), cwd)]
    return []


# --- Reading the PR ----------------------------------------------------------


def resolve_commit(names: list[str], cwd: str) -> str:
    for name in names:
        try:
            return run(["git", "rev-parse", "--verify", "--quiet", f"{name}^{{commit}}"], cwd).strip()
        except Unreadable:
            continue
    raise Unreadable(f"no local commit for {' or '.join(names)}")


def is_checkout_of(repo: str | None, cwd: str) -> bool:
    try:
        remote = run(["git", "remote", "get-url", "origin"], cwd).strip()
    except Unreadable:
        return False
    return repo is None or remote.lower().removesuffix(".git").endswith(repo.lower())


def listed_files(git_args: list[str], cwd: str) -> list[str]:
    return run(["git", "-c", "core.quotepath=off", *git_args], cwd).splitlines()


def created_files(pr: Creation) -> list[str]:
    if not is_checkout_of(pr.repo, pr.cwd):
        if not (pr.repo and pr.base and pr.head):
            raise Unreadable(f"{pr.cwd} is not a checkout of the PR's repository")
        compared = run(
            ["gh", "api", f"repos/{pr.repo}/compare/{pr.base}...{pr.head}", "--jq", ".files[].filename"],
            pr.cwd,
        )
        return compared.splitlines()

    bases = [f"origin/{pr.base}", pr.base] if pr.base else ["origin/HEAD", "origin/main", "origin/master"]
    base = resolve_commit(bases, pr.cwd)
    branch = pr.head.split(":")[-1] if pr.head else None
    head = resolve_commit([branch, f"origin/{branch}"] if branch else ["HEAD"], pr.cwd)
    if not pr.commits_first:
        return listed_files(["diff", "--name-only", f"{base}...{head}"], pr.cwd)
    fork_point = run(["git", "merge-base", base, head], pr.cwd).strip()
    root = run(["git", "rev-parse", "--show-toplevel"], pr.cwd).strip()
    return listed_files(["diff", "--name-only", fork_point], root) + listed_files(
        ["ls-files", "--others", "--exclude-standard"], root
    )


def existing_pr(pr: Readying) -> tuple[list[str], str]:
    """The files and body of a PR on GitHub. Uses REST because Claude Code cloud
    sessions refuse GraphQL, which `gh pr view` needs."""
    repo = pr.repo or "{owner}/{repo}"
    selector = pr.selector or run(["git", "branch", "--show-current"], pr.cwd).strip()
    if url := PR_URL.search(selector):
        repo, number = url.groups()
    elif selector.isdigit():
        number = selector
    else:
        open_prs = f"repos/{repo}/pulls?state=open&per_page=100"
        query = f'[.[] | select(.head.ref == "{selector}") | .number][0] // empty'
        number = run(["gh", "api", open_prs, "--jq", query], pr.cwd).strip()
        if not number:
            raise Unreadable(f"no open PR found for branch {selector}")
    path = f"repos/{repo}/pulls/{number}"
    files = run(["gh", "api", f"{path}/files?per_page=100", "--paginate", "--jq", ".[].filename"], pr.cwd)
    body = pr.new_body
    if body is None:
        body = run(["gh", "api", path, "--jq", '.body // ""'], pr.cwd)
    return files.splitlines(), body


# --- Deciding ----------------------------------------------------------------


def body_problem(body: str, draft: bool) -> str | None:
    if NO_VISUAL_CHANGE.search(body):
        return None
    if MISSING.search(body):
        return None if draft else "still has a `Missing screenshots:` line"
    return None if VISUAL.search(body) else "neither shows nor links screenshots"


def denial(pr: Creation | Readying) -> str | None:
    if isinstance(pr, Creation):
        problem = body_problem(pr.body, pr.draft)
        if problem is None:
            return None
        files = created_files(pr)
    else:
        files, body = existing_pr(pr)
        problem = body_problem(body, draft=False)
    ui_files = [f for f in files if UI_FILE.search(f) and not NOT_SHIPPED_UI.search(f)]
    if problem is None or not ui_files:
        return None
    named = ", ".join(ui_files[:3]) + (f" and {len(ui_files) - 3} more" if len(ui_files) > 3 else "")
    return DENIAL.format(files=named, problem=problem)


def respond(**fields: str) -> None:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", **fields}}))


def main() -> None:
    call = json.load(sys.stdin)
    tool, args, cwd = call["tool_name"], call["tool_input"], call["cwd"]
    try:
        prs = from_shell(args["command"], cwd) if tool == "Bash" else from_mcp(tool, args, cwd)
        for pr in prs:
            if reason := denial(pr):
                respond(permissionDecision="deny", permissionDecisionReason=reason)
                return
    except Unreadable as error:
        respond(
            additionalContext=f"The PR screenshots check did not run ({error}). If this PR "
            "changes the UI, confirm that its body shows or links before and after screenshots."
        )


if __name__ == "__main__":
    main()
