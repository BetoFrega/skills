"""Runs hooks/pr-body.py as Claude Code does: hook input on stdin, in a real
git checkout, with a stub `gh` that answers from a table of REST paths."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HOOK = Path(__file__).resolve().parents[1] / "pr-body.py"
SIMPLIFIED = "Simplification: nothing to remove, one line changed"
ARTIFACT = f"[screens](https://claude.ai/artifact/E72SJgEAxZLW) {SIMPLIFIED}"
STUB_GH = """#!{python}
import json, os, sys
answers = json.load(open(os.environ["GH_ANSWERS"]))
if sys.argv[2] not in answers:
    sys.exit("not found: " + sys.argv[2])
print(answers[sys.argv[2]])
"""


class PrBody(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.repo = self.root / "shop"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("remote", "add", "origin", "https://github.com/acme/shop.git")
        self.change("README.md")
        self.git("update-ref", "refs/remotes/origin/main", "main")
        self.git("checkout", "-q", "-b", "feature")
        stub = self.root / "bin" / "gh"
        stub.parent.mkdir()
        stub.write_text(STUB_GH.format(python=sys.executable))
        stub.chmod(0o755)
        self.answers = {}

    def git(self, *args):
        identity = ["-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", *identity, *args], cwd=self.repo, check=True)

    def change(self, path, commit=True):
        file = self.repo / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text("changed\n")
        if commit:
            self.git("add", "-A")
            self.git("commit", "-qm", f"change {path}")

    def call(self, tool, tool_input, cwd=None, option="true"):
        table = self.root / "answers.json"
        table.write_text(json.dumps(self.answers))
        done = subprocess.run(
            [sys.executable, str(HOOK)],
            input=json.dumps(
                {"tool_name": tool, "tool_input": tool_input, "cwd": str(cwd or self.repo)}
            ),
            capture_output=True,
            text=True,
            env={
                **os.environ,
                "PATH": f"{self.root / 'bin'}:{os.environ['PATH']}",
                "GH_ANSWERS": str(table),
                "CLAUDE_PLUGIN_OPTION_CHECK_PR_BODY": option,
            },
        )
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        return json.loads(done.stdout)["hookSpecificOutput"] if done.stdout else None

    def bash(self, command, cwd=None):
        return self.call("Bash", {"command": command}, cwd)

    def assertDenied(self, output, *fragments):
        self.assertEqual((output or {}).get("permissionDecision"), "deny", output)
        for fragment in fragments:
            self.assertIn(fragment, output["permissionDecisionReason"])

    def test_does_nothing_unless_the_plugin_option_is_on(self):
        self.change("src/Cart.tsx")
        create = {"command": "gh pr create --title Cart --body Cart"}
        self.assertDenied(self.call("Bash", create))
        for off in ("", "false"):
            self.assertIsNone(self.call("Bash", create, option=off))

    def test_ui_pr_needs_a_visual_in_its_body(self):
        self.change("src/Cart.tsx")
        create = "gh pr create --title Cart --body '## Evidence\nChecked in the browser. {}\n" + f"{SIMPLIFIED}'"
        self.assertDenied(
            self.bash(create.format("")), "src/Cart.tsx", "neither shows nor links screenshots"
        )
        self.assertIsNone(self.bash(create.format(ARTIFACT)))
        self.assertIsNone(self.bash(create.format("![after](./after.png)")))
        self.assertIsNone(self.bash(create.format("[after](https://cdn.acme.org/after.png)")))

    def test_missing_screenshots_line_only_holds_for_a_draft(self):
        self.change("src/Cart.tsx")
        create = "gh pr create --title Cart --body 'Missing screenshots: empty cart, no seed' "
        self.assertIsNone(self.bash(create + "--draft"))
        self.assertDenied(self.bash(create), "still has a `Missing screenshots:` line")
        self.assertDenied(self.bash("gh pr create --draft --title Cart --body Cart"))
        label = "gh pr create --draft --title Cart --body '**Missing screenshots:**\n{}'"
        self.assertIsNone(self.bash(label.format("\n- empty cart: no seed")))
        self.assertDenied(self.bash(label.format("-\n## Merge Danger")))

    def test_no_visual_change_needs_a_reason(self):
        self.change("src/Cart.tsx")
        create = "gh pr create --title Cart --body '**No visual change:**{}\n" + f"{SIMPLIFIED}'"
        self.assertIsNone(self.bash(create.format(" renames a prop")))
        self.assertDenied(self.bash(create.format("\n\n## Merge Danger")))

    def test_pr_without_shipped_ui_files_passes(self):
        self.change("src/cart.ts")
        self.change("src/Cart.test.tsx")
        self.assertIsNone(self.bash(f"gh pr create --title Cart --body '{SIMPLIFIED}'"))

    def test_ready_pr_needs_a_simplification_line(self):
        self.change("skills/cart/SKILL.md")
        create = "gh pr create --title Cart --body '## Evidence\n{}\n\n## Merge Danger' "
        self.assertDenied(
            self.bash(create.format("Tests pass.")), "does not report a simplification"
        )
        self.assertDenied(self.bash(create.format("- **Simplification:**")))
        self.assertIsNone(self.bash(create.format("- **Simplification:** inlined two helpers")))
        for draft in ("--draft", "-d", "--draft=true"):
            self.assertIsNone(self.bash(create.format("Tests pass.") + draft))
        self.assertDenied(self.bash(create.format("Tests pass.") + "--draft=false"))
        self.answers = {
            "repos/{owner}/{repo}/pulls/7/files?per_page=100": "skills/cart/SKILL.md",
            "repos/{owner}/{repo}/pulls/7": "Tests pass.",
        }
        self.assertDenied(self.bash("gh pr ready 7"), "does not report a simplification")
        self.answers["repos/{owner}/{repo}/pulls/7"] = SIMPLIFIED
        self.assertIsNone(self.bash("gh pr ready 7"))

    def test_text_in_an_html_comment_does_not_count(self):
        self.change("src/Cart.tsx")
        self.assertDenied(
            self.bash(f"gh pr create --title Cart --body '<!-- {ARTIFACT}\n-->\nTests pass.'"),
            "neither shows nor links screenshots",
            "does not report a simplification",
        )
        self.assertIsNone(self.bash(f"gh pr create --title Cart --body '<!-- hint -->{ARTIFACT}'"))

    def test_one_denial_names_every_missing_part(self):
        self.change("src/Cart.tsx")
        self.assertDenied(
            self.bash("gh pr create --title Cart --body Cart"),
            "neither shows nor links screenshots",
            "does not report a simplification",
        )

    def test_only_the_submitted_body_counts(self):
        self.change("src/Cart.tsx")
        self.assertDenied(self.bash(f"gh pr create --title '{ARTIFACT}' --body Cart # {ARTIFACT}"))
        self.assertDenied(self.bash(f"echo '{ARTIFACT}' && gh pr create --title x --body x"))

    def test_body_only_known_by_running_the_command_is_denied(self):
        self.change("src/Cart.tsx")
        for source in ("--body \"$(./body.sh)\"", "--fill", "--body-file /nowhere.md"):
            with self.subTest(source):
                self.assertDenied(
                    self.bash(f"gh pr create --title x {source}"), "cannot be read before"
                )

    def test_reads_heredoc_and_body_file(self):
        self.change("src/Cart.tsx")
        heredoc = "# Cart's PR\ngh pr create --title Cart --body \"$(cat <<'EOF'\nDon't merge \"yet\".\n{}\nEOF\n)\""
        self.assertDenied(self.bash(heredoc.format("")))
        self.assertIsNone(self.bash(heredoc.format(ARTIFACT)))
        for given in (
            "BODY=$(cat <<'EOF'\n{}\nEOF\n)\ngh pr create --title x --body \"$BODY\"",
            "D=/tmp\ncat > $D/pr-new.md <<'EOF'\n{}\nEOF\ngh pr create --title x --body-file $D/pr-new.md",
            "gh pr create --title x --body-file - <<'EOF'\n{}\nEOF",
        ):
            with self.subTest(given):
                self.assertDenied(self.bash(given.format("Checked.")), "neither shows")
                self.assertIsNone(self.bash(given.format(ARTIFACT)))
        body = self.root / "PR evidence.md"
        body.write_text("Checked.")
        self.assertDenied(self.bash(f"gh pr create --title Cart --body-file '{body}'"))
        body.write_text(ARTIFACT)
        self.assertIsNone(self.bash(f"gh pr create --title Cart --body-file '{body}'"))
        self.assertIsNone(self.bash(f"gh pr create --title Cart --body-file - < '{body}'"))
        rest = "gh api repos/acme/shop/pulls -f base=main -f head=feature -F "
        self.assertIsNone(self.bash(f'{rest}"body=@{body}"'))
        payload = self.root / "pr.json"
        fields = {"base": "main", "head": "feature", "draft": True}
        for text, denied in (("Missing screenshots: cart", False), ("Checked.", True)):
            payload.write_text(json.dumps({**fields, "body": text}))
            output = self.bash(f"gh api repos/acme/shop/pulls --input {payload}")
            self.assertEqual(bool(output), denied)

    def test_counts_files_the_same_command_commits(self):
        self.change("src/New.vue", commit=False)
        self.assertDenied(
            self.bash("git add -A && git commit -m x && git push && gh pr create -t x -b x"),
            "src/New.vue",
        )

    def test_rest_creation_from_outside_the_checkout(self):
        self.change("src/Cart.tsx")
        post = "gh api repos/acme/shop/pulls -f title=x -f base=main -f head=feature -f body='{}'"
        self.answers = {"repos/acme/shop/compare/main...feature": "src/Cart.tsx"}
        self.assertDenied(self.bash(post.format("x"), cwd=self.root))
        self.assertDenied(self.bash(f"cd shop && {post.format('x')}", cwd=self.root))
        self.assertIsNone(self.bash(post.format(ARTIFACT), cwd=self.root))
        self.assertIsNone(self.bash("gh api 'repos/acme/shop/pulls?state=open'"))

    def test_ready_reads_the_body_on_github(self):
        self.answers = {
            "repos/{owner}/{repo}/pulls?state=open&per_page=100": "7",
            "repos/{owner}/{repo}/pulls/7/files?per_page=100": "src/Cart.tsx",
            "repos/{owner}/{repo}/pulls/7": "Checked in the browser.",
            "repos/acme/shop/pulls/7/files?per_page=100": "src/Cart.tsx",
            "repos/acme/shop/pulls/7": "Checked in the browser.",
            "repos/acme/web/pulls/7/files?per_page=100": "src/Cart.tsx",
            "repos/acme/web/pulls/7": "Checked in the browser.",
        }
        for ready in (
            "gh pr ready",
            "gh pr ready 2>&1 | tail -3",
            "gh pr ready 7",
            "gh pr ready https://github.com/acme/shop/pull/7",
            "gh api -X POST repos/acme/shop/pulls/7/ccr/ready_for_review",
            "gh -R acme/shop pr ready 7",
            "gh pr ready 7 --repo acme/shop",
            "gh pr ready 8; gh pr ready 7",
            "gh pr edit 7 --title x && gh pr ready 7",
            f"gh pr edit 6 --body '{ARTIFACT}' && gh pr ready 7",
        ):
            with self.subTest(ready):
                self.assertDenied(self.bash(ready), "src/Cart.tsx")
        self.assertIsNone(self.bash(f"gh pr edit 7 --body '{ARTIFACT}' && gh pr ready 7"))
        edit_elsewhere = f"gh pr edit 7 -R acme/web --body '{ARTIFACT}'"
        self.assertDenied(self.bash(f"{edit_elsewhere} && gh pr ready 7"))
        edit_outside = f"cd /tmp && gh pr edit 7 --body '{ARTIFACT}'; cd {self.repo}"
        self.assertDenied(self.bash(f"{edit_outside}; gh pr ready 7"))
        edit_here = f"gh pr edit 7 -R acme/shop --body '{ARTIFACT}'"
        self.assertIsNone(self.bash(f"{edit_here} && gh pr ready 7"))
        self.assertDenied(self.bash(f"{edit_here} && gh pr ready 7 -R acme/web"))
        self.assertIsNone(self.bash("gh pr ready 7 --undo"))
        self.assertIsNone(self.bash("gh pr ready 7 --undo=true"))
        self.assertIsNone(self.bash("gh pr ready --help"))
        self.answers["repos/{owner}/{repo}/pulls/7"] = ARTIFACT
        self.assertIsNone(self.bash("gh pr ready 7"))
        self.assertDenied(self.bash("gh pr edit 7 --body '' && gh pr ready 7"))

    def test_graphql_ready_checks_the_pr_it_names(self):
        ready = "gh api graphql -f query='mutation($id: ID!) { markPullRequestReadyForReview }' -f id=PR_x"
        self.answers = {
            "graphql": "acme/web 9",
            "repos/acme/web/pulls/9/files?per_page=100": "a.css",
            "repos/acme/web/pulls/9": "Checked.",
        }
        self.assertDenied(self.bash(ready), "a.css")
        self.assertIn("2 PR ids", self.bash(ready + " -f client=PR_y")["additionalContext"])

    def test_graphql_creation_passes_with_a_notice(self):
        output = self.bash("gh api graphql -f query='mutation { createPullRequest }'")
        self.assertIn("created through GraphQL", output["additionalContext"])

    def test_fork_head_is_compared_on_github(self):
        self.answers = {"repos/acme/shop/compare/main...ana:feature": "src/Cart.tsx"}
        self.assertDenied(self.bash("gh pr create -B main -H ana:feature -t x -b x"))

    def test_github_mcp_tools(self):
        self.answers = {
            "repos/acme/web/compare/main...feature": "a.css",
            "repos/acme/web/pulls/7/files?per_page=100": "a.css",
            "repos/acme/web/pulls/7": "Checked.",
        }
        repo = {"owner": "acme", "repo": "web"}
        create = {**repo, "base": "main", "head": "feature", "title": "x", "body": "Checked."}
        self.assertDenied(self.call("mcp__github__create_pull_request", create), "a.css")
        self.assertIsNone(
            self.call("mcp__github__create_pull_request", {**create, "body": ARTIFACT})
        )
        update = {**repo, "pullNumber": 7}
        self.assertDenied(self.call("mcp__github__update_pull_request", {**update, "draft": False}))
        self.assertIsNone(self.call("mcp__github__update_pull_request", {**update, "title": "y"}))

    def test_mentioning_the_command_is_not_running_it(self):
        self.change("src/Cart.tsx")
        self.assertIsNone(self.bash("# don't gh pr create yet\ngit status"))
        self.assertIsNone(self.bash("gh issue create --title x --body 'run gh pr create'"))

    def test_unreadable_pr_passes_with_a_notice(self):
        output = self.bash("gh pr ready 9")
        self.assertNotIn("permissionDecision", output)
        self.assertIn("The PR body check did not run", output["additionalContext"])


if __name__ == "__main__":
    unittest.main()
