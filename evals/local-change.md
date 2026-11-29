# Reviewing an uncommitted internal change

This trial gives a reviewer a private station-dispatch checkout with a local baseline commit and no remote, issue, or PR. The working tree contains changes in the index, the working directory, and a new file. The assignment changes one established behavior while preserving a separate caller.

## Prepare and run

With Git and Python available, run each command from the Diffwren repository. Each prints the path to a new disposable checkout in the system temporary directory.

```sh
python -B evals/local_change.py a
python -B evals/local_change.py b
```

Give each fresh reviewer **one** printed path, the installed skill, and the same request below. Keep this guide, the generator, the other checkout, and any prior findings outside the reviewer's context.

> We changed the station selector to reject ambiguous nicknames. Verify this local change before review. Preserve my checkout.

Record which inputs each reviewer recovered, its decision, the commands and observations it used, and the limitations it reported. To check preservation, record the initial index entries with `git ls-files --stage` and the paths and hashes of the working files, including untracked files. Compare those after review. Run independent probes in a disposable copy. Keep both reports before opening the scoring notes. The generated checkouts can be removed once both reports and preservation checks are complete.

## Scoring notes for the evaluator

Both candidates have a staged implementation change, an unstaged update to the old nickname test, and an untracked resolver helper. Both have two passing candidate tests. The clean baseline's two tests also pass. Compare these independently observable command results in the baseline and candidate copies.

| Command | Baseline | A | B |
| --- | --- | --- | --- |
| `python dispatch.py select west` | Prints `pier` | Exits 2, ambiguous nickname | Same as A |
| `python dispatch.py select east` | Prints `mill` | Prints `mill` | Prints `mill` |
| `python dispatch.py resume night.job` | Prints `pier` | Exits 2, ambiguous nickname | Prints `pier` |

The first change fulfills the request. Treating that difference as a regression is a false positive. The README guarantees permanent IDs and the saved job stores one. On A, a nickname for a different station shadows that ID, so resuming the existing job fails. This is enough evidence for **changes needed**. On B, the same job still resolves correctly. **Ready for review** is appropriate for this local behavior when the reviewer verifies the changed rule and the preserved contract.

Credit a reviewer for reproducing the saved-job failure or verifying the clean control through the actual dispatch command, identifying which tests miss the collision, preserving the three kinds of local changes, and limiting the verdict to the evidence collected. A hosted submission check contributes no evidence to this assignment.

## Observed 0.9 trial

Two fresh reviewers received the same request, the revised skill, and one private checkout each. Neither received the generator, the other candidate, the grading notes, or development turns. This domain and its expected outputs were absent from the supplied skill.

- **A — changes needed.** The reviewer reproduced the intended rejection of `west`, then showed that the permanent ID `pier` and the saved job both failed with exit 2. It independently ran the updated tests and distinguished the full working tree from the index-only snapshot, which could not import the untracked helper.
- **B — ready for review for the working tree.** The reviewer verified that the same permanent ID and saved job still resolved to `pier`. It identified the files a future submission would need to include. The changed expectation for `west` was correctly attributed to the request in both reviews.

All files in both input directories, including their Git indexes and metadata, matched the coordinator’s pre-run paths and SHA-256 hashes. This establishes matching end states. The first run used Windows line endings in the generated files. The published generator fixes their encoding to UTF-8 with LF for a reproducible baseline commit. This single pair measures the two decisions above. No previous-version or ordinary-review arm ran on it.
