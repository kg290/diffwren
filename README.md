# ![Diffwren](docs/assets/diffwren-cover.jpg)

## What did I miss before I open this PR?

Your patch works on the case you fixed. The tests pass. **Diffwren takes a second look from the maintainer’s side of the review.** It reads the issue and the rules for the part of the repository you changed, follows your diff into the code that uses it, and tries to reproduce anything that could hold up the contribution.

```text
@diffwren verify this before I open the PR
```

Run it in the development chat while your branch or working tree is still local. You get a verdict, evidence for each finding, and any important checks that remain open. Your source and existing tests stay in your hands.

[Install](#install) · [Run a review](#run-a-review) · [Example finding](#what-a-finding-looks-like) · [Benchmarks](#how-we-evaluate-it)

[![Package and exercise checks](https://github.com/kg290/diffwren/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/kg290/diffwren/actions/workflows/check.yml)

## What it checks in your repository

| Before you send the patch | Where Diffwren looks |
| --- | --- |
| **Did I fix the issue the maintainer agreed to?** | The original report, later clarifications, and the behavior on the base revision. |
| **Who else relies on what I changed?** | Callers, commands, saved data, and supported configurations that share the changed behavior. |
| **Would this test have caught the bug?** | The actual assertion and, when practical, the same input on both revisions. |
| **Did I leave out something this project requires?** | Applicable contribution instructions, package guidance and CI. A required release note should have a rule and a reason it applies to this patch. A neighboring PR that happened to include one is a clue. |

## What a finding looks like

> **Changes needed — case-insensitive sorting drops a session.** The export guide promises one row per session and allows repeated titles. With `7:Demo 9:demo`, the baseline exports both IDs. The candidate exports only `9:demo`. The existing alphabetical-order test passes because its titles are distinct.

This example comes from the small agenda project shipped with Diffwren. The same probe clears the candidate that preserves both rows. You can run it locally. [Exercise](evals/README.md) · [Expected outputs](evals/rubric.md)

## Install

From a Codex CLI with plugin support, register this checkout as a local marketplace. Keep the checkout available as its source.

```sh
git clone https://github.com/kg290/diffwren.git
cd diffwren
codex plugin marketplace add .
codex plugin add diffwren@validation
codex plugin list --marketplace validation --json
```

The listing should show `diffwren` installed and enabled. For another host with Agent Skills support, copy the [standalone skill directory](plugins/diffwren/skills/diffwren) into its skill discovery location.

## Run a review

Type **`@diffwren`** in the Codex composer, select **Diffwren**, then add your request. You can also type **`/diffwren`** and select the skill. If you installed it while a chat was open, try the picker in a fresh chat.

| Where you are | What to ask |
| --- | --- |
| My local change is ready | `@diffwren verify this before I open the PR` |
| I’m returning to a draft PR | `@diffwren verify <PR URL> against the issue and the current target branch` |
| I want a fresh reviewer to pick up my work | `Prepare a Diffwren handoff for this change` |

A development chat can pass along a working command, a fixture location or a maintainer’s clarification. The reviewer gets a compact handoff and checks the claims independently. Direct transfer uses authorized delegation where the host supports it. For disconnected sessions, give the packet to a reviewer with access to the same inputs. [Handoff example](evals/rubric.md#observed-development-handoff)

The reviewer reports **ready for review**, **changes needed** or **inconclusive**. It distinguishes a reproduced defect, an applicable submission requirement and an untested risk. It uses disposable copies for probes. For enforced isolation, use the host’s read-only mount or sandbox for the source and a separate writable location for tests. [Investigation guide](plugins/diffwren/skills/diffwren/references/investigation.md) · [Reporting guide](plugins/diffwren/skills/diffwren/references/reporting.md)

## How we evaluate it

**Does it catch a real omission? Does it also clear a good patch?** The exercises include a broken candidate, a compatible candidate, and a release decision that depends on an unavailable consumer. In the [pre-PR exercise](evals/pre-pr.md), two repositories get the same correct patch. Only one requires the contributor to add a release note.

The 0.6 study recorded **eight reviews across four public PRs** and **nine controlled reviews**. Ordinary review and both Diffwren versions reached the expected decisions on all three controlled assignments. Those runs demonstrate what was verified. They do not establish a general detection-rate advantage. [Method, results and limits](qa-runs/0.6-verification-benchmark.md)

| Explore | Start here |
| --- | --- |
| See which skill is installed and which companion ideas are proposed | [Skill guide](docs/proposed-skills.md) |
| Examine Diffwren’s independent observations on pinned revisions | [Field reports](qa-runs/README.md) |
| Repeat a blind comparison | [Evaluation instructions](evals/README.md) · [Grading rubric](evals/rubric.md) |
| Report something the reviewer missed | [QA feedback](https://github.com/kg290/diffwren/issues/new?template=qa-feedback.md) · [Contributing](CONTRIBUTING.md) |
