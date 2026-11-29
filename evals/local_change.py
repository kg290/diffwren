"""Build a disposable, uncommitted station-selector change for an independent review."""

import argparse
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
from textwrap import dedent


def remove_tree(folder):
    """Delete a generated checkout, including Git's read-only object files on Windows."""
    def retry_writable(function, path, error):
        if os.name != "nt" or not isinstance(error, PermissionError):
            raise error
        os.chmod(path, stat.S_IWRITE)
        function(path)

    if sys.version_info >= (3, 12):
        shutil.rmtree(folder, onexc=retry_writable)
    else:  # onerror is deprecated from Python 3.12 onward
        shutil.rmtree(folder, onerror=lambda function, path, info: retry_writable(function, path, info[1]))


def write(folder, name, content):
    (folder / name).write_bytes(dedent(content).lstrip().encode("utf-8"))


def prepare(variant, folder):
    """Populate an existing empty directory with the baseline and local changes."""
    if variant not in ("a", "b"):
        raise ValueError("Expected variant a or b")
    if any(folder.iterdir()):
        raise ValueError("Fixture destination must be empty")
    # The fixture owns its Git identity and ignores machine-specific config and hooks.
    env = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_DATE="2020-01-02T00:00:00Z", GIT_COMMITTER_DATE="2020-01-02T00:00:00Z")

    def git(*args):
        subprocess.run(
            ["git", "-c", "user.name=Station Fixture", "-c", "user.email=fixture@example.invalid",
             "-c", "core.hooksPath=disabled-fixture-hooks", *args],
            cwd=folder, env=env, check=True, stdout=subprocess.DEVNULL,
        )

    git("init", "--quiet", "--template=", "--initial-branch=main")
    # A regular file also works with Git for Windows' filesystem cache enabled.
    exclude = ".git/fixture-exclude"
    (folder / exclude).touch()
    git("config", "--local", "core.excludesFile", exclude)
    write(folder, "README.md", """
        # Station dispatch

        Run `python dispatch.py select NAME` to look up a station by permanent ID
        or operator nickname. A permanent ID always identifies its owner.
        Saved jobs store permanent IDs, so they keep working when nicknames change.
        Use `python dispatch.py resume night.job` to load a saved job.
        A successful lookup prints the station ID and exits zero. Unresolved
        lookups print a diagnostic to stderr and exit with status 2.
        Run the tests from this directory with `python -m unittest`.
    """)
    entries = 'STATIONS = {"pier": ("west",), "bay": ("west", "pier"), "mill": ("east",)}'
    write(folder, "stations.py", entries + "\n" + dedent("""
        def resolve(name):
            if name in STATIONS:
                return name
            for station, nicknames in STATIONS.items():
                if name in nicknames:
                    return station
            raise ValueError("unknown station")
    """))
    write(folder, "dispatch.py", """
        from pathlib import Path
        import sys

        from stations import resolve


        if __name__ == "__main__":
            action, value = sys.argv[1:]
            if action == "resume":
                value = Path(value).read_text(encoding="utf-8").strip()
            try:
                print(resolve(value))
            except ValueError as error:
                print(error, file=sys.stderr)
                sys.exit(2)
    """)
    write(folder, "night.job", "pier\n")
    tests = dedent("""
        import unittest

        from stations import resolve


        class StationLookup(unittest.TestCase):
            def test_unique_nickname(self):
                self.assertEqual(resolve("east"), "mill")

            def test_shared_nickname(self):
                self.assertEqual(resolve("west"), "pier")
    """)
    write(folder, "test_stations.py", tests)
    git("add", "--", "README.md", "dispatch.py", "stations.py", "night.job", "test_stations.py")
    git("commit", "--quiet", "-m", "Track station selection and saved job dispatch")

    candidate = "from nicknames import unique_match\n\n" + entries + "\n\n\ndef resolve(name):\n"
    if variant == "b":
        candidate += "    if name in STATIONS:\n        return name\n"
    candidate += ("    return unique_match(station for station, nicknames in STATIONS.items()\n"
                  "                        if name == station or name in nicknames)\n")
    write(folder, "stations.py", candidate)
    git("add", "--", "stations.py")
    write(folder, "nicknames.py", """
        def unique_match(candidates):
            matches = list(candidates)
            if len(matches) > 1:
                raise ValueError("ambiguous nickname")
            if not matches:
                raise ValueError("unknown station")
            return matches[0]
    """)
    write(folder, "test_stations.py", tests.replace('self.assertEqual(resolve("west"), "pier")',
          'with self.assertRaisesRegex(ValueError, "ambiguous nickname"):\n            resolve("west")'))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("variant", choices=("a", "b"))
    args = parser.parse_args()
    folder = Path(tempfile.mkdtemp(prefix="station-checkout-"))
    try:
        prepare(args.variant, folder)
    except BaseException:
        remove_tree(folder)
        raise
    print(folder)
