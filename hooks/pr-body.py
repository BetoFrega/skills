#!/usr/bin/env python3
"""PreToolUse hook: a PR opens, or leaves draft, with the evidence its files call for.

Runs only when the plugin's `check_pr_body` option is on. Reads the hook input on stdin
and denies the call in two cases:
- the PR changes UI files and its body neither shows nor links a visual, unless the
  body declares `No visual change:` or the PR is a draft that declares
  `Missing screenshots:`;
- the PR is not a draft and its body has no `Simplification:` line.
When it cannot read the PR's files, it lets the call through and tells Claude to check
the body itself.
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
    r"|(\]\(|https?://)[^)\s]+\.(png|jpe?g|gif|webp|mp4|webm|mov)\b"
    r"|https://claude\.ai/(\S*/)?artifacts?/\w|https://github\.com/user-attachments/",
    re.I,
)
HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
DETAILS = r"\W{0,2}:[^\w\n]*(\n\s*[-*+][ \t][^\w\n]*)?\w"
MISSING = re.compile("missing screenshots" + DETAILS, re.I)
NO_VISUAL_CHANGE = re.compile("no visual change" + DETAILS, re.I)
SIMPLIFICATION = re.compile(r"\bsimplification" + DETAILS, re.I)

UI_DENIAL = """This PR changes the UI ({files}) and its body {problem}. Load \
`beto-frega-skills:pr` and do one of these:
- Show or link before and after screenshots of each changed screen and state under \
Evidence. Screenshots you already captured count once the body has them.
- Keep the PR in draft with a `Missing screenshots:` line that names which are missing \
and what blocks them.
- If nothing on screen changes, add a `No visual change:` line with the reason.
For a PR that already exists, update its body first."""
SIMPLIFICATION_DENIAL = """This PR's body {problem}. Audit the whole diff, prose included, per \
Subtract Around What You Add, a principle in `beto-frega-skills:beto-mode`, then add a \
`Simplification:` line under Evidence with what the audit removed and which files it left \
as they are, with why. For a PR that already exists, update its body before marking it ready."""
UNRESOLVED_BODY = (
    "cannot be read before the call runs (write it to a file in an earlier call and pass that file)"
)

HEREDOC = re.compile(r"<<-?\s*([\"']?)(\w+)\1([^\n]*)\n(.*?)^\s*\2\b", re.S | re.M)
HEREDOC_MARK = re.compile("\x01(\\d+)\x01")
QUOTED_OR_COMMENT = re.compile(
    r"""'[^']*'|"(?:\\.|[^"\\])*"|\\.|(?:^|(?<=\s))#[^\n]*""", re.S | re.M
)
SUBSTITUTION_ONLY = re.compile(r"^\s*(\$\w+|\$\{[^}]*\}|\$\(.*\)|`.*`)\s*$", re.S)
BODY_FROM_ELSEWHERE = {
    "-f", "--fill", "--fill-first", "--fill-verbose", "-e", "--editor", "-w", "--web",
    "-T", "--template", "--recover",
}  # fmt: skip
PULL_PATH = re.compile(r"^/?repos/([^/]+/[^/]+)/pulls/(\d+)$")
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
    body: str | None  # None: the call takes it from somewhere this hook cannot read
    cwd: str
    commits_first: bool = False


class BodyEdit(NamedTuple):
    repo: str | None
    selector: str | None
    body: str | None


class Readying(NamedTuple):
    repo: str | None
    selector: str | None  # number or branch; None is the current branch's PR
    cwd: str
    edit: BodyEdit | None = None
    node_id: str | None = None


def run(args: list[str], cwd: str) -> str:
    try:
        done = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise Unreadable(f"`{args[0]}` failed: {error}") from error
    if done.returncode:
        raise Unreadable(f"`{' '.join(args[:3])}` failed: {done.stderr.strip()[:200]}")
    return done.stdout


# --- Reading the tool call ---------------------------------------------------


class Script:
    """A Bash command, read far enough to tell which PR calls it makes and what body
    each one sends. Nothing in it runs."""

    def __init__(self, source: str, cwd: str):
        self.cwd = cwd
        self.heredocs: list[str] = []
        self.variables: dict[str, str] = {}
        self.written_files: dict[str, str | None] = {}
        self.commits = False
        self.edits: list[BodyEdit] = []
        self.found: list[Creation | Readying | Unreadable] = []
        for command in self.split(source):
            self.follow(command)

    def split(self, source: str) -> list[list[str]]:
        def mark(match: re.Match) -> str:
            self.heredocs.append(match[4])
            return f" \x01{len(self.heredocs) - 1}\x01 {match[3]}"

        source = HEREDOC.sub(mark, source).replace("\\\n", " ")
        source = re.sub("\\$\\(\\s*cat\\s+(\x01\\d+\x01)\\s*\\)", r"\1", source)
        source = QUOTED_OR_COMMENT.sub(lambda m: "" if m[0].startswith("#") else m[0], source)
        lexer = shlex.shlex(source, posix=True, punctuation_chars=";&|()\n")
        lexer.whitespace = " \t\r"
        lexer.whitespace_split = True
        lexer.commenters = ""
        commands: list[list[str]] = [[]]
        for token in lexer:
            if token and set(token) <= set(";&|()\n"):
                commands.append([])
            else:
                commands[-1].append(token)
        return [command for command in commands if command]

    def follow(self, command: list[str]) -> None:
        if command[0] == "export":
            command = command[1:]
        while command and (assignment := re.match(r"^(\w+)=(.*)$", command[0], re.S)):
            self.variables[assignment[1]] = self.expand(assignment[2])
            command = command[1:]
        if not command:
            return
        name, args = os.path.basename(command[0]), command[1:]
        if name == "cd" and args:
            self.cwd = self.path(args[0])
        elif name == "git" and "commit" in args:
            self.commits = True
        elif name == "gh":
            try:
                self.follow_gh(args)
            except Unreadable as error:
                self.found.append(error)
        written = self.redirection(args, ">") or (args[-1] if name == "tee" and args else None)
        if written:
            self.written_files[self.path(written)] = (
                self.stdin(args) if name in ("cat", "tee") else None
            )

    def expand(self, text: str) -> str:
        text = re.sub(
            r"\$(\w+)|\$\{(\w+)\}",
            lambda m: self.variables.get(m[1] or m[2], os.environ.get(m[1] or m[2], m[0])),
            text,
        )
        text = re.sub(
            r"\$\((?:cat\s+|<\s*)[\"']?([^)\"']+?)[\"']?\s*\)",
            lambda m: self.file(m[1], []) or m[0],
            text,
        )
        return HEREDOC_MARK.sub(lambda m: self.heredocs[int(m[1])], text)

    def path(self, text: str) -> str:
        return os.path.normpath(os.path.join(self.cwd, os.path.expanduser(self.expand(text))))

    def redirection(self, args: list[str], sign: str) -> str | None:
        for index, arg in enumerate(args):
            if match := re.match(rf"^{sign}+(.*)$", arg, re.S):
                return match[1] or (args[index + 1] if index + 1 < len(args) else None)
        return None

    def stdin(self, args: list[str]) -> str | None:
        if source := self.redirection(args, "<"):
            return self.file(source, [])
        mark = next((m for a in args if (m := HEREDOC_MARK.fullmatch(a))), None)
        return self.heredocs[int(mark[1])] if mark else None

    def file(self, name: str, args: list[str]) -> str | None:
        """The text a command reads from `name`, or None when only running it would tell."""
        if name == "-":
            return self.stdin(args)
        path = self.path(name)
        if path in self.written_files:
            return self.written_files[path]
        try:
            with open(path, encoding="utf-8", errors="replace") as file:
                return file.read()
        except OSError:
            return None

    def text(self, value: str) -> str | None:
        expanded = self.expand(value)
        return None if SUBSTITUTION_ONLY.match(expanded) else expanded

    def follow_gh(self, args: list[str]) -> None:
        repo = named_repo(option(args, "-R", "--repo"))
        args = without_repo_option(args)
        if "--help" in args:
            return
        if args[:2] in (["pr", "create"], ["pr", "new"]) and "--dry-run" not in args:
            elsewhere = BODY_FROM_ELSEWHERE & {arg.split("=")[0] for arg in args}
            body = self.pr_body(args) if passes_body(args) else None if elsewhere else ""
            base, head = option(args, "-B", "--base"), option(args, "-H", "--head")
            self.create(repo, base, head, switched_on(args, "-d", "--draft"), body)
        elif args[:2] == ["pr", "edit"]:
            if passes_body(args):
                self.edit(*target_pr(repo, args[2:]), self.pr_body(args))
        elif args[:2] == ["pr", "ready"] and not switched_on(args, "--undo"):
            self.ready(*target_pr(repo, args[2:]))
        elif args[:1] == ["api"]:
            self.follow_api(args)

    def pr_body(self, args: list[str]) -> str | None:
        if (body := option(args, "-b", "--body")) is not None:
            return self.text(body)
        return self.file(option(args, "-F", "--body-file") or "-", args)

    def follow_api(self, args: list[str]) -> None:
        fields: dict = {}
        source = option(args, "--input")
        if source is not None:
            try:
                fields = json.loads(self.file(source, args) or "")
            except ValueError:
                fields = {"body": None}
        for flag, field in zip(args, args[1:]):
            name, _, value = field.partition("=")
            if flag in ("-F", "--field") and value.startswith("@"):
                fields[name] = self.file(value[1:], args)
            elif flag in ("-f", "-F", "--field", "--raw-field"):
                fields[name] = self.text(value)

        method = (option(args, "-X", "--method") or ("POST" if fields else "GET")).upper()
        for arg in args[1:]:
            path = self.expand(arg)
            if method == "POST" and (pulls := PULLS_PATH.match(path)):
                draft = fields.get("draft") in (True, "true")
                body = fields.get("body", "")
                self.create(
                    named_repo(pulls[1]), fields.get("base"), fields.get("head"), draft, body
                )
            elif method == "PATCH" and "body" in fields and (pull := PULL_PATH.match(path)):
                self.edit(named_repo(pull[1]), pull[2], fields["body"])
            elif ready := READY_PATH.match(path):
                self.ready(named_repo(ready[1]), ready[2])
        if "graphql" in args:
            self.follow_graphql(str(fields.get("query")), json.dumps(fields))

    def follow_graphql(self, query: str, fields: str) -> None:
        if "createPullRequest" in query:
            raise Unreadable("PRs created through GraphQL are not read")
        if "markPullRequestReadyForReview" in query:
            nodes = set(re.findall(r"\bPR_[\w-]+", fields))
            if len(nodes) != 1:
                raise Unreadable(f"the GraphQL call names {len(nodes)} PR ids instead of one")
            self.found.append(Readying(None, None, self.cwd, node_id=nodes.pop()))

    def create(self, repo, base, head, draft: bool, body: str | None) -> None:
        self.found.append(Creation(repo, base, head, draft, body, self.cwd, self.commits))

    def edit(self, repo: str | None, selector: str | None, body: str | None) -> None:
        self.edits.append(BodyEdit(repo or checkout_repo(self.cwd), selector, body))

    def ready(self, repo: str | None, selector: str | None) -> None:
        target = (repo or checkout_repo(self.cwd), selector)
        edit = next((e for e in reversed(self.edits) if (e.repo, e.selector) == target), None)
        self.found.append(Readying(repo, selector, self.cwd, edit))


def option(args: list[str], *names: str) -> str | None:
    for index, arg in enumerate(args):
        if arg in names and index + 1 < len(args):
            return args[index + 1]
        name, equals, value = arg.partition("=")
        if equals and name in names:
            return value
    return None


def switched_on(args: list[str], *names: str) -> bool:
    return any(arg.removesuffix("=true") in names for arg in args)


def passes_body(args: list[str]) -> bool:
    return option(args, "-b", "--body", "-F", "--body-file") is not None


def without_repo_option(args: list[str]) -> list[str]:
    kept, skip = [], False
    for arg in args:
        if not skip and arg not in ("-R", "--repo") and not arg.startswith("--repo="):
            kept.append(arg)
        skip = arg in ("-R", "--repo")
    return kept


def named_repo(repo: str | None) -> str | None:
    """`owner/name`, or None when the call leaves it to the checkout."""
    if repo is None or re.search(r"[{$]", repo):
        return None
    return "/".join(repo.split("/")[-2:])


def target_pr(repo: str | None, args: list[str]) -> tuple[str | None, str | None]:
    """The repository and PR a `gh pr` command names, first or after its flags."""
    named = [a for a in args[:1] if not re.match(r"-|\d?[<>]", a)]
    named += [a for a in args[-1:] if a.isdigit() or PR_URL.search(a)]
    if not named:
        return repo, None
    url = PR_URL.search(named[0])
    return (url[1], url[2]) if url else (repo, named[0])


def from_shell(source: str, cwd: str) -> list[Creation | Readying | Unreadable]:
    if not re.search(r"\bgh\b", source):
        return []
    try:
        return Script(source, cwd).found
    except ValueError as error:
        if re.search(r"\bgh\s+pr\s+(create|new|ready)\b", source):
            return [Unreadable(f"the command could not be parsed: {error}")]
        return []


def from_mcp(tool: str, args: dict, cwd: str) -> list[Creation | Readying | Unreadable]:
    repo = f"{args.get('owner')}/{args.get('repo')}"
    if tool.endswith("create_pull_request"):
        draft = bool(args.get("draft"))
        return [
            Creation(repo, args.get("base"), args.get("head"), draft, args.get("body") or "", cwd)
        ]
    if args.get("draft") is False:
        number = str(args.get("pullNumber"))
        edit = BodyEdit(repo, number, args["body"]) if args.get("body") is not None else None
        return [Readying(repo, number, cwd, edit)]
    return []


# --- Reading the PR ----------------------------------------------------------


def resolve_commit(names: list[str], cwd: str) -> str:
    for name in names:
        try:
            return run(["git", "rev-parse", "--verify", "--quiet", f"{name}^{{commit}}"], cwd).strip()
        except Unreadable:
            continue
    raise Unreadable(f"no local commit for {' or '.join(names)}")


def checkout_repo(cwd: str) -> str | None:
    try:
        remote = run(["git", "remote", "get-url", "origin"], cwd).strip()
    except Unreadable:
        return None
    return "/".join(re.split("[/:]", remote.removesuffix(".git"))[-2:])


def listed_files(git_args: list[str], cwd: str) -> list[str]:
    return run(["git", "-c", "core.quotepath=off", *git_args], cwd).splitlines()


def created_files(pr: Creation) -> list[str]:
    here = checkout_repo(pr.cwd)
    repo = pr.repo or here
    if repo is None:
        raise Unreadable(f"{pr.cwd} is not a checkout of the PR's repository")
    owner, _, branch = (pr.head or "").rpartition(":")
    from_fork = owner.lower() not in ("", repo.split("/")[0].lower())
    if from_fork or here is None or repo.lower() != here.lower():
        if not (pr.base and pr.head):
            raise Unreadable(f"the call names no base and head to compare in {repo}")
        compare = f"repos/{repo}/compare/{pr.base}...{pr.head}"
        return run(["gh", "api", compare, "--jq", ".files[].filename"], pr.cwd).splitlines()

    bases = [f"origin/{pr.base}", pr.base] if pr.base else ["origin/HEAD", "origin/main", "origin/master"]
    base = resolve_commit(bases, pr.cwd)
    head = resolve_commit([branch, f"origin/{branch}"] if branch else ["HEAD"], pr.cwd)
    if not pr.commits_first:
        return listed_files(["diff", "--name-only", f"{base}...{head}"], pr.cwd)
    fork_point = run(["git", "merge-base", base, head], pr.cwd).strip()
    root = run(["git", "rev-parse", "--show-toplevel"], pr.cwd).strip()
    return listed_files(["diff", "--name-only", fork_point], root) + listed_files(
        ["ls-files", "--others", "--exclude-standard"], root
    )


def existing_pr(pr: Readying) -> tuple[list[str], str | None]:
    """The files and body of a PR on GitHub. Uses REST because Claude Code cloud
    sessions refuse GraphQL, which `gh pr view` needs."""
    repo, number = pr.repo or "{owner}/{repo}", pr.selector
    if pr.node_id:
        node = f'{{node(id: "{pr.node_id}") {{... on PullRequest {{number repository {{nameWithOwner}}}}}}}}'
        fields = '.data.node | "\\(.repository.nameWithOwner) \\(.number)"'
        found = run(["gh", "api", "graphql", "-f", f"query={node}", "--jq", fields], pr.cwd)
        repo, _, number = found.strip().partition(" ")
    elif not (number or "").isdigit():
        branch = number or run(["git", "branch", "--show-current"], pr.cwd).strip()
        open_prs = f"repos/{repo}/pulls?state=open&per_page=100"
        query = f'[.[] | select(.head.ref == "{branch}") | .number][0] // empty'
        number = run(["gh", "api", open_prs, "--jq", query], pr.cwd).strip()
        if not number:
            raise Unreadable(f"no open PR found for branch {branch}")
    path = f"repos/{repo}/pulls/{number}"
    files = run(["gh", "api", f"{path}/files?per_page=100", "--paginate", "--jq", ".[].filename"], pr.cwd)
    body = pr.edit.body if pr.edit else run(["gh", "api", path, "--jq", '.body // ""'], pr.cwd)
    return files.splitlines(), body


# --- Deciding ----------------------------------------------------------------


def visual_problem(body: str | None, draft: bool) -> str | None:
    if body is None:
        return UNRESOLVED_BODY
    if NO_VISUAL_CHANGE.search(body):
        return None
    if MISSING.search(body):
        return None if draft else "still has a `Missing screenshots:` line"
    return None if VISUAL.search(body) else "neither shows nor links screenshots"


def simplification_problem(body: str | None, draft: bool) -> str | None:
    if draft:
        return None
    if body is None:
        return UNRESOLVED_BODY
    return None if SIMPLIFICATION.search(body) else "does not report a simplification pass"


def denial(pr: Creation | Readying) -> str | None:
    if isinstance(pr, Creation):
        files, body, draft = None, pr.body, pr.draft
    else:
        files, body = existing_pr(pr)
        draft = False
    body = body and HTML_COMMENT.sub("", body)  # GitHub hides comments from reviewers
    denials = []
    if problem := visual_problem(body, draft):
        files = created_files(pr) if files is None else files
        ui_files = [f for f in files if UI_FILE.search(f) and not NOT_SHIPPED_UI.search(f)]
        if ui_files:
            named = ", ".join(ui_files[:3])
            named += f" and {len(ui_files) - 3} more" if len(ui_files) > 3 else ""
            denials.append(UI_DENIAL.format(files=named, problem=problem))
    if problem := simplification_problem(body, draft):
        denials.append(SIMPLIFICATION_DENIAL.format(problem=problem))
    return "\n\n".join(denials) or None


def respond(**fields: str) -> None:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", **fields}}))


def main() -> None:
    if os.environ.get("CLAUDE_PLUGIN_OPTION_CHECK_PR_BODY") != "true":
        return
    call = json.load(sys.stdin)
    tool, args, cwd = call["tool_name"], call["tool_input"], call["cwd"]
    prs = from_shell(args["command"], cwd) if tool == "Bash" else from_mcp(tool, args, cwd)
    unreadable = []
    for pr in prs:
        if isinstance(pr, Unreadable):
            unreadable.append(str(pr))
            continue
        try:
            reason = denial(pr)
        except Unreadable as error:
            unreadable.append(str(error))
            continue
        if reason:
            respond(permissionDecision="deny", permissionDecisionReason=reason)
            return
    if unreadable:
        respond(
            additionalContext=f"The PR body check did not run ({'; '.join(unreadable)}). If this "
            "PR changes the UI, confirm that its body shows or links before and after screenshots. "
            "If it is not a draft, confirm that its body has a `Simplification:` line."
        )


if __name__ == "__main__":
    main()
