"""Runs bump-version.sh in a scratch repository that has this repository's manifests."""

import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "bump-version.sh"
ROOT = SCRIPT.parents[2]
MARKET = ".claude-plugin/marketplace.json"
PERSONAL = ["personal/.antigravity-plugin/plugin.json", "personal/.codex-plugin/plugin.json"]
SKILLS = [".claude-plugin/plugin.json", ".codex-plugin/plugin.json", ".antigravity-plugin/plugin.json"]


class BumpVersion(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = Path(folder.name)
        for name in [MARKET, *PERSONAL, *SKILLS]:
            (self.repo / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / name, self.repo / name)
        self.set_versions(skills="1.2.3", personal="0.5.6")
        self.git("init", "-q")
        self.before = self.commit()

    def git(self, *args):
        identity = ["-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false"]
        done = subprocess.run(
            ["git", *identity, *args], cwd=self.repo, check=True, capture_output=True, text=True
        )
        return done.stdout.strip()

    def commit(self, *changed):
        for name in changed:
            (self.repo / name).parent.mkdir(parents=True, exist_ok=True)
            (self.repo / name).write_text("changed\n")
        self.git("add", "-A")
        self.git("commit", "-qm", "change")
        return self.git("rev-parse", "HEAD")

    def read(self, name):
        return json.loads((self.repo / name).read_text())

    def write(self, name, manifest):
        (self.repo / name).write_text(json.dumps(manifest, indent=2) + "\n")

    def set_versions(self, skills, personal):
        for name in [*SKILLS, *PERSONAL]:
            self.write(name, self.read(name) | {"version": personal if name in PERSONAL else skills})
        market = self.read(MARKET)
        for plugin in market["plugins"]:
            plugin["version"] = skills if plugin["name"] == "beto-frega-skills" else personal
        self.write(MARKET, market)

    def bump(self, level, after):
        return subprocess.run(
            [SCRIPT, self.before, after, level],
            cwd=self.repo, check=True, capture_output=True, text=True,
        ).stdout.strip()

    def assertVersions(self, skills, personal):
        listed = {plugin["name"]: plugin["version"] for plugin in self.read(MARKET)["plugins"]}
        self.assertEqual(listed, {"beto-frega-skills": skills, "beto-frega-personal": personal})
        self.assertEqual([self.read(name)["version"] for name in SKILLS], [skills] * 3)
        self.assertEqual([self.read(name)["version"] for name in PERSONAL], [personal] * 2)

    def test_a_loaded_file_bumps_every_manifest_of_its_plugin(self):
        after = self.commit("skills/cart/SKILL.md")
        self.assertEqual(self.bump("minor", after), "1.3.0")
        self.assertVersions("1.3.0", "0.5.6")

    def test_patch_level(self):
        self.assertEqual(self.bump("patch", self.commit("hooks/cart.py")), "1.2.4")
        self.assertVersions("1.2.4", "0.5.6")

    def test_personal_change_bumps_only_the_personal_plugin(self):
        self.assertEqual(self.bump("patch", self.commit("personal/global-rules.md")), "")
        self.assertVersions("1.2.3", "0.5.7")

    def test_a_file_no_plugin_loads_bumps_nothing(self):
        self.assertEqual(self.bump("minor", self.commit("docs/cart.md", "README.md")), "")
        self.assertVersions("1.2.3", "0.5.6")

    def test_a_version_the_change_set_is_kept(self):
        self.set_versions(skills="2.0.0", personal="0.5.6")
        self.assertEqual(self.bump("minor", self.commit("skills/cart/SKILL.md")), "")
        self.assertVersions("2.0.0", "0.5.6")


if __name__ == "__main__":
    unittest.main()
