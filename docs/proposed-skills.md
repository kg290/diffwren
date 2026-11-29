# Choosing a Diffwren skill

**Available today — `diffwren`.** Use it when you want someone to challenge a change against the original request and the behavior of the surrounding project. The same skill can verify a local refactor, check a contribution before review, revisit a draft PR, or prepare a compact handoff for a fresh reviewer. [Installed skill](../plugins/diffwren/skills/diffwren/SKILL.md)

## Proposed companions

These ideas each answer a narrower question a contributor may have before requesting review. The names are proposals for future releases.

| Proposed skill | Contributor’s question | Deliverable |
| --- | --- | --- |
| **diffwren-recheck** | I addressed review feedback. Which findings can I mark resolved? | Replay the original failing input on the original and repaired revisions. Give each finding its own outcome and flag partial fixes. |
| **diffwren-test-audit** | I added a regression test. Would it have caught the original bug? | Show which assertion detects the original failure, what the test substitutes or skips, and which consumer remains untested. |
| **diffwren-reproduce** | Can a maintainer reproduce the issue my patch claims to fix? | A small input and command that reproduce the symptom on the base, a working control, and the relevant environment details. |
| **diffwren-upgrade** | Does my format change still work in this project’s supported rollout order? | Pass actual data between the supported writer and reader versions. Record what each side received and where a missing environment limits the decision. |

You can already request a recheck from the installed `diffwren` skill. Give it the earlier findings and the updated change. It replays the original triggers and identifies the findings you can close. The separate command name above is a proposal. [Recheck guidance](../plugins/diffwren/skills/diffwren/references/reporting.md#recheck-a-previous-report)

## References behind the guide

Pramod Dutta’s directory makes testing skills discoverable by task. Its catalog audit distinguishes successful installation from the quality of the instructions delivered. Diffwren applies that distinction by documenting its installed entry point separately from proposals and testing what a reviewer actually discovers. [QASkills directory](https://github.com/PramodDutta/qaskills) · [Catalog audit](https://github.com/PramodDutta/qaskills/blob/main/docs/audit/SKILLS-AUDIT-2026-06.md)

Petr Kindlmann’s collection includes a project-context skill and a controlled with/without-skills study that documents what each reviewer received. Diffwren uses a compact handoff for one contribution and records the inputs, controls, outcomes and limits of each benchmark. [QA Skills collection](https://github.com/petrkindlmann/qa-skills) · [Project-context skill](https://github.com/petrkindlmann/qa-skills/blob/main/skills/qa-project-context/SKILL.md) · [Comparison study](https://github.com/petrkindlmann/qa-skills/blob/main/docs/WITH-WITHOUT-2026-10-22.md)
