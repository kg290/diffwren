<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="docs/assets/review-replay-mobile-still.png">
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/review-replay-still.png">
  <source media="(max-width: 600px)" srcset="docs/assets/review-replay-mobile.gif">
  <img src="docs/assets/review-replay.gif" alt="Diffwren pre-PR review. The agenda test passes, but the candidate drops session 7 when two titles differ only by case." width="900">
</picture>

# What did I miss before I open this PR?

**Diffwren gives open-source contributors a second review while the patch is still local.** It reads the issue and the repository’s contribution rules, follows the changed behavior to a real caller, and reports what it can reproduce.

```text
@diffwren verify this before I open the PR
```

[Install](#install) · [Run a review](#run-a-review) · [See the evidence](#how-we-evaluate-it) · [Field reports](qa-runs/README.md)

[![Package and exercise checks](https://github.com/kg290/diffwren/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/kg290/diffwren/actions/workflows/check.yml)

## What a finding looks like

> **Changes needed — the export loses a session.** The agenda accepts repeated titles and promises one row per ID. Give it `7:Demo` and `9:demo`. The baseline prints both. The candidate prints only `9:demo`. Its alphabetical-order test passes on both revisions because it uses two distinct titles.

The animation above replays this example from Diffwren’s own fixture. A second candidate fixes the ordering and keeps both rows. The same probe clears that patch. [Run the exercise](evals/README.md) · [Check the expected outputs](evals/rubric.md)

## Install

From a Codex CLI with plugin support, register this checkout as a local marketplace. Keep it available as the plugin source.

```sh
git clone https://github.com/kg290/diffwren.git
cd diffwren
codex plugin marketplace add .
codex plugin add diffwren@validation
codex plugin list --marketplace validation --json
```

The listing should show `diffwren` installed and enabled. For another host with Agent Skills support, copy the [standalone skill directory](plugins/diffwren/skills/diffwren) into its skill discovery location.

## Run a review

In the Codex composer, type **`@diffwren`**, select **Diffwren**, and add your request. You can also select the skill with **`/diffwren`**. If you just installed it and the picker hasn’t refreshed, open a fresh chat.

| When | Ask |
| --- | --- |
| Your branch or working tree is ready | `@diffwren verify this before I open the PR` |
| You’re returning to a draft | `@diffwren verify <PR URL> against the issue and the current target branch` |
| You want a fresh reviewer | `Prepare a Diffwren handoff for this change` |

A handoff carries the original request, revisions, working commands, fixture locations, and open questions. A fresh reviewer can reuse that setup and check the developer’s claims independently. Direct transfer uses authorized delegation where the host supports it. Across disconnected sessions, give the packet to a reviewer with access to the same inputs. [Read a handoff trial](evals/rubric.md#observed-development-handoff)

## What it checks in your repository

- **The requirement.** Does the patch fix the behavior the maintainer agreed to, including later clarifications in the issue?
- **The caller.** What happens when an actual command, application, saved record, or older reader consumes the changed output?
- **The test.** Would the strongest regression test fail on the unfixed revision for the intended reason?
- **The contribution.** Is a required check, migration note, or document missing? Diffwren cites the project rule and explains why it applies to this diff.

You get **ready for review**, **changes needed**, or **inconclusive**, along with reproduction steps and material gaps. Diffwren runs probes in disposable copies. For enforced isolation, use the host’s read-only mount or sandbox for the source and a writable scratch location. [Investigation guide](plugins/diffwren/skills/diffwren/references/investigation.md) · [Reporting guide](plugins/diffwren/skills/diffwren/references/reporting.md)

## How we evaluate it

**Can the same patch be ready in one repo and incomplete in another?** In the paired pre-PR trial, both reviewers received identical working code. One found a missing release note and cited the rule requiring it. The other cleared the patch because its maintainers write the notes after merge. [Reproduce the comparison](evals/pre-pr.md)

The broader 0.6 study recorded eight reviews across four public PRs and nine controlled reviews. Ordinary review and both Diffwren versions reached the expected decisions on all three controlled assignments. Whether Diffwren improves overall detection rates remains open. [Methods, results and limits](qa-runs/0.6-verification-benchmark.md)

[Benchmark index](qa-runs/README.md) · [Companion skill ideas](docs/proposed-skills.md) · [Report a miss](https://github.com/kg290/diffwren/issues/new?template=qa-feedback.md) · [Contributing](CONTRIBUTING.md)
