# Diffwren

A portable agent skill for verifying an existing change before review. The Codex plugin packages the same [skill instructions](plugins/diffwren/skills/diffwren/SKILL.md). It uses the agent's existing repository and test tools and requires no service or runtime dependencies of its own.

## Install

From this directory, run the following commands with a Codex CLI that supports plugins. Keep the directory available as the local marketplace source.

```sh
codex plugin marketplace add .
codex plugin add diffwren@validation
```

For another host with Agent Skills support, copy the [diffwren skill directory](plugins/diffwren/skills/diffwren) into that host's skill discovery location.

## Use

In the Codex desktop composer, type `@diffwren` and select **Diffwren**, then add `verify this`. You can also type `/diffwren` and select the skill from the suggestions. If the current chat predates installation, try the picker in a fresh chat. In a development conversation you can also ask in plain language.

> Use diffwren to independently verify this change before review.

The skill gathers the original request, exact change under review, known test commands and relevant source pointers. It sends this compact context to a fresh reviewer when the host supports authorized delegation. Otherwise it verifies in the current conversation. To move between disconnected sessions, ask **“Prepare a diffwren handoff for this change”** and give the resulting packet to the reviewer with access to the same candidate.

The report leads with a review decision, then gives reproducible defects, verified requirements and remaining coverage gaps. Previously reported test results are identified separately from checks the reviewer ran.

The read-only boundary is an instruction to the agent. For enforced isolation, use the host's read-only mount or sandbox for the implementation and a separate writable scratch directory for probes. The plugin runs when the agent invokes the skill and has access only to context its host makes available.
