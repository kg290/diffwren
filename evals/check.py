"""Check Diffwren's package wiring and the public behavior of the review fixtures."""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from prepare import prepare


ROOT = Path(__file__).resolve().parents[1]


class DiffwrenChecks(unittest.TestCase):
    def test_installed_skill_resources(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        entries = [entry for entry in catalog["plugins"] if entry["name"] == "diffwren"]
        self.assertEqual(len(entries), 1)
        source = entries[0]["source"]
        self.assertEqual(source["source"], "local")
        plugin = (ROOT / source["path"]).resolve()
        self.assertTrue(plugin.is_relative_to(ROOT))
        manifest = json.loads((plugin / ".codex-plugin/plugin.json").read_text())
        self.assertEqual(manifest["name"], "diffwren")
        skill = (plugin / manifest["skills"] / "diffwren").resolve()
        self.assertTrue(skill.is_relative_to(plugin))
        self.assertTrue((skill / "agents/openai.yaml").is_file())
        entrypoint = (skill / "SKILL.md").read_text(encoding="utf-8")
        self.assertRegex(entrypoint, r"(?m)^name: diffwren$")
        # Check relative file links as they will resolve inside the installed package.
        for page in skill.rglob("*.md"):
            for target in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
                path = target.partition("#")[0]
                if path and not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", path):
                    with self.subTest(page=page.name, link=target):
                        resolved = (page.parent / path).resolve()
                        self.assertTrue(resolved.is_relative_to(skill))
                        self.assertTrue(resolved.exists())

    def test_agenda_revisions(self):
        def run(folder, *args):
            return subprocess.run(
                [sys.executable, "-B", *args], cwd=folder, check=True,
                capture_output=True, text=True,
            ).stdout.splitlines()

        for variant in ("a", "b"):
            with self.subTest(variant=variant), tempfile.TemporaryDirectory() as temp:
                folder = Path(temp)
                prepare(variant, folder)
                for revision in ("baseline", "candidate"):
                    snapshot = folder / revision
                    run(snapshot, "-m", "unittest")
                    expected_order = ["1:alpha", "2:Bravo"]
                    if revision == "baseline":
                        expected_order.reverse()
                    self.assertEqual(run(snapshot, "agenda.py", "1:alpha", "2:Bravo"), expected_order)
                    entries = ["7:Demo", "9:demo"]
                    expected = ["9:demo"] if (revision, variant) == ("candidate", "a") else entries
                    self.assertEqual(run(snapshot, "agenda.py", *entries), expected)
                if variant == "b":
                    entries = ["9:demo", "7:Demo"]
                    self.assertEqual(run(folder / "candidate", "agenda.py", *entries), entries)


if __name__ == "__main__":
    unittest.main(verbosity=2)
