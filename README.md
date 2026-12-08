# Vizio D40f-G9 Research Lab

[![Research checks](https://github.com/Eandab0t/vizio-d40f-g9-lab/actions/workflows/docs.yml/badge.svg)](https://github.com/Eandab0t/vizio-d40f-g9-lab/actions/workflows/docs.yml)

Independent research into the hardware, stock firmware and embedded Linux capabilities of the **Vizio D40f-G9 (MG156)**, equipped with the **TP.MT5581.PB761** mainboard and a MediaTek MT5581-family SoC.

The project evaluates reversible, documented ways to characterize and repurpose this platform. It is not an installation guide or a supported Linux distribution. Findings apply to one specimen and the recorded firmware unless explicitly stated otherwise.

## Findings at a glance

| Area | Status |
| --- | --- |
| Mainboard and SoC family | Identified; exact silicon revision and resource capacities unmeasured |
| Headless Ethernet and SmartCast/Cast metadata | Observed on the specimen |
| Wireless subsystem | W7LM1110 / MT7601U; documented upstream driver, not tested on the specimen |
| USB media | Manufacturer-documented FAT32 media support; actual playback and enumeration unverified |
| Vendor update | MG156 archive characterized offline; payload not recovered |
| Mainline Linux / U-Boot | No matching board target found at reviewed revisions |
| Terminal access and custom execution | Not established |
| Corresponding vendor source | Requested from TPV on 2026-12-08; response pending |

Baseline system firmware: `4.600.601.0-8`; platform build: `MTK5581-1.3.1127.946.1-b591289-793345a`; SCPL/API: `3.0.9-2450.0001`; Cast: `1.50.243780`.

## Documentation

| Topic | Reference |
| --- | --- |
| Current findings and limitations | [Project status](STATUS.md) · [Research map](docs/study-map.md) |
| Hardware and component provenance | [Hardware identification](docs/hardware-identification.md) · [Component inventory](docs/component-inventory.md) |
| Firmware and compatibility | [Firmware analysis](docs/firmware-analysis.md) · [Compatibility matrix](docs/compatibility-matrix.md) · [Prior art](docs/prior-art.md) |
| Stock network and media | [SmartCast](docs/smartcast-network.md) · [USB](docs/usb-research.md) · [Stock capability baseline](docs/level2-baseline.md) |
| Reproducible evidence | [Evidence ledger](docs/evidence-log.md) · [Test catalog](docs/test-catalog.md) · [Experiment records](experiments/README.md) |
| Research methods | [Methodology](docs/methodology.md) · [Data management](docs/data-management.md) · [Research plan](docs/research-plan.md) |
| Future characterization | [Identification checklist](docs/owner-checklist.md) · [Read-only protocol](docs/live-check-signoff.md) · [Post-access characterization](docs/day-one-checklist.md) |
| External source requests | [Correspondence register](docs/outreach-log.md) |
| Software | [Offline tools](tools/README.md) · [Execution probe](probe/README.md) |
| Development history | [Research changelog](PROGRESS.md) |
| Participation | [Contributing](CONTRIBUTING.md) · [Research boundaries](SECURITY.md) |

## Reproduction

Requires Python 3.10+ and Git. The documentation and Python regression suite use no third-party dependencies.

```sh
git clone https://github.com/Eandab0t/vizio-d40f-g9-lab
cd vizio-d40f-g9-lab
python tools/check_docs.py
python -m unittest discover -s tests -v
git diff --check
```

The checks validate repository integrity, offline analysis tools, synthetic monitor fixtures and evidence references. They do not establish physical-device functionality. The C execution probe has separate build and smoke-test instructions; it has not executed on this television.

## Scope, privacy and safety

Do not infer exact-board compatibility from other MT55xx platforms. Live observations require an electrically safe, enclosed specimen, an isolated network, a verified single target and explicit authorization. Exploits, authentication bypasses, firmware/partition changes, USB writes and unverified electrical connections are excluded.

Public records contain technical evidence and source references. Unique identifiers, private correspondence, device addresses, operator notes and raw firmware remain local. Historical public commits are not private.

This project is independent of Vizio and its suppliers. No repository license has been selected; consult the applicable license before reusing third-party material.
