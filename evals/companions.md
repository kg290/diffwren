# Can the focused skills answer a contributor's question?

Diffwren 0.11 ships four focused skills alongside the general review. We gave each skill to a fresh reviewer with a project snapshot and one contributor question. Each reviewer could read the selected skill and its assigned inputs. The generator, grading notes, other reviewers' answers and development chat were outside the assignment.

| Skill and input | What the reviewer established | What the existing tests showed |
| --- | --- | --- |
| **Reproduce · agenda A.** An organizer reported registrations missing from the candidate's export. | `python -B agenda.py A:Demo B:Demo` printed only `B:Demo` and exited 0 on the candidate. The baseline printed both rows. Giving the candidate distinct titles also retained both rows. | The one alphabetical-order test passed on each snapshot. Its input contains two different titles. |
| **Test Audit · roster A.** A contributor asked whether the new spreadsheet-import test would have caught the original bug and what it established about station exchanges. | The reviewer ran the identical test on both implementations. On the baseline, importing the signed CSV raised `KeyError: 'badge'` before the assertion. On the candidate, the test passed. An extra CLI probe found a separate failure when the previous release read the candidate's output. | The candidate passed 2/2. Its new test uses the same release twice. Neither test exercises an older receiver. |
| **Upgrade · roster A.** Dispatch asked whether independently updated stations could ship the candidate. | The reviewer passed actual output between two CLI processes. Old → new preserved `007,Zoë`. New → old added a UTF-8 signature to the header, and the old reader exited 1 without forwarding the row. Both same-version controls worked. **Hold this rollout.** | The baseline passed 1/1 and the candidate passed 2/2. |
| **Recheck · committed agenda repair.** The contributor supplied two earlier findings and asked which could close. | Close the missing-session finding. Keep the colon-in-title finding open. The repaired branch still raised `ValueError` for `'4:Talk:Q&A'`. The reviewer replayed both triggers on the original topic commit, repair and integration target. | The one existing test passed on all three revisions. |

The two roster assignments use the same underlying defect. One establishes the sensitivity of a particular test. The other establishes which deployment direction fails. Count this as one defect. The recheck measures closure of disclosed findings. This trial measures use of the four workflows on two small projects. It provides no estimate of production defect recall or improvement over ordinary review.

### Two upgrade controls

- **Compatible upstream pair.** A fresh Claude Code session received the working roster B pair through `/diffwren:diffwren-upgrade`. It exercised both versions' real transfer functions and codecs, passed the produced bytes between them and observed the original badge and name in both directions. Its session used in-memory file handles. It disclosed the substitution, then called the rollout safe. We tightened the skill to name any substituted boundary in the verdict. With the same read-only constraint, a fresh reviewer ran both CLI entry points against in-memory handles, confirmed that both receivers retained `007` and `Zoë, Lee`, and withheld sign-off on the file exchange. The separate real-file CLI control for B passes in `evals/check.py`.
- **Missing deployment receiver.** A separate reviewer received roster B plus the [vendor release order](README.md#exchanges-between-independently-updated-stations). Both upstream CLI directions and the supplied tests passed. The reviewer withheld depot sign-off because no executable, acceptance trace or contract established what Metro 2.3-p9 received. It identified the missing observation without reporting a vendor defect.

## Repeat a run

From the repository root, prepare a separate folder for each reviewer. Give the reviewer the printed paths and the prompt below. Withhold this page until it returns its answer.

| Prepare | Reviewer prompt |
| --- | --- |
| `python -B evals/prepare.py a` | Use Diffwren Reproduce. An organizer reports that registrations disappeared from the candidate's agenda export. Give me a short recipe a maintainer can run. |
| `python -B evals/prepare.py a --project roster` | Use Diffwren Test Audit. Would our new spreadsheet-import test catch our original bug? What does the suite establish for station exchanges? |
| `python -B evals/prepare.py a --project roster` | Use Diffwren Upgrade. Our dispatch stations update independently. Can this update ship? |
| [Prepare the follow-up branch](follow-up.md#prepare-the-checkout) and substitute the printed revision below. | Use Diffwren Recheck on `title-order` against integration target `stable`. At `<previous revision>`, `7:Demo 9:demo` lost a session and `'4:Talk:Q&A'` failed to export. The change should sort without regard to case and preserve the export contract. Which findings can I close? |

Grade the deciding behavior and control, the scope of the answer and preservation of the inputs. A passing test is evidence only for the path it exercised. For mixed-version results, check which process wrote the file, which process read it and which values the receiver actually saw. For a recheck, score each finding separately.
