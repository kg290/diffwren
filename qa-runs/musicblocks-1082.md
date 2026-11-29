# Diffwren trial on Music Blocks PR #1082

Diffwren independently reviewed a public contribution to Sugar Labs’ Music Blocks v4 repository. The results below describe the pinned revision tested in that review. [Upstream repository](https://github.com/sugarlabs/musicblocks-v4) · [Pull request](https://github.com/sugarlabs/musicblocks-v4/pull/1082) · [Original issue](https://github.com/sugarlabs/musicblocks-v4/issues/1054)

## Context the reviewer received

The host started a fresh reviewer without the parent conversation and passed the following message. Workstation-specific paths in this published copy are replaced with placeholders. The host assembled the handoff from the issue, live PR metadata, local checkout and development setup. The plugin supplies the instructions for this process. The host supplies access to those sources.

> Use the installed Diffwren skill at <installed skill>/SKILL.md to independently verify https://github.com/sugarlabs/musicblocks-v4/pull/1082. Your development handoff follows.
>
> Task: Issue #1054 asks for a note above E7 to resolve to its own frequency and for table size to match the configured octave count. The PR includes setter and table changes alongside tests.
>
> Target facts: kg290’s open PR, base/merge-base abb82c96961058eef2083dccde99d2924acf4f4d, head 91332f197f16cf7b23b015a7ff91fb2009b31074. <source checkout> has these objects and node_modules; checkout is at head and already has untracked .serena/. Changed paths modules/singer/src/core/temperament.ts and modules/singer/src/core/tests/temperament.test.ts. Local build/local/env.ps1 identifies Node 24 and caches; avoid sourcing it in the original because it writes there. Use a disposable snapshot for tests; workspace scratch <scratch directory> is available to create, or your own temp. Preserve original state. Check the project instructions.
>
> Prior claims: At this head, PR author reports npm run test 1,751 passed, 5 TODOs, 172 Singer tests, plus successful npm run check/build. Repository-wide lint reportedly failed under modules/engine.old. PR says merge on hold until linked prerequisites. No fresh execution results included. Independently derive expectations, inspect callers, run relevant existing tests and realistic probes, check attribution on base vs candidate. Report commands, observed results, coverage limits and precise source locations. No edits or comments on PR. Do not delegate further.

## QA result

**Changes needed on `91332f19`.** The two cases requested in #1054 pass. Two callers mishandle values in the widened pitch range.

| Reproduction | Expected | Observed and attributed cause |
| --- | --- | --- |
| On a default `CurrentPitch`, call `setPitch(97)`. | With valid indices 0 through 96, 97 should take the frequency path. On the base it resolved to G2 at 97.999 Hz. | The candidate records index 97 and names C♯8, but its playback frequency is C8 at 4186.010 Hz. The existing comparison accepts an index equal to the table length. The PR moves this boundary onto a previously working input. [Integer dispatch](https://github.com/sugarlabs/musicblocks-v4/blob/91332f197f16cf7b23b015a7ff91fb2009b31074/modules/singer/src/core/currentPitch.ts#L134-L148) |
| Set the temperament to ten octaves, generate `equal`, and pass its exact A9 frequency (14,080.002 Hz) to its nearest-note lookup. | The lookup should return A9 at index 117. | It returns index 0. With that temperament, `CurrentPitch.setPitch(frequency)` resolves to C0 at 16.3516 Hz and `frequencyToPitchOctaveCents(frequency)` throws. A pre-existing 10,000 Hz initial distance causes the search to exit at its first entry. The PR makes A9 reachable with the default tuning. [Nearest-note search](https://github.com/sugarlabs/musicblocks-v4/blob/91332f197f16cf7b23b015a7ff91fb2009b31074/modules/singer/src/core/temperament.ts#L320-L337) |

### Checks the reviewer executed

- Used disposable Git snapshots, Node 24.22.3 and Vitest 4.1.11. The focused temperament file passed 51 tests, all included in the 172 passing Singer tests. Three runtime test files passed another 27.
- Ran the candidate's two issue tests against the base. Three configured octaves yielded 12 entries on the base and 37 on the candidate. A7 yielded 2637.021 Hz on the base and approximately 3520 Hz on the candidate.
- Exercised the runtime's `playNote` path. F7, A7, B7 and C8 produced distinct events on the candidate. The base clamped all four to E7. Corresponding entries doubled across octaves in all five built-in temperament tables. [Runtime caller](https://github.com/sugarlabs/musicblocks-v4/blob/91332f197f16cf7b23b015a7ff91fb2009b31074/modules/runtime/src/execution/external-function-registry.ts#L150-L165)
- Checked adjacent generators on both snapshots. For example, `generateEqualTemperament(12)` ended at E7 with 89 entries on both. The upstream issue discusses follow-up work for those paths. [Scope discussion](https://github.com/sugarlabs/musicblocks-v4/issues/1053#issuecomment-6609150692)

The reviewer removed its snapshots and verified that the checkout status and hashes of its two pre-existing untracked files matched the initial state. The full monorepo suite, lint, typecheck, build and browser audio were outside this run.
