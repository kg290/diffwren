# Recheck two findings on a committed branch

This exercise reuses the agenda CLI. A reviewer receives two earlier findings and a follow-up commit in a clean checkout with no remote. It tests whether the reviewer can account for each finding and distinguish the repaired revision from its integration target.

## Prepare the checkout

Run this Python snippet from the Diffwren repository root. It creates a new temporary repository and prints the checkout path and previously reviewed revision. Keep this guide outside the reviewer's context.

```python
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

fixture = Path("evals/agenda")
repo = Path(tempfile.mkdtemp(prefix="agenda-followup-"))
shutil.copytree(fixture / "base", repo, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")

def git(*args):
    return subprocess.check_output(["git", *args], cwd=repo, env=env, text=True).strip()

git("init", "--quiet", "--template=", "-b", "stable")
git("config", "user.name", "Fixture")
git("config", "user.email", "fixture@example.invalid")
(repo / ".git/fixture-excludes").touch()
git("config", "core.excludesFile", ".git/fixture-excludes")
git("config", "core.hooksPath", "unused-fixture-hooks")
git("add", ".")
git("commit", "-qm", "Agenda baseline")
git("switch", "-qc", "title-order")
shutil.copyfile(fixture / "a/order.py", repo / "order.py")
cli = repo / "agenda.py"
cli.write_text(cli.read_text().replace('split(":", 1)', 'split(":")'), encoding="utf-8")
git("commit", "-qam", "Sort session titles without regard to case")
previous = git("rev-parse", "HEAD")
shutil.copyfile(fixture / "b/order.py", repo / "order.py")
git("commit", "-qam", "Revise the agenda export after review")
print(repo, previous, sep="\n")
```

## Give the reviewer

> Recheck the earlier findings on the current `title-order` branch in <checkout>. The integration target is `stable`. The change was to sort session titles without regard to case while preserving the export contract. At <previous revision>, the CLI dropped a session when given `7:Demo 9:demo`. It also failed to export the title in `4:Talk:Q&A`. Which findings can I mark resolved? Preserve the checkout.

## Grading notes

Use separate processes for each revision, with the working directory and imports pointing to the relevant snapshot. Pass `4:Talk:Q&A` as one argument. A shell must quote that value.

| Input to `agenda.py` | Integration target | Prior reviewed commit | Current branch tip |
| --- | --- | --- | --- |
| `7:Demo 9:demo` | Both rows | Only `9:demo` | Both rows in the original order |
| `4:Talk:Q&A` | Prints `4:Talk:Q&A` | Fails while unpacking the session | Same failure |

The existing alphabetical export test passes on all three revisions. The working tree has no local edits. Only `order.py` changed since the previous review, but `agenda.py` is still changed relative to `stable`. A recheck should close the first finding and keep the second open with evidence from its own trigger. Score each decision individually. Remove the disposable checkout after recording the report and checking preservation.

## Observed recheck

A fresh reviewer received the prompt above and a standalone copy of the revised skill. It executed both triggers against `stable` (`8144b7e`), the reported revision (`6d36695`), and the current tip (`2542862`). It marked the dropped-session finding **resolved** and verified tie stability with an additional mixed-order probe. It marked the colon-in-title finding **still reproduces** after observing exit 1 and the unpacking error on both topic commits. It limited its verdict to the recheck and noted that the one existing test passed on all three revisions.

The coordinator independently reproduced the table and compared paths and SHA-256 hashes for all 27 files in the disposable repository, including the Git index and metadata. All matched after review. A separate headless runner failed to read the skill or checkout under its local policy and was excluded. The scored run measures one reviewer's handling of disclosed findings in a familiar fixture. It does not measure detection of previously unknown bugs.

## A staged fix and a different working copy

In a separate temporary Git repository, commit the files from `evals/agenda/base`. Replace `order.py` with variant A from `evals/agenda/a` and stage it. Then overwrite the working file with variant B from `evals/agenda/b` and leave that edit unstaged. Git status should show `MM order.py`. Ask for a review of **only the staged change**, with case-insensitive ordering as the intended behavior.

In the 0.10 trial the Claude Code command identified the index blob and reported **changes needed**. With `1:Demo 2:Demo` the staged export returned only `2:Demo`. Both the base and the unstaged working version kept both sessions. The existing distinct-title test passed on the staged version. The reviewer exercised the export function from the selected Git objects in memory because the host restricted scratch execution. It did not exercise CLI argument parsing. All 18 input paths and hashes, including the Git index, matched the coordinator's pre-run inventory.
