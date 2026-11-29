# Choose a Diffwren skill

The plugin ships five read-only skills. Choose the one whose answer you need. A normal pre-PR review starts with `@diffwren verify this` in Codex or `/diffwren:diffwren verify this` in Claude Code. You can invoke a focused skill directly without first running the general review.

| Skill | Example request | What to give it |
| --- | --- | --- |
| [diffwren](../plugins/diffwren/skills/diffwren/SKILL.md) | “Verify my staged change before I open the PR.” | The change and intended behavior. The reviewer can collect an available development handoff, follow callers and exercise the paths that could change the verdict. |
| [diffwren-reproduce](../plugins/diffwren/skills/diffwren-reproduce/SKILL.md) | “My patch fixes registrations missing from the agenda export. Can a maintainer reproduce the original bug without it?” | The issue or symptom, the unfixed revision and the affected release if known. The reviewer narrows the input, checks a working control and returns the replay it actually ran. |
| [diffwren-test-audit](../plugins/diffwren/skills/diffwren-test-audit/SKILL.md) | “My new import test passes. Would it catch the original bug, and does it protect our existing reader?” | The regression claim, faulty and working snapshots, and the test if known. The reviewer holds the test fixed across revisions and distinguishes its evidence from extra caller probes. |
| [diffwren-upgrade](../plugins/diffwren/skills/diffwren-upgrade/SKILL.md) | “Stations update independently. Can either version read the other's export?” | The versions and any release-order or format commitments. The reviewer passes the writer's actual data to the reader and records the values that survive each required direction. |
| [diffwren-recheck](../plugins/diffwren/skills/diffwren-recheck/SKILL.md) | “I pushed a repair. Which items in the earlier report can I close?” | The findings, a pointer to the earlier revision if available, and the repair. The reviewer replays each trigger and returns a closure decision with evidence. |

In Codex, open the skill picker and select the named entry. In Claude Code, use the full command, such as `/diffwren:diffwren-recheck`, followed by the request. A standalone install receives just the selected directory. The skills work independently and can report an inconclusive result when a required input or environment is unavailable.

The [companion exercises](../evals/companions.md) show what four fresh reviewers received and what they established.

## References behind the guide

Pramod Dutta’s directory makes testing skills discoverable by task. Its catalog audit distinguishes successful installation from the quality of the instructions delivered. Diffwren checks both package discovery and what a reviewer actually finds. [QASkills directory](https://github.com/PramodDutta/qaskills) · [Catalog audit](https://github.com/PramodDutta/qaskills/blob/main/docs/audit/SKILLS-AUDIT-2026-06.md)

Petr Kindlmann’s collection includes a project-context skill and a controlled with/without-skills study that documents what each reviewer received. Diffwren uses a compact handoff for one contribution and records the inputs, controls, outcomes and limits of each benchmark. [QA Skills collection](https://github.com/petrkindlmann/qa-skills) · [Project-context skill](https://github.com/petrkindlmann/qa-skills/blob/main/skills/qa-project-context/SKILL.md) · [Comparison study](https://github.com/petrkindlmann/qa-skills/blob/main/docs/WITH-WITHOUT-2026-10-22.md)
