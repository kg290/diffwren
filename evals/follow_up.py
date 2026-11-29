"""Build a disposable agenda checkout for a follow-up recheck or a staged-only review."""

import argparse
import os
from pathlib import Path
import subprocess
import tempfile

from local_change import remove_tree


FIXTURE = Path(__file__).resolve().parent / "agenda"


def git_env():
    # The fixture owns its Git identity and ignores machine-specific config and hooks.
    env = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_AUTHOR_DATE="2020-01-02T00:00:00Z", GIT_COMMITTER_DATE="2020-01-02T00:00:00Z")
    return env


def init(folder, branch):
    if any(folder.iterdir()):
        raise ValueError("Fixture destination must be empty")

    def git(*args):
        return subprocess.run(
            ["git", "-c", "user.name=Agenda Fixture", "-c", "user.email=fixture@example.invalid",
             "-c", "core.hooksPath=disabled-fixture-hooks", *args],
            cwd=folder, env=git_env(), check=True, capture_output=True, text=True,
        ).stdout.strip()

    git("init", "--quiet", "--template=", f"--initial-branch={branch}")
    # A regular file also works with Git for Windows' filesystem cache enabled.
    (folder / ".git/fixture-exclude").touch()
    git("config", "--local", "core.excludesFile", ".git/fixture-exclude")
    for source in (FIXTURE / "base").iterdir():
        if source.is_file():
            copy(source, folder / source.name)
    git("add", "--", ".")
    git("commit", "--quiet", "-m", "Agenda baseline")
    return git


def copy(source, destination):
    # Normalize line endings so the generated history is the same on every platform.
    destination.write_bytes(source.read_bytes().replace(b"\r\n", b"\n"))


def prepare_recheck(folder):
    """Create a topic branch whose repair closes one finding and leaves another open."""
    git = init(folder, "stable")
    git("switch", "--quiet", "-c", "title-order")
    copy(FIXTURE / "a/order.py", folder / "order.py")
    cli = folder / "agenda.py"
    cli.write_bytes(cli.read_bytes().replace(b'split(":", 1)', b'split(":")'))
    git("commit", "--quiet", "-am", "Sort session titles without regard to case")
    previous = git("rev-parse", "HEAD")
    copy(FIXTURE / "b/order.py", folder / "order.py")
    git("commit", "--quiet", "-am", "Revise the agenda export after review")
    return previous


def prepare_staged(folder):
    """Stage variant A of the ordering change and leave variant B unstaged in the working file."""
    git = init(folder, "main")
    copy(FIXTURE / "a/order.py", folder / "order.py")
    git("add", "--", "order.py")
    copy(FIXTURE / "b/order.py", folder / "order.py")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exercise", choices=("recheck", "staged"))
    args = parser.parse_args()
    folder = Path(tempfile.mkdtemp(prefix=f"agenda-{args.exercise}-"))
    try:
        previous = prepare_recheck(folder) if args.exercise == "recheck" else prepare_staged(folder)
    except BaseException:
        remove_tree(folder)
        raise
    print(folder)
    if previous:
        print(previous)
