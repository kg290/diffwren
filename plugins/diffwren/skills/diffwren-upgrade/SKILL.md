---
name: diffwren-upgrade
license: MIT
description: Verify that an existing format, protocol or migration change preserves data across supported version transitions. Use to check a rolling upgrade, an older reader or writer, or a candidate opening previously saved data.
---

# Diffwren Upgrade

## Establish which versions meet

Identify the candidate, the deployed or historical version and the changed data they exchange. Trace the writer and reader to the commands or application flows that people actually use. Cite the release order, compatibility policy or existing workflow that establishes which versions can meet and what the receiver must do. A branch's merge base can differ from the deployed release.

For each required direction, name the writer, reader and expected result. A reader-first rollout may require only old writes reaching new readers. Independently updated peers may require both directions. Include rollback or downgrade only when the project supports it or the user asks about it. If the required order is unclear, report the directions you can establish and identify the open question.

## Exchange actual data

Use disposable copies of the selected revisions and isolated writable storage. Check where the configured reader, writer and services resolve before sending data. Preserve the original checkout, saved data and hosted state. Confirm which implementation runs at each end, particularly when two versions share a module or executable name.

Pass the writer's actual output, unchanged, to the specified reader. Choose a small record whose values distinguish correct decoding from silent loss or substitution. Inspect what the consumer sees or does with those values. Use a known-working exchange to check the setup or attribute a failure. A same-version round trip alone provides no observation of a mixed-version path.

For persisted data, start with a copy produced by the historical version or a fixture with known provenance. Open it through the candidate's normal load or migration path. If the workflow saves again, reopen that result and inspect the promised values. Exercise the older reader on the new save when the supported order requires it.

## Report the rollout result

Give each required writer-to-reader direction a result of **compatible**, **incompatible** or **unverified**. Include the version identities, commands or entry points, input, expected values or behavior and the observed receiver result. For an incompatible pair, identify the affected rollout step and the smallest repeatable exchange. For a missing release, service or data sample, report what ran locally and which observation is still needed. When the probe substitutes a file, transport or receiver, name the substitution in the verdict. Distinguish a successful codec or function check from any remaining end-to-end rollout decision. Leave fixes to the format, migration or rollout plan to the developer.
