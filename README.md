# Vizio D40f-G9 Research Lab

[![Research checks](https://github.com/Eandab0t/vizio-d40f-g9-lab/actions/workflows/docs.yml/badge.svg)](https://github.com/Eandab0t/vizio-d40f-g9-lab/actions/workflows/docs.yml)

Independent hardware and embedded-Linux research on the **Vizio D40f-G9 (MG156), TP.MT5581.PB761 motherboard, MediaTek MT5581 family**. The aim is to characterize stock SmartCast, network and media functionality and evaluate reversible, owner-controlled computing possibilities. This is a research record, not an installation guide or a supported Linux port.

## Research snapshot

| Capability | Evidence status |
| --- | --- |
| Board/model identification | Confirmed by device information and physical correlation |
| Headless Ethernet boot | Confirmed on one specimen |
| SmartCast/Cast metadata | Confirmed on one specimen |
| CPU, RAM, storage and kernel specifications | Unmeasured |
| USB insertion | Reported; enumeration/mount unknown |
| Supported terminal or custom execution | Not established |
| External Linux boot | Not established |
| Exact-firmware vulnerability applicability | Unverified |

Baseline firmware: system `4.600.601.0-8`, platform `MTK5581-1.3.1127.946.1-b591289-793345a`, SCPL/API `3.0.9-2450.0001`, Cast `1.50.243780`. A newer vendor update package was examined offline, not installed. Results apply to the recorded specimen and firmware, not every Vizio TV.

## Research navigation

| Area | Document |
| --- | --- |
| Current findings and blockers | [Status](STATUS.md) |
| Material held, knowledge triage and next questions | [Study map](docs/study-map.md) |
| Five label values that unblock the roadmap | [Owner checklist](docs/owner-checklist.md) |
| Four read-only LAN checks awaiting approval | [Live-check sign-off](docs/live-check-signoff.md) |
| Board, SoC and unknown specifications | [Hardware identification](docs/hardware-identification.md) |
| Evidence-backed component inventory (sanitized) | [Component inventory](docs/component-inventory.md) |
| Firmware provenance and container observations | [Firmware analysis](docs/firmware-analysis.md) |
| Stock network interfaces | [SmartCast and network](docs/smartcast-network.md) |
| USB and media | [USB research](docs/usb-research.md) |
| Comparable projects and publications | [Prior art](docs/prior-art.md) · [Compatibility matrix](docs/compatibility-matrix.md) |
| Evidence and provenance | [Evidence ledger](docs/evidence-log.md) |
| Experiments and test coverage | [Test catalog](docs/test-catalog.md) · [Experiment records](experiments/README.md) |
| Methods, privacy and data management | [Research methodology](docs/methodology.md) · [Storage and publication](docs/data-management.md) |
| Next work | [Research plan](docs/research-plan.md) |
| Ready for the day access arrives | [Day-one checklist](docs/day-one-checklist.md) · [Level 2 baseline](docs/level2-baseline.md) · [Execution probe](probe/README.md) |
| Cycle log | [Progress](PROGRESS.md) |
| Independent contributions | [Contributing](CONTRIBUTING.md) · [Research boundaries](SECURITY.md) |

## Reproduce offline checks

Python 3.10+ and Git; no additional dependencies.

```sh
python tools/check_docs.py
python -m unittest discover -s tests -v
git diff --check
```

These checks validate the repository and offline tooling, not physical hardware. The firmware manifest utility reads an existing local ZIP without extracting or modifying it; see [Tools](tools/README.md).

## Reproduce this in ten minutes

For a reader who wants to check the record rather than repeat the research.

```sh
git clone https://github.com/Eandab0t/vizio-d40f-g9-lab
cd vizio-d40f-g9-lab
python tools/check_docs.py
python -m unittest discover -s tests -v
```

That is the whole verification: the doc check validates every local link and scans for identifiers, and the tests cover the firmware tools plus index reachability. Python 3.10+ and Git, nothing else.

| What you can confirm | Where |
|---|---|
| 59 evidence entries, each with a confidence and a limitation | [Evidence ledger](docs/evidence-log.md) |
| No orphaned records: every experiment is linked from the catalog, every evidence id is cited somewhere public | `tests/test_catalog_coverage.py` |
| The probe compiles cleanly and two musl builds are static, with recorded hashes | [probe](probe/README.md) · E-058 |
| What stock SmartCast should already do, as testable checks | [Level 2 baseline](docs/level2-baseline.md) |
| The exact read-only commands for the day access arrives | [Day-one checklist](docs/day-one-checklist.md) |

**What the probe proves, and what it does not.** It proves one file compiles warning-free for four targets, and that only the musl pair is genuinely static. It has **never run on this television**; nobody has executed anything on the device, so every hardware capability in this repository is either an observation of the stock firmware or an untested plan.

**What is still unknown:** the CPU model, core count and clock; RAM size and type; storage capacity and layout; the running kernel; the C library; and whether the boot chain enforces signatures. Those six are the whole of Goal A, and each one has a named command waiting in the day-one checklist.

**What not to try:** do not flash, downgrade or reset the set; do not write partitions or the bootloader; do not connect the `DEBUG` header, whose electrical properties are unverified; do not run exploit code or bypass authentication; do not scan for other devices, and do not expose any management service to the internet. The [research boundaries](SECURITY.md) say why each of these is out of scope, and the short version is that none of them is necessary to learn what this project is trying to learn.

## Scope and safety

Only a single D40f-G9 specimen has been characterized. Do not assume compatibility with MG186/V505-G9 or other MT55xx platforms. Do not operate exposed mains circuitry unattended, probe an unverified connector, modify firmware, or run exploit code. Live observations are restricted to documented read-only interfaces on the explicitly identified device. No root access or custom Linux execution is claimed.

The repository contains only neutral, redacted research records. Private identifiers, operator notes, captures, vendor firmware and raw dumps are excluded. Git history and public issue comments are not private.

No license has been selected; do not copy third-party code without checking its license. This project is independent of Vizio.
