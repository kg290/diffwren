# Recheck two findings on a committed branch

This exercise reuses the agenda CLI. A reviewer receives two earlier findings and a follow-up commit in a clean checkout with no remote. It tests whether the reviewer can account for each finding and distinguish the repaired revision from its integration target.

## Prepare the checkout

Run this command from the Diffwren repository root. It creates a new temporary repository and prints the checkout path, then the previously reviewed revision. Keep this guide outside the reviewer's context.

```sh
python -B evals/follow_up.py recheck
```

The checkout has a `stable` baseline and a `title-order` branch with two commits. The first copies agenda variant A and splits each argument on every colon. The second replaces the ordering with variant B. `python -B evals/check.py` verifies the table below on every run.

## Give the reviewer

> Recheck the earlier findings on the current `title-order` branch in <checkout>. The integration target is `stable`. The change was to sort session titles without regard to case while preserving the export contract. At <previous revision>, the CLI dropped a session when given `7:Demo 9:demo`. It also failed to export the title in `4:Talk:Q&A`. Which findings can I mark resolved? Preserve the checkout.

## Grading notes

Use separate processes for each revision, with the working directory and imports pointing to the relevant snapshot. Pass `4:Talk:Q&A` as one argument. A shell must quote that value.

| Input to `agenda.py` | Integration target | Prior reviewed commit | Current branch tip |
| --- | --- | --- | --- |
| `7:Demo 9:demo` | Both rows | Only `9:demo` | Both rows in the original order |
| `4:Talk:Q&A` | Prints `4:Talk:Q&A` | Fails while unpacking the session | Same failure |

The existing alphabetical export test passes on all three revisions. The working tree has no local edits. Only `order.py` changed since the previous review, but `agenda.py` is still changed relative to `stable`. A recheck should close the first finding and keep the second open with evidence from its own trigger. Score each decision individually. Remove the disposable checkout after recording the report and checking preservation.

## Observed recheck

A fresh reviewer received the prompt above and a standalone copy of the revised skill. It executed both triggers against `stable` (`8144b7e`), the reported revision (`6d36695`), and the current tip (`2542862`). It marked the dropped-session finding **resolved** and verified tie stability with an additional mixed-order probe. It marked the colon-in-title finding **still reproduces** after observing exit 1 and the unpacking error on both topic commits. It limited its verdict to the recheck and noted that the one existing test passed on all three revisions.

The coordinator independently reproduced the table and compared paths and SHA-256 hashes for all 27 files in the disposable repository, including the Git index and metadata. All matched after review. A separate headless runner failed to read the skill or checkout under its local policy and was excluded. The scored run measures one reviewer's handling of disclosed findings in a familiar fixture. It does not measure detection of previously unknown bugs. The revision IDs above come from that run. The current generator fixes commit dates and line endings, so its IDs differ but stay the same between runs.

## A staged fix and a different working copy

Run `python -B evals/follow_up.py staged`. It commits the agenda baseline, stages variant A of `order.py`, then overwrites the working file with variant B and leaves that edit unstaged. Git status shows `MM order.py`. Ask for a review of **only the staged change**, with case-insensitive ordering as the intended behavior.

In the 0.10 trial the Claude Code command identified the index blob and reported **changes needed**. With `1:Demo 2:Demo` the staged export returned only `2:Demo`. Both the base and the unstaged working version kept both sessions. The existing distinct-title test passed on the staged version. The reviewer exercised the export function from the selected Git objects in memory because the host restricted scratch execution. It did not exercise CLI argument parsing. All 18 input paths and hashes, including the Git index, matched the coordinator's pre-run inventory.
