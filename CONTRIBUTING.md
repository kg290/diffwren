# Contributing to Diffwren

Start with a QA failure worth improving. Describe what the reviewer received, what it checked, and which behavior it missed or incorrectly reported. A small base/candidate example or two pinned revisions make the issue easier to investigate.

A local feature, bug fix, or refactor can make a good case. Show where a real consumer depends on the changed behavior, or which development detail a fresh reviewer needed to recover. Keep changes to the implementation under review in its own development process.

Use the [QA feedback form](https://github.com/kg290/diffwren/issues/new?template=qa-feedback.md) for a missed defect or false alarm. The [field reports](qa-runs/README.md) show the level of evidence needed to turn a finding into a benchmark. For a new skill, start with the contributor's question, the evidence needed to answer it and how its deliverable differs from the existing options. [Skill catalog](docs/skills.md)

## Choose where the change belongs

- Change the skill entry point for guidance that applies during most QA runs. Put occasional decisions and longer examples in its `references/` directory, then link them from the relevant section of the skill.
- Use Diffwren’s own fixtures for product examples. For an independent field report, identify the upstream owner, link the public issue or PR and pin the revision. Describe what the reviewer observed in your own words. Link upstream material at its source and check its license before reproducing it. Keep workstation paths and unrelated session details out of published reports.
- Keep the packaged skill usable when copied on its own. Maintainer tools and evaluation exercises can live at repository level.

## Take a change through review

1. Create a topic branch from current `main`. Keep one logical change per pull request.
2. Exercise the affected path. For a behavior change, run a fresh reviewer with the original request, the candidate and any handoff under test. Keep the expected finding and its reproduction out of both the assignment and the skill examples when assessing independent discovery. For packaging changes, install from the checkout in a disposable profile and check skill discovery.
3. Include the commands, outcomes and coverage limits in the pull request. Bump the plugin version when the installed package changes.
4. Review the diff and applicable check results before merging. Confirm the merge reached `main` before opening a dependent pull request.

Run `python -B evals/check.py` from the repository root with Python 3.9 or later to check the package and exercise. The same command runs in GitHub Actions. To evaluate a change in reviewer judgment, follow the [blind review procedure](evals/README.md).
