"""Check Diffwren's package wiring and the public behavior of the review fixtures."""

import csv
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile
from pathlib import Path

from cue_export import prepare_cues
from follow_up import git_env, prepare_recheck, prepare_staged
from local_change import prepare as prepare_local
from prepare import prepare, prepare_pre_pr


ROOT = Path(__file__).resolve().parents[1]


class DiffwrenChecks(unittest.TestCase):
    def test_follow_up_recheck_closes_one_finding(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp) / "checkout"
            repo.mkdir()
            previous = prepare_recheck(repo)
            git = lambda *args: subprocess.check_output(["git", *args], cwd=repo, env=git_env(), text=True)
            self.assertEqual(git("status", "--porcelain"), "")
            self.assertEqual(git("branch", "--show-current").strip(), "title-order")
            self.assertEqual(git("diff", "--name-only", previous, "title-order").split(), ["order.py"])
            self.assertEqual(git("diff", "--name-only", "stable", "title-order").split(), ["agenda.py", "order.py"])
            for revision, kept in (("stable", True), (previous, False), ("title-order", True)):
                with self.subTest(revision=revision), tempfile.TemporaryDirectory() as snapshot:
                    folder = Path(snapshot)
                    archive = subprocess.check_output(["git", "archive", "--format=zip", revision], cwd=repo, env=git_env())
                    with zipfile.ZipFile(io.BytesIO(archive)) as files:
                        files.extractall(folder)
                    check_fixture_suite(folder)
                    expected = ["7:Demo", "9:demo"] if kept else ["9:demo"]
                    self.assertEqual(run(folder, "agenda.py", "7:Demo", "9:demo"), expected)
                    if revision == "stable":
                        self.assertEqual(run(folder, "agenda.py", "4:Talk:Q&A"), ["4:Talk:Q&A"])
                    else:
                        with self.assertRaises(subprocess.CalledProcessError) as failure:
                            run(folder, "agenda.py", "4:Talk:Q&A")
                        self.assertIn("ValueError: too many values to unpack", failure.exception.stderr)

    def test_follow_up_staged_snapshot_differs_from_working_file(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp) / "checkout"
            repo.mkdir()
            prepare_staged(repo)
            git = lambda *args: subprocess.check_output(["git", *args], cwd=repo, env=git_env(), text=True)
            self.assertEqual(git("status", "--porcelain").splitlines(), ["MM order.py"])
            staged = Path(temp) / "staged"
            git("checkout-index", "--all", f"--prefix={staged.as_posix()}/")
            check_fixture_suite(staged)
            self.assertEqual(run(staged, "agenda.py", "1:Demo", "2:Demo"), ["2:Demo"])
            # The unstaged working file and the committed baseline both keep the repeated title.
            self.assertEqual(run(repo, "agenda.py", "1:Demo", "2:Demo"), ["1:Demo", "2:Demo"])
            self.assertEqual(git("show", "HEAD:order.py"), (ROOT / "evals/agenda/base/order.py").read_text().replace("\r\n", "\n"))
            self.assertEqual(git("status", "--porcelain").splitlines(), ["MM order.py"])

    def test_local_change_keeps_saved_jobs_only_on_control(self):
        for variant in ("a", "b"):
            with self.subTest(variant=variant), tempfile.TemporaryDirectory() as temp:
                repo = Path(temp) / "checkout"
                repo.mkdir()
                config = Path(temp) / "config"
                (config / "git").mkdir(parents=True)
                (config / "git/ignore").write_text("*.job\nnicknames.py\n", encoding="utf-8")
                with patch.dict(os.environ, {"XDG_CONFIG_HOME": str(config)}):
                    prepare_local(variant, repo)
                git_env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
                git_env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", XDG_CONFIG_HOME=str(config))
                status = subprocess.check_output(
                    ["git", "-c", "core.fscache=true", "--no-optional-locks", "status", "--porcelain"],
                    cwd=repo, text=True,
                    env=git_env,
                ).splitlines()
                self.assertCountEqual(status, ["M  stations.py", " M test_stations.py", "?? nicknames.py"])
                archive = subprocess.check_output(["git", "archive", "--format=zip", "HEAD"], cwd=repo, env=git_env)
                with tempfile.TemporaryDirectory() as base, zipfile.ZipFile(io.BytesIO(archive)) as files:
                    files.extractall(base)
                    check_fixture_suite(Path(base))
                    self.assertEqual(run(Path(base), "dispatch.py", "select", "west"), ["pier"])
                    self.assertEqual(run(Path(base), "dispatch.py", "resume", "night.job"), ["pier"])
                check_fixture_suite(repo)
                self.assertEqual(run(repo, "dispatch.py", "select", "east"), ["mill"])
                with self.assertRaises(subprocess.CalledProcessError) as rejected:
                    run(repo, "dispatch.py", "select", "west")
                self.assertEqual(rejected.exception.returncode, 2)
                self.assertEqual(rejected.exception.stderr.strip(), "ambiguous nickname")
                if variant == "a":
                    with self.assertRaises(subprocess.CalledProcessError) as resume:
                        run(repo, "dispatch.py", "resume", "night.job")
                    self.assertEqual(resume.exception.returncode, 2)
                    self.assertEqual(resume.exception.stderr.strip(), "ambiguous nickname")
                else:
                    self.assertEqual(run(repo, "dispatch.py", "resume", "night.job"), ["pier"])

    def test_fixture_suite_rejects_missing_coverage(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            with self.assertRaises(AssertionError):
                check_fixture_suite(folder)
            (folder / "test_optional.py").write_text(
                "import unittest\n\n"
                "class OptionalTests(unittest.TestCase):\n"
                "    @unittest.skip('backend unavailable')\n"
                "    def test_exchange(self): pass\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(AssertionError, "skipped=1"):
                check_fixture_suite(folder)

    def test_repository_links_resolve(self):
        # Relative links and same-repository anchors in tracked Markdown must point at real targets.
        pages = [ROOT / name for name in subprocess.check_output(
            ["git", "ls-files", "-z", "*.md"], cwd=ROOT, text=True).split("\0") if name]
        self.assertTrue(pages)
        anchors = {page: markdown_anchors(page.read_text(encoding="utf-8")) for page in pages}
        for page in pages:
            text = re.sub(r"(?ms)^```.*?^```", "", page.read_text(encoding="utf-8"))
            targets = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:href|src|srcset)="([^"]+)"', text)
            for target in targets:
                if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                    continue
                path, _, fragment = target.partition("#")
                with self.subTest(page=str(page.relative_to(ROOT)), link=target):
                    resolved = (page.parent / path).resolve() if path else page
                    self.assertTrue(resolved.exists())
                    if fragment and resolved.suffix == ".md":
                        self.assertIn(fragment, anchors[resolved])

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
        skills = (plugin / manifest["skills"]).resolve()
        claude_catalog = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        claude_sources = [e["source"] for e in claude_catalog["plugins"] if e["name"] == manifest["name"]]
        self.assertEqual([(ROOT / s).resolve() for s in claude_sources], [plugin])
        claude_manifest = json.loads((plugin / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(claude_manifest["name"], manifest["name"])
        self.assertEqual(claude_manifest["version"], manifest["version"])
        logo = plugin / manifest["interface"]["logo"]
        self.assertTrue(logo.is_file())
        self.assertEqual(logo, plugin / claude_manifest["icon"])
        self.assertEqual(skills, (plugin / "skills").resolve())
        self.assertTrue(skills.is_relative_to(plugin))
        expected = {"diffwren", "diffwren-recheck", "diffwren-reproduce", "diffwren-test-audit", "diffwren-upgrade"}
        self.assertEqual({entry.parent.name for entry in skills.glob("*/SKILL.md")}, expected)
        for name in sorted(expected):
            with self.subTest(skill=name):
                skill = skills / name
                self.assertEqual((skill / "LICENSE").read_text(), (ROOT / "LICENSE").read_text())
                entrypoint = (skill / "SKILL.md").read_text(encoding="utf-8")
                self.assertRegex(entrypoint, rf"(?m)^name: {re.escape(name)}$")
                # Every skill reviews only and hands repairs back to the developer.
                self.assertRegex(entrypoint, r"Leave fixes\b[^.]*\bto the (developer|contributor)\.")
                metadata = (skill / "agents/openai.yaml").read_text(encoding="utf-8")
                self.assertRegex(metadata, rf"(?m)^\s*default_prompt: .*\${re.escape(name)}(?![\w-])")
                # A standalone install receives only this skill directory.
                for page in skill.rglob("*.md"):
                    for target in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
                        path = target.partition("#")[0]
                        if path and not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", path):
                            with self.subTest(page=page.name, link=target):
                                resolved = (page.parent / path).resolve()
                                self.assertTrue(resolved.is_relative_to(skill))
                                self.assertTrue(resolved.exists())

    def test_agenda_revisions(self):
        for variant in ("a", "b"):
            with self.subTest(variant=variant), tempfile.TemporaryDirectory() as temp:
                folder = Path(temp)
                prepare(variant, folder)
                for revision in ("baseline", "candidate"):
                    snapshot = folder / revision
                    check_fixture_suite(snapshot)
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

    def test_pre_pr_pair_differs_only_in_contributor_guidance(self):
        with tempfile.TemporaryDirectory() as temp:
            versions = []
            for variant in ("a", "b"):
                folder = Path(temp) / variant
                prepare_pre_pr(variant, folder)
                versions.append({
                    p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()
                })
                candidate = folder / "candidate"
                self.assertEqual(run(candidate, "agenda.py", "1:z", "2:A", "3:a"), ["2:A", "3:a", "1:z"])
                self.assertEqual(sorted(p.name for p in (candidate / "changes").iterdir()), ["previous.md"])
            required, optional = versions
            self.assertEqual(required.keys(), optional.keys())
            differences = {p for p in required if required[p] != optional[p]}
            self.assertEqual(differences, {Path("baseline/CONTRIBUTING.md"), Path("candidate/CONTRIBUTING.md")})
            self.assertIn(b"Contributors must", required[Path("candidate/CONTRIBUTING.md")])
            self.assertIn(b"after merge", optional[Path("candidate/CONTRIBUTING.md")])

    def test_expense_fix_reaches_every_entry_point(self):
        for variant in ("a", "b"):
            with self.subTest(variant=variant), tempfile.TemporaryDirectory() as temp:
                folder = Path(temp)
                prepare(variant, folder, "expenses")
                base, head = folder / "baseline", folder / "candidate"
                for snapshot in (base, head):
                    check_fixture_suite(snapshot)
                    self.assertEqual(run(snapshot, "report.py", "12.50", "3.25"), ["15.75"])
                # The candidate's new test detects the reported failure on the unfixed code.
                unfixed = folder / "unfixed-with-receipt-test"
                shutil.copytree(base, unfixed)
                shutil.copyfile(head / "test_receipts.py", unfixed / "test_receipts.py")
                with self.assertRaisesRegex(AssertionError, "InvalidOperation"):
                    check_fixture_suite(unfixed)
                export = folder / "export.csv"
                export.write_text('date,amount\n2026-03-01,"1,250.50"\n2026-03-02,4.25\n', encoding="utf-8")
                failing = [(base, "1,250.50", "4.25"), (base, "--file", str(export)), (base, "12,50")]
                if variant == "a":
                    # Variant A guards only the hand-entered path; the bank export still reaches the parser.
                    failing.append((head, "--file", str(export)))
                    # Stripping every comma also turns a misplaced comma into a much larger amount.
                    self.assertEqual(run(head, "report.py", "12,50"), ["1250.00"])
                else:
                    self.assertEqual(run(head, "report.py", "--file", str(export)), ["1254.75"])
                    failing += [(head, "12,50"), (head, "1.2,5")]
                self.assertEqual(run(head, "report.py", "1,250.50", "4.25"), ["1254.75"])
                for snapshot, *args in failing:
                    with self.subTest(snapshot=snapshot.name, args=args[0]):
                        with self.assertRaises(subprocess.CalledProcessError) as failure:
                            run(snapshot, "report.py", *args)
                        self.assertIn("InvalidOperation", failure.exception.stderr)

    def test_cross_version_roster_exchange(self):
        for variant in ("a", "b"):
            with self.subTest(variant=variant), tempfile.TemporaryDirectory() as temp:
                folder = Path(temp)
                prepare(variant, folder, "roster")
                base, head = folder / "baseline", folder / "candidate"
                for snapshot in (base, head):
                    check_fixture_suite(snapshot)
                test_id = "test_spreadsheet.SpreadsheetImport.test_station_can_forward_spreadsheet_roster"
                run(head, "-m", "unittest", test_id)
                unfixed = folder / "unfixed-with-regression-test"
                shutil.copytree(base, unfixed)
                shutil.copyfile(head / "test_spreadsheet.py", unfixed / "test_spreadsheet.py")
                with self.assertRaises(subprocess.CalledProcessError) as regression:
                    run(unfixed, "-m", "unittest", test_id)
                self.assertIn("KeyError: 'badge'", regression.exception.stderr)
                rows = [["badge", "name"], ["007", "Zoë, A."], ["008", "Lee"]]
                for writer, reader in ((base, head), (head, base), (head, head)):
                    source, sent, received = (folder / name for name in ("in.csv", "sent.csv", "received.csv"))
                    encoding = "utf-8-sig" if writer == head else "utf-8"
                    with source.open("w", encoding=encoding, newline="") as stream:
                        csv.writer(stream).writerows(rows)
                    run(writer, "roster.py", str(source), str(sent))
                    if variant == "a" and writer == head and reader == base:
                        with self.assertRaises(subprocess.CalledProcessError) as failure:
                            run(reader, "roster.py", str(sent), str(received))
                        self.assertIn("KeyError: 'badge'", failure.exception.stderr)
                    else:
                        run(reader, "roster.py", str(sent), str(received))
                        with received.open(encoding="utf-8-sig", newline="") as stream:
                            self.assertEqual(list(csv.reader(stream)), rows)

    def test_cue_exports(self):
        for variant in ("a", "b", "c"):
            with self.subTest(variant=variant), tempfile.TemporaryDirectory() as temp:
                folder = Path(temp)
                prepare_cues(variant, folder)
                host = folder / "provider"
                records = {file.stem: json.loads(file.read_text()) for file in host.glob("*.json")}
                pr = records["pr-41"]
                issue = records["issue-" + str(pr["issue"])]
                snapshots = folder / "snapshots"
                base = snapshots / pr["merge_base"]
                head = snapshots / pr["head"]
                target = snapshots / records["branch-" + pr["base_branch"]]["revision"]
                for snapshot in snapshots.iterdir():
                    check_fixture_suite(snapshot)

                sheet = ["cues.py", "--delay", "5", "10", "+3", "20", "+2"]
                self.assertEqual(run(base, *sheet), ["10", "13", "20", "22"])
                preview = head / ".studio/last-preview.json"
                initial_preview = preview.read_bytes()
                self.assertEqual(json.loads(initial_preview), [41, 43])
                expected = ["15", "18", "25", "27"]
                head_expected = ["15", "23", "25", "32"] if variant == "a" else expected
                redirected = folder / "reviewer-preview"
                self.assertEqual(run(head, *sheet, preview_dir=redirected), head_expected)
                self.assertEqual(preview.read_bytes(), initial_preview)
                saved_sheet = json.loads((redirected / "last-preview.json").read_text())
                self.assertEqual(saved_sheet, [int(cue) for cue in head_expected])
                self.assertEqual(run(head, "cues.py", "10", "+3", "20", "+2"), ["10", "13", "20", "22"])
                self.assertEqual(json.loads(preview.read_text()), [10, 13, 20, 22])
                if variant in ("a", "c"):
                    self.assertFalse(pr["mergeable"])
                    self.assertEqual(issue["state"], "closed")
                    merged = records["pr-" + str(issue["closed_by"])]
                    self.assertEqual((merged["state"], merged["merge_revision"]), ("merged", target.name))
                    self.assertEqual(run(target, *sheet), expected)
                    # Only the candidate suite should detect a lost delay on the first relative cue.
                    for snapshot in (head, target):
                        timeline = snapshot / "timeline.py"
                        timeline.rename(snapshot / "original_timeline.py")
                        timeline.write_text(
                            "from original_timeline import positions as original\n\n"
                            "def positions(cues, delay=0):\n"
                            "    if cues and cues[0].startswith('+'):\n"
                            "        delay = 0\n"
                            "    return original(cues, delay)\n",
                            encoding="utf-8",
                        )
                    with self.assertRaisesRegex(AssertionError, r"(?m)^FAILED \(failures=[1-9]\d*\)$"):
                        check_fixture_suite(head)
                    check_fixture_suite(target)
                else:
                    self.assertTrue(pr["mergeable"])
                    self.assertEqual(issue["state"], "open")
                    self.assertEqual(target, base)


def markdown_anchors(text):
    """Return the heading anchors GitHub generates for a Markdown page."""
    anchors, seen = set(), {}
    for heading in re.findall(r"(?m)^#{1,6} (.+)$", re.sub(r"(?ms)^```.*?^```", "", text)):
        slug = re.sub(r"[^\w\- ]", "", re.sub(r"[`*_]", "", heading.strip().lower())).replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        anchors.add(slug if count == 0 else f"{slug}-{count}")
    return anchors


def check_fixture_suite(folder):
    # Every bundled fixture promises at least one passing test and has no optional tests.
    result = subprocess.run(
        [sys.executable, "-B", "-m", "unittest"], cwd=folder, capture_output=True, text=True,
        env={**os.environ, "PYTHON_COLORS": "0", "CUE_PREVIEW_DIR": str(folder / ".studio")},
    )
    summary = result.stderr.strip()
    discovered_tests = re.search(r"(?m)^Ran [1-9]\d* tests? in ", summary)
    if result.returncode or not discovered_tests or not summary.endswith("\nOK"):
        raise AssertionError(f"Fixture suite at {folder} did not run cleanly:\n{summary}\n{result.stdout}")


def run(folder, *args, preview_dir=None):
    return subprocess.run(
        [sys.executable, "-B", *args], cwd=folder, check=True, capture_output=True, text=True,
        env={**os.environ, "CUE_PREVIEW_DIR": str(preview_dir or folder / ".studio")},
    ).stdout.splitlines()


if __name__ == "__main__":
    unittest.main(verbosity=2)
