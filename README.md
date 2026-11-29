<p align="center">
  <img src="docs/assets/field-cover.jpg" width="1000" alt="Diffwren. A rust-colored wren inspects the added and removed lines of a patch.">
</p>

<h1 align="center">What did I miss before I open this PR?</h1>

<p align="center">Diffwren gives open-source contributors an independent review while the patch is still local.<br>It reads the repo’s rules, follows the change to a real caller, and shows you where it breaks.</p>

<p align="center">
  <a href="evals/pre-pr.md"><img src="docs/assets/git-trial.svg" alt="Git — see the pre-PR trial"></a>
  <a href="evals/README.md"><img src="docs/assets/python-exercises.svg" alt="Python — run the exercises"></a>
  <a href="https://github.com/kg290/diffwren/actions/workflows/check.yml"><img src="https://github.com/kg290/diffwren/actions/workflows/check.yml/badge.svg?branch=main" alt="Live status of package and exercise checks"></a>
</p>

<p align="center"><a href="#codex"><strong>Codex</strong></a> · <a href="#claude-code"><strong>Claude Code</strong></a> · <a href="#what-a-finding-looks-like">Watch a review</a> · <a href="#how-we-evaluate-it">Benchmarks</a> · <a href="qa-runs/README.md">Field reports</a></p>

```text
@diffwren verify this before I open the PR
```

## What a finding looks like

The agenda export promises one row per session ID. A patch sorts the output alphabetically. Its test passes. What happens when two sessions share a title?

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="docs/assets/review-replay-mobile-still.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/review-replay-still.png">
  <source media="(max-width: 600px)" srcset="docs/assets/review-replay-mobile.gif">
  <img src="docs/assets/review-replay.gif" alt="Animated review of the agenda fixture. With sessions 7:Demo and 9:demo, the baseline exports both IDs. The candidate drops ID 7." width="900">
</picture>

> **Changes needed.** The export loses session 7 when two titles differ only by case. The ordering test uses distinct titles, so it passes on both revisions.

A second candidate sorts the same input and preserves both IDs. The identical probe clears it. You can run both versions of this fixture locally. [Reproduce the finding](evals/README.md) · [See the expected outputs](evals/rubric.md)

## Install

### Codex

From a Codex CLI with plugin support, register this checkout as a local marketplace. Keep the checkout available as the plugin source.

```sh
git clone https://github.com/kg290/diffwren.git
cd diffwren
codex plugin marketplace add .
codex plugin add diffwren@validation
codex plugin list --marketplace validation --json
```

The listing should show `diffwren` installed and enabled.

### Claude Code

Run these commands in your terminal to register the GitHub marketplace and install Diffwren.

```sh
claude plugin marketplace add kg290/diffwren
claude plugin install diffwren@diffwren
claude plugin details diffwren
```

Start a fresh Claude Code session in the repository you want to review and enter `/diffwren:diffwren verify this before I open the PR`. Claude Code 2.1.318 also exposes the alias `/diffwren`. Both hosts use the same skill and references. For another host with Agent Skills support, copy the standalone skill directory into its skill discovery location. [Standalone skill](plugins/diffwren/skills/diffwren)

## Run a review

In the Codex composer, type **`@diffwren`**, select **Diffwren**, then add your request. You can also use the skill picker with **`/diffwren`**. Open a fresh chat if the picker hasn’t refreshed after installation.

| What you’re working on | What to ask |
| --- | --- |
| A local branch | `@diffwren verify this before I open the PR` |
| An existing pull request | `@diffwren verify <PR URL> against the issue and current target branch` |
| A handoff to a fresh reviewer | `Prepare a Diffwren handoff for this change` |

<details>
<summary><strong>What context reaches a fresh reviewer?</strong></summary>

The handoff gathers the original request, relevant maintainer clarifications, base and candidate revisions, working commands, fixture locations, and open questions from the sources available to the agent. It labels developer claims separately from observations. In one trial the packet recovered the agreed clipboard format and the GUI test route, and marked execution as pending.

A host that supports authorized delegation can pass the packet directly. Across disconnected chats, give the new reviewer the packet and access to the same checkout or PR. [Inspect the observed handoff](evals/rubric.md#observed-development-handoff)

</details>

## What it checks in your repository

<img src="docs/assets/review-path.jpg" width="1000" alt="Three illustrated steps. Read the rule, trace the caller, compare results.">

- **Read the rule.** What behavior did the maintainer agree to? Does this repo require a migration note, changelog entry, or particular check for this change?
- **Trace the caller.** Which command, application, saved record, or older reader actually consumes the changed output? Exercise that path with realistic data.
- **Compare results.** Run the candidate’s strongest test on the unfixed revision when feasible. Check why it fails. Use a separate probe for behavior the test never reaches.

The report gives a verdict of **ready for review**, **changes needed**, or **inconclusive**. It records what ran, how to reproduce confirmed findings, and which gaps could change the verdict. Diffwren leaves the implementation and existing tests alone and runs temporary probes in disposable copies. For enforced isolation, give the host a read-only source mount and writable scratch space. [Investigation guide](plugins/diffwren/skills/diffwren/references/investigation.md) · [Reporting guide](plugins/diffwren/skills/diffwren/references/reporting.md)

## How we evaluate it

**Can identical code be ready in one repository and incomplete in another?** Two independent reviewers received the same working agenda patch. Only the contribution rules differed.

<p align="center">
  <a href="evals/pre-pr.md"><img src="docs/assets/review-benchmark.svg" width="560" alt="Repository A requires a contributor release note, so the verdict was changes needed. Repository B assigns the note to maintainers after merge, so the verdict was ready for review."></a>
</p>

Both reviewers cited the applicable rule. You can prepare both repositories and repeat the trial. [Paired pre-PR benchmark](evals/pre-pr.md)

In a later open-PR trial, ten focused GUI tests passed on two Qt versions. An ordinary review verified cancelled and failed saves. Diffwren found that undoing an edit after saving could leave a tab marked saved, so closing it discarded the undo without a prompt. A replay on the base revision traced the defect to older code. [Fresh-chat comparison and reproduction](qa-runs/qt-tab-close.md)

| Inside the 0.6 benchmark | What the reviews established |
| --- | --- |
| **8 reviews across 4 public PRs** | In one dashboard, all three candidate unit tests passed. Both reviewers rendered the grid and found that a header could identify the wrong change. They reproduced it on the base revision too, establishing that it predated the patch. |
| **9 reviews across 3 controlled assignments** | Ordinary review and both Diffwren versions reached all three expected decisions. One candidate broke an older reader, one preserved compatibility, and one lacked evidence for a vendor-specific decision. |

These runs demonstrate reproducible findings and clean controls. The sample is too small to estimate how many bugs Diffwren catches in production or whether it outperforms ordinary review. [Methods, revisions, and results](qa-runs/0.6-verification-benchmark.md)

[All field reports](qa-runs/README.md) · [Report a missed bug](https://github.com/kg290/diffwren/issues/new?template=qa-feedback.md) · [Companion skill ideas](docs/proposed-skills.md) · [Contributing](CONTRIBUTING.md)
