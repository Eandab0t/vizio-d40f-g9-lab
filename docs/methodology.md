# Research methodology

## Unit of analysis

Record the TV model, board revision, observed firmware/component versions and test conditions. Use a neutral specimen identifier such as `D40F-G9-01`, never a serial number or a network address. One specimen does not establish behavior for a product family.

## Evidence classification

| Classification | Meaning |
| --- | --- |
| Confirmed | Direct target observation or exact-model primary documentation, with scope stated |
| Reported | Result supplied by a third party; raw evidence may be unavailable |
| Inferred | Interpretation based on observations or platform similarity |
| Unknown | Not measured or insufficient evidence |
| Not documented | No supported method found in the reviewed sources; not proof of impossibility |

A test outcome is separate from confidence: **PASS**, **FAIL**, **OBSERVED**, **NOT RUN**, **BLOCKED** or **INCONCLUSIVE**. A closed port is an observation, not proof that a device has no other access path. A successful PC simulation is not a successful TV test.

## Experiment lifecycle

1. Choose a test ID from the [catalog](test-catalog.md), establish its scope and expected result.
2. Record prerequisites, tooling/version, UTC date (or date only when exact time is unknown), firmware and safety conditions.
3. Execute only bounded, read-only observations or offline tests within the documented safety scope. Stop on unexpected changes, identity mismatch, or unsafe conditions.
4. Preserve raw evidence locally; calculate hashes for files when appropriate.
5. Extract only the minimum necessary redacted fields into a public result; document negative and inconclusive findings.
6. Link the result to the [evidence ledger](evidence-log.md) and update [status](../STATUS.md) only for meaningful changes.

For timing measurements, record sample count, interval, timeout, network topology at a non-identifying level and median/range. Do not compare measurements made under different conditions as if equivalent.

## Source provenance

For external sources record title, URL, access date, model/firmware scope and whether the claim is independently reproduced. Prefer manufacturer documentation, upstream source, and primary research. Cite a commit permalink where a source repository revision is known. Do not redistribute vendor packages or third-party code without permission.

## Publication gate

Use neutral third-person technical prose. Remove personal or workstation-specific instructions, identifiers, host paths, personal comments, screenshots containing identifying information and secrets. Review the actual staged diff and run the offline checks. See [data management](data-management.md).
