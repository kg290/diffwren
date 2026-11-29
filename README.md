<p align="center">
  <img src="docs/assets/field-cover.jpg" width="1000" alt="Diffwren. A rust-colored wren inspects the added and removed lines of a patch.">
</p>

<h1 align="center">What did my tests miss?</h1>

<p align="center">Diffwren is an independent, read-only pre-PR check for code changes.<br>Before you open or update a pull request, it follows the change through the project and tries to reproduce what could break.</p>

<p align="center">
  <a href="evals/pre-pr.md"><img src="docs/assets/git-trial.svg" alt="Git — see the pre-PR trial"></a>
  <a href="evals/README.md"><img src="docs/assets/python-exercises.svg" alt="Python — run the exercises"></a>
  <a href="https://github.com/kg290/diffwren/actions/workflows/check.yml"><img src="https://github.com/kg290/diffwren/actions/workflows/check.yml/badge.svg?branch=main" alt="Live status of package and exercise checks"></a>
</p>

<p align="center"><a href="#codex"><strong>Codex</strong></a> · <a href="#claude-code"><strong>Claude Code</strong></a> · <a href="#choose-a-skill">Five skills</a> · <a href="#what-a-finding-looks-like">Watch a review</a> · <a href="#how-we-evaluate-it">Benchmarks</a> · <a href="qa-runs/README.md">Field reports</a></p>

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

The listing should show `diffwren` installed and enabled. Now open the project containing the change you want reviewed in Codex. The Diffwren clone above is the plugin source.

### Claude Code

Run these commands in your terminal to register the GitHub marketplace and install Diffwren.

```sh
claude plugin marketplace add kg290/diffwren
claude plugin install diffwren@diffwren
claude plugin details diffwren
```

Start a fresh Claude Code session in the repository you want to review and enter `/diffwren:diffwren verify this before I open the PR`. The plugin installs all five skills on either host. For another Agent Skills host, copy the directory for the skill you want into its discovery location. [Portable skill directories](plugins/diffwren/skills)

## Choose a skill

Each skill answers one question a contributor may have before opening or updating a pull request.

| Your question | Select this skill | What you get |
| --- | --- | --- |
| Is my change ready for review? | **diffwren** | A verdict grounded in the original task, affected callers and executed checks. |
| Does the bug my patch fixes reproduce without it? | **diffwren-reproduce** | A short replay on the unfixed build, with expected output, actual output and a control a maintainer can rerun. |
| Would my test have caught the original bug? | **diffwren-test-audit** | Evidence of what the same test catches on each revision and which consumer it misses. |
| Can old and new versions exchange or reopen this data? | **diffwren-upgrade** | A compatibility result for each direction the project supports, using actual writer output. |
| I pushed a repair. Which findings can I close? | **diffwren-recheck** | A decision for each earlier finding after replaying its original trigger on the repair. |

In Codex, select the skill by name in the composer. In Claude Code, enter `/diffwren:` followed by the skill name. For example, `/diffwren:diffwren-test-audit would this test catch the original failure?` [Invocation examples and inputs for each skill](docs/skills.md)

## Run a review

In the Codex composer, type **`@diffwren`**, select **Diffwren**, then add your request. You can also use the skill picker with **`/diffwren`**. Open a fresh chat if the picker hasn’t refreshed after installation.

If the original task is already in the development chat, “verify this change” is enough to start. In a fresh chat, give the reviewer the change to examine and the behavior you expect. For example: `@diffwren review my branch against stable. Cancelling an import should leave the existing records intact.`

| What you’re working on | What to ask |
| --- | --- |
| A local change in progress | `@diffwren verify my working changes against the original request` |
| Changes selected for the next commit | `@diffwren verify only what I staged` |
| A repair after review | `@diffwren recheck the findings in this report on the updated branch. Which can I close?` |
| A finished open-source contribution | `@diffwren verify this before I open the PR` |
| An existing pull request | `@diffwren verify <PR URL> against the issue and current target branch` |
| A development chat with useful setup history | `Use Diffwren to hand this change to a fresh reviewer and return its findings` |
| A packet for another session | `Prepare a Diffwren handoff for this change` |

For a follow-up, include the earlier report or a pointer the reviewer can open. You get an outcome for each finding, with the revision and observation that support it. [Example with one repaired finding and one still open](evals/follow-up.md#observed-recheck)

<details>
<summary><strong>What context reaches a fresh reviewer?</strong></summary>

Start in the development chat to reuse what it learned. The agent assembles the original request, relevant decisions, revisions or working changes, commands, fixture locations, and open questions from the sources it can access. A host with authorized delegation can send that packet to a fresh reviewer. In a rehearsal-scheduling trial, the packet carried the location of an external replay and the command to run it. The reviewer used both to reproduce a timing error despite a green suite. [Read the development-to-QA trial](evals/rubric.md#observed-development-handoff)

A chat started independently can recover context from the repository, a supplied issue or PR, and other sources its host exposes. Session-only details need a handoff when the new chat cannot access them. Give that reviewer the packet and access to the review inputs. The reviewer distinguishes previous test claims from checks it runs itself.

</details>

## What it checks in your repository

<img src="docs/assets/review-path.jpg" width="1000" alt="Three illustrated steps. Read the rule, trace the caller, compare results.">

- **Read the rule.** What did the original task promise? Check the relevant contracts, documentation, and assumptions held by other parts of the project. For an upstream contribution, include applicable maintainer decisions and contribution rules.
- **Trace the caller.** Which command, application, saved record, or older reader actually consumes the changed output? Exercise that path with realistic data.
- **Compare results.** Run the candidate’s strongest test on the unfixed revision when feasible. Check why it fails. Use a separate probe for behavior the test never reaches.

The report gives a verdict of **ready for review**, **changes needed**, or **inconclusive**. It records which requirements were verified, the consumers examined, what ran, how to reproduce confirmed findings, and which uncertainties could change the decision.

Diffwren only reviews. A report describes each failure and its evidence and leaves the fix to you. Diffwren instructs the agent to preserve the implementation and existing tests, run temporary probes in disposable copies, and check the original state afterward. The host controls write permissions. For enforced isolation, use a read-only source mount, writable scratch space, and disposable copies of any data the tests touch. [Investigation guide](plugins/diffwren/skills/diffwren/references/investigation.md) · [Reporting guide](plugins/diffwren/skills/diffwren/references/reporting.md)

## How we evaluate it

**Do passing tests hide a regression in a local change?** Two reviewers received private working trees with no remote. Both candidates correctly rejected ambiguous station nicknames. Only one also rejected a permanent ID stored in an existing job. The reviewers reproduced the failure on that candidate and cleared the working control. [Local change trial and reproduction](evals/local-change.md#observed-09-trial)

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

The agenda and roster exercises measure how reviewers apply familiar guidance. Real-PR comparisons record what each reviewer actually found. The sample is too small to estimate how many bugs Diffwren catches in production or whether it outperforms ordinary review. [Methods, revisions, and results](qa-runs/0.6-verification-benchmark.md)

[All field reports](qa-runs/README.md) · [Report a missed bug](https://github.com/kg290/diffwren/issues/new?template=qa-feedback.md) · [Skill catalog](docs/skills.md) · [Contributing](CONTRIBUTING.md)

Diffwren is distributed under the [MIT License](LICENSE).
