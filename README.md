# ![Diffwren](docs/assets/diffwren-cover.jpg)

**Independent QA for AI-generated code.** Give Diffwren a change and it follows that change into the workflows that use it. It compares the candidate with the baseline, runs probes in disposable copies, and returns a report a developer can reproduce.

[Install](#install) · [Run a review](#run-a-review) · [Field reports](qa-runs/README.md) · [Companion skill ideas](docs/proposed-skills.md)

[![Package and QA exercise checks](https://github.com/kg290/diffwren/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/kg290/diffwren/actions/workflows/check.yml)

## What it finds

In Music Blocks, all **172 Singer tests passed** after a change widened the pitch table. The reviewer followed a number from the table into the playback code and tried `setPitch(97)`, one past the last valid index.

| Baseline | Candidate | Verdict |
| --- | --- | --- |
| Treated 97 as a frequency and resolved it to G2, about 98 Hz. | Displayed C♯8 but used the playback frequency for C8, about 4,186 Hz. | **Changes needed.** The wider table exposed an existing boundary error on a previously working input. |

The report includes the exact handoff, both revisions, the commands and the second defect the reviewer reproduced. [Read the Music Blocks field report](qa-runs/musicblocks-1082.md)

## Install

From a Codex CLI with plugin support, clone the repository and register its local marketplace. Keep the checkout available as the marketplace source.

```sh
git clone https://github.com/kg290/diffwren.git
cd diffwren
codex plugin marketplace add .
codex plugin add diffwren@validation
codex plugin list --marketplace validation --json
```

The listing should show `diffwren` installed and enabled. On another host with Agent Skills support, copy the [standalone skill directory](plugins/diffwren/skills/diffwren) into its skill discovery location.

## Run a review

In Codex, type **`@diffwren`**, select **Diffwren**, then add your request. You can also type **`/diffwren`** and select the skill. If a chat was open during installation, open a fresh chat to see the updated picker.

| Starting point | What to ask |
| --- | --- |
| You just finished a change in a development chat | `@diffwren verify this before review` |
| You have a PR and a fresh chat | `@diffwren verify <PR URL>. Show what you recovered and what you ran.` |
| Another session will do the QA | `Prepare a Diffwren handoff for this change.` |

The development chat can supply details that exist only there, such as the path to a working fixture. Diffwren passes a compact packet to a fresh reviewer when the host supports authorized delegation. Otherwise it verifies in the current chat. For disconnected sessions, transfer the packet to a reviewer with access to the same inputs. [See what crossed a real handoff](evals/rubric.md#observed-development-handoff)

## How the reviewer works

1. **Recover the contract.** Pin the change, recover the original request, and distinguish observed facts from the implementer's assumptions.
2. **Follow a real consumer.** Trace the affected value into a caller, a saved record, a running application or a separately deployed reader. Choose an input that could pass the existing tests and still break that workflow.
3. **Compare the outcomes.** Exercise the candidate and baseline under equivalent conditions. Report **changes needed**, **ready for review** or **inconclusive**, with the observed behavior, reproduction steps and material gaps.

The skill directs the agent to preserve source, tests and fixtures. For enforced isolation, use the host's read-only mount or sandbox for the implementation and a separate writable location for probes. [Investigation guide](plugins/diffwren/skills/diffwren/references/investigation.md) · [Reporting guide](plugins/diffwren/skills/diffwren/references/reporting.md)

## How well does it work?

The 0.6 benchmark recorded **eight reviews across four real PRs** and **nine controlled reviews**. Diffwren and ordinary review both found a Buildbot setting that put rebuild links under the wrong change heading. In the controlled comparisons, ordinary review and both Diffwren versions caught the mixed-version failure, cleared the compatible candidate and withheld approval for a missing vendor receiver. The study established those outcomes for the tested cases. An advantage in overall bug detection remains unproven. [Read the benchmark](qa-runs/0.6-verification-benchmark.md)

| Explore the project | Start here |
| --- | --- |
| Run the verifier or take it to another agent | [Portable skill](plugins/diffwren/skills/diffwren/SKILL.md) · [Handoff guide](plugins/diffwren/skills/diffwren/references/handoff.md) |
| Repeat a blind comparison | [Evaluation fixtures and instructions](evals/README.md) · [Grading rubric](evals/rubric.md) |
| Read the evidence behind a release | [Field report index](qa-runs/README.md) |
| Report a miss or suggest a companion skill | [QA feedback](https://github.com/kg290/diffwren/issues/new?template=qa-feedback.md) · [Skill proposals](docs/proposed-skills.md) · [Contributing](CONTRIBUTING.md) |
