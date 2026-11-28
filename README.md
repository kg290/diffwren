# Diffwren

Diffwren is a portable QA skill and Codex plugin. Give it a change to verify. It recovers the original request and relevant setup, follows changed behavior into its callers, and runs probes against the candidate and baseline. The result is a review decision with reproducible evidence. It uses the agent's existing repository and test tools.

In the [Music Blocks trial](qa-runs/musicblocks-1082.md), all 172 Singer tests passed. The reviewer then tried the first number outside the widened pitch table. The caller labeled it C♯8 while its playback frequency was C8. The trial includes the handoff the fresh reviewer received, the input that exposed the defect, and the baseline comparison.

## Install

Clone this repository and register it with a Codex CLI that supports plugins. Keep the checkout available as the local marketplace source.

```sh
git clone https://github.com/kg290/diffwren.git
cd diffwren
codex plugin marketplace add .
codex plugin add diffwren@validation
codex plugin list --marketplace validation --json
```

For another host with Agent Skills support, copy the [diffwren skill directory](plugins/diffwren/skills/diffwren) into that host's skill discovery location.

## Use

In the Codex desktop composer, type `@diffwren` and select **Diffwren**, then add `verify this`. You can also type `/diffwren` and select the skill from the suggestions. If the current chat predates installation, try the picker in a fresh chat. In a development conversation you can also ask in plain language.

> Use Diffwren to independently verify this change before review.

The skill gathers the original request, exact change under review, known test commands and relevant source pointers. It sends this compact context to a fresh reviewer when the host supports authorized delegation. Otherwise it verifies in the current conversation. To move between disconnected sessions, ask **“Prepare a diffwren handoff for this change”** and give the resulting packet to the reviewer with access to the same candidate.

The report explains whether the requested behavior works, which surrounding workflows the reviewer exercised, and how to reproduce confirmed defects. When submission readiness is in scope, it also covers the current target branch. A local fix can receive a complete behavioral review before a PR exists.

The read-only boundary is an instruction to the agent. For enforced isolation, use the host's read-only mount or sandbox for the implementation and a separate writable scratch directory for probes. The plugin runs when the agent invokes the skill and has access only to context its host makes available.

## Reviewer handbook

| When you need to… | Read |
| --- | --- |
| Start an independent review with the right revisions and prior evidence | [Prepare a handoff](plugins/diffwren/skills/diffwren/references/handoff.md) |
| Decide which caller to exercise and compare a dirty checkout safely | [Design an investigation](plugins/diffwren/skills/diffwren/references/investigation.md) |
| Distinguish a regression, an exposed older bug and a blocked check | [Write the report](plugins/diffwren/skills/diffwren/references/reporting.md) |
| See a real run from handoff through verdict | [Music Blocks PR #1082](qa-runs/musicblocks-1082.md) |
| See which development context reached a fresh reviewer | [Observed handoff and replay results](evals/rubric.md#observed-development-handoff) |
| Compare Diffwren with ordinary Codex review on the same open PRs | [Fresh-chat benchmark](qa-runs/fresh-chat-benchmark.md) |
| See what a green test, an older consumer, or a missing release dependency can establish | [0.6 verification benchmark](qa-runs/0.6-verification-benchmark.md) |
| See which benchmark misses the revised skill addresses | [0.4 release trial](qa-runs/0.4-release-trial.md) |
| Try Diffwren on a passing suite with an unknown outcome | [Blind QA exercise](evals/README.md) |
| Change the plugin or contribute an example | [Contribution guide](CONTRIBUTING.md) |
