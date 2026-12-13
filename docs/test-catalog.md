# Test catalog

This is the single catalog of experiment coverage. Historical observations are linked to the evidence ledger; planned tests are not results. All live tests require safely enclosed hardware, a known single target, an isolated network and a reviewed read-only protocol. No new scan, pairing, firmware or USB write, exploit, electrical probing or unattended exposed-board operation is included.

## Recorded baseline

| ID | Test | Outcome | Evidence |
| --- | --- | --- | --- |
| H-001 | Identify TV model and board marking | OBSERVED | E-001, E-002 |
| H-002 | Correlate target with power-off/on | PASS | E-004 |
| H-003 | Boot without connected display and obtain Ethernet | PASS | E-004 |
| N-001 | Read SmartCast device information | PASS | E-005-E-007 |
| N-002 | Observe known network service ports | OBSERVED | E-008, E-009 |
| N-003 | Read Cast/Eureka metadata | PASS | E-007 |
| F-001 | Match vendor support package to model | OBSERVED | E-012 |
| F-002 | Inspect package members and container header offline | OBSERVED | E-013 |
| F-003 | Search public vendor source packages | OBSERVED | E-014 |
| U-001 | Record physical flash-drive insertion | OBSERVED | E-011 |
| C-001 | Compare public advisory scope and exact target | INCONCLUSIVE | E-015, E-016 |
| C-002 | Compare MG186 case study with MG156 | OBSERVED | E-017 |

Historical detail: [baseline report](../experiments/2026-12-07-baseline.md).

## Completed offline tests (this cycle)

| ID | Mode | Test | Outcome | Evidence |
| --- | --- | --- | --- | --- |
| N-011 | Offline | Test monitor parsing against sanitized or synthetic response fixtures | PASS (software simulation) | [smartcast monitor offline tests](../experiments/2026-12-07-smartcast-monitor-offline-tests.md) |
| N-012 | Offline | Test timeout, malformed JSON, missing fields, redirect rejection and safe failure | PASS (software simulation) | [smartcast monitor offline tests](../experiments/2026-12-07-smartcast-monitor-offline-tests.md) |
| N-013 | Offline | Verify monitor never persists unallowlisted response fields | PASS (software simulation) | [smartcast monitor offline tests](../experiments/2026-12-07-smartcast-monitor-offline-tests.md) |
| F-004 | Offline | Hash locally retained vendor ZIP; record size and SHA-256 | OBSERVED | [firmware offline analysis](../experiments/2026-12-07-firmware-offline-analysis.md) |
| F-005 | Offline | Compare ZIP member sizes and declared update filename without extraction | OBSERVED | [firmware offline analysis](../experiments/2026-12-07-firmware-offline-analysis.md) |
| F-006 | Offline | Inspect bounded header and calculate sample entropy; distinguish inference from proof | OBSERVED | [firmware offline analysis](../experiments/2026-12-07-firmware-offline-analysis.md) |
| F-007 | Offline | Recheck vendor source index and cite source revision/date | OBSERVED | [offline source review](../experiments/2026-12-07-offline-source-review.md) |
| F-008 | Offline | Compare observed component version strings and document hypotheses | OBSERVED / INFERRED | [offline source review](../experiments/2026-12-07-offline-source-review.md) |
| U-002 | Offline | Locate exact-model USB media documentation; cite model and limitations | OBSERVED | [offline source review](../experiments/2026-12-07-offline-source-review.md), [manual review](../experiments/2026-12-07-manual-review.md) |
| M-001 | Offline | Review exact-model supported audio/media formats and outputs | OBSERVED / PARTIAL (manufacturer-documented) | [manual review](../experiments/2026-12-07-manual-review.md), [offline source review](../experiments/2026-12-07-offline-source-review.md) |
| C-003 | Offline | Record model/firmware coverage from public advisories without exploit reproduction | OBSERVED (scope-limited) | [offline source review](../experiments/2026-12-07-offline-source-review.md) |
| C-004 | Offline | Compare documented platform, kernel, ABI and storage differences with related projects | OBSERVED | [offline source review](../experiments/2026-12-07-offline-source-review.md) |
| H-004 | Offline | Attempt component-level identification from public board photographs and FCC indexes | INCONCLUSIVE | [public hardware source review](../experiments/2026-12-07-public-hardware-source-review.md) |
| U-004 | Offline | Review public SmartCast client source for USB/storage/media enumeration fields (U-003 preparation) | OBSERVED (negative documentation observation) | [USB API surface review](../experiments/2026-12-07-usb-api-surface-review.md) |
| L-004 | Offline | Check mainline Linux (arm/arm64) and U-Boot device-tree targets for MT5581 platform support | OBSERVED (none found) | [Linux platform support check](../experiments/2026-12-07-linux-platform-support-check.md) |
| F-009 | Offline | Review Vizio GPL/CCS offer channel and SFC v. Vizio model coverage | OBSERVED (channel identified; D40f-G9 coverage unconfirmed) | [source channel review](../experiments/2026-12-08-source-channel-and-identifier-review.md) |
| F-010 | Offline | Search public code hosts and archives for MT5581 vendor source | OBSERVED (none found) | [source channel review](../experiments/2026-12-08-source-channel-and-identifier-review.md) |
| H-005 | Offline | Cross-check alternative platform identifiers and sibling SoCs | OBSERVED / INFERRED | [source channel review](../experiments/2026-12-08-source-channel-and-identifier-review.md) |
| H-006 | Offline | Search exact-board service manual and schematic | INCONCLUSIVE (not found publicly) | [source channel review](../experiments/2026-12-08-source-channel-and-identifier-review.md) |
| D-001 | Offline | Document public Vizio service-menu and developer-interface claims | OBSERVED (documented, not tested) | [source channel review](../experiments/2026-12-08-source-channel-and-identifier-review.md) |
| F-011 | Offline | Re-check SFC v. Vizio status, verdict and any released CCS model list | OBSERVED (no verdict or CCS publication as of 2026-12-08) | [docket and identification review](../experiments/2026-12-08-docket-oss-and-silicon-identification.md) |
| F-012 | Offline | Check Vizio public source organization for later MT5581 drops | OBSERVED (channel active; no MT5581 drop) | [docket and identification review](../experiments/2026-12-08-docket-oss-and-silicon-identification.md) |
| H-007 | Offline | Identify silicon part markings and package variants for MT5581 | REPORTED (no datasheet located) | [docket and identification review](../experiments/2026-12-08-docket-oss-and-silicon-identification.md) |
| H-008 | Offline | Cross-reference board, panel and component part numbers and revision families | OBSERVED (vendor metadata) | [docket and identification review](../experiments/2026-12-08-docket-oss-and-silicon-identification.md) |
| H-009 | Offline | Review transferable sibling kernel and boot prior art | REPORTED (different SoCs; no port) | [docket and identification review](../experiments/2026-12-08-docket-oss-and-silicon-identification.md) |
| H-010 | Offline | Search multilingual service documentation and record access gates | INCONCLUSIVE (gated channels recorded) | [docket and identification review](../experiments/2026-12-08-docket-oss-and-silicon-identification.md) |
| D-002 | Offline | Review non-invasive identification methods; none executed | OBSERVED (reviewed, not executed) | [docket and identification review](../experiments/2026-12-08-docket-oss-and-silicon-identification.md) |
| F-013 | Offline | Parse the MG156 container as a record chain; verify header schema and that the records cover the file exactly | OBSERVED (243 records, 32-byte headers, chain closes on the file size) | [container format and study map](../experiments/2026-12-08-container-format-and-study-map.md) |
| F-014 | Offline | Test payload recoverability: standard codecs, keystream reuse, block repetition, 4 KiB entropy sweep | OBSERVED (negative: opaque to every test) | [container format and study map](../experiments/2026-12-08-container-format-and-study-map.md) |
| F-015 | Offline | Test every public UTV RSA modulus against the package key header | BLOCKED (no matching key; needs the `00199D-0156` modulus) | [container format and study map](../experiments/2026-12-08-container-format-and-study-map.md) |
| F-016 | Offline | Search legitimate public sources for the `00199D-0156` modulus: full key-set enumeration, key provenance, vendor update tooling | OBSERVED (negative: no public source; keys are device-derived) | [key-material hunt](../experiments/2026-12-08-key-material-hunt.md) |
| F-017 | Offline | Catalogue every record from clear headers (index, length, image id, offsets) and test what the size classes imply | OBSERVED (243 records, three length classes, one OUI and image id throughout) | [record census and yield](../experiments/2026-12-08-record-census-and-decryption-yield.md) |
| F-018 | Offline | Compare first/last ciphertext blocks and key-header hashes across records to characterise key reuse | OBSERVED (242 of 243 share the first block; one key, one plaintext prefix) | [record census and yield](../experiments/2026-12-08-record-census-and-decryption-yield.md) |
| F-019 | Offline | Establish the legal scope of the corresponding-source obligation after the 2025-12-23 summary adjudication | OBSERVED (source must be obtainable and revisable for other applications; no reinstall obligation) | [legal basis and component documentation](../experiments/2026-12-08-legal-basis-and-component-documentation.md); E-052, E-053 |
| H-011 | Offline | Identify the wireless module and its silicon from public certification filings and manufacturer documentation | OBSERVED (GSD W7LM1110 / MT7601U; 2.4 GHz only; no Bluetooth) | [hardware identification](hardware-identification.md) |
| H-012 | Offline | Try public regulatory and repair channels for component identification: FCC grantee enumeration, parts-vendor and repair photographs | OBSERVED (negative: no host grantee; no listing or photograph names the SoC, RAM or eMMC) | [legal basis and component documentation](../experiments/2026-12-08-legal-basis-and-component-documentation.md); E-054 |
| H-013 | Offline | Read the FCC exhibits for `2AC23-W7LM1110` and separate module facts from host facts | OBSERVED (module-only filing; 3.3 V 12-pin interface; no mainboard or panel data) | [FCC, wireless and board evidence](../experiments/2026-12-08-fcc-wireless-and-board-evidence.md); E-061, E-062, E-068 |
| H-014 | Offline | Test the three candidate board numbers against the D40f-G9 `LINIXTAU` family | OBSERVED (all three appear in trade listings; one `LINIXTAU` listing carries all three in separate fields; only one on a board-sticker line; one in Vizio's official parts channel) | [FCC, wireless and board evidence](../experiments/2026-12-08-fcc-wireless-and-board-evidence.md); E-064, E-074 |
| H-015 | Offline | Establish panel family interface and backlight topology for `V400HJ9-D03` | PARTIAL (family documented; no `D03` datasheet) | [FCC, wireless and board evidence](../experiments/2026-12-08-fcc-wireless-and-board-evidence.md); E-065 |
| H-016 | Offline | Audit mainline `mt7601u` interface modes, firmware and config requirements | OBSERVED (station only; firmware `mediatek/mt7601u.bin` v34) | [FCC, wireless and board evidence](../experiments/2026-12-08-fcc-wireless-and-board-evidence.md); E-063 |
| H-017 | Offline | Check the Canadian certification number against a public regulator record | INCONCLUSIVE (no REL record located) | E-067 |
| F-020 | Offline | Identify a vendor source channel unlocked by the `TP.MT5581` board naming | OBSERVED (`open.source@tpv-tech.com` documented; coverage unknown) | [FCC, wireless and board evidence](../experiments/2026-12-08-fcc-wireless-and-board-evidence.md); E-066 |
| H-018 | Offline | Retry the FCC exhibits through the per-document path scheme and record what is readable | PARTIAL (RF-exposure report read; user manual and both internal-photo PDFs still 403) | [Platform sources and FCC exhibits](../experiments/2026-12-08-platform-sources-and-fcc-exhibits.md); E-069 |
| H-019 | Offline | Test whether Vizio's own filings map the `LINIXTAU` version family to a build house | OBSERVED (TPV named as a contract manufacturer; no per-model or per-version mapping) | [Platform sources and FCC exhibits](../experiments/2026-12-08-platform-sources-and-fcc-exhibits.md); E-070 |
| H-020 | Offline | Audit public MStar bootloader prior art for MT5581 coverage, and check the storage type expectation | OBSERVED (25+ older code-named platforms, no MT5581, NAND-era; eMMC indicated only by third-party service material) | [Platform sources and FCC exhibits](../experiments/2026-12-08-platform-sources-and-fcc-exhibits.md); E-071, E-072 |
| F-021 | Offline | Enumerate the radio's non-source host dependencies | OBSERVED (one redistributable firmware blob; no vendor daemon or host calibration file) | [Platform sources and FCC exhibits](../experiments/2026-12-08-platform-sources-and-fcc-exhibits.md); E-073 |
| F-022 | Offline | Establish the `4.600.601.x` update lineage from package metadata and public support pages | OBSERVED (filename is the only version marker; support pages split model groups across `.0-8` and `.0-10`; no public changelog) | [Firmware lineage, boot chain and storage](../experiments/2026-12-08-firmware-lineage-boot-chain-and-storage.md); E-075, E-076 |
| F-023 | Offline | Record the firmware blob's redistribution terms and whether a GPL-compatible alternative exists | OBSERVED (binary-only, no reverse engineering; a GPLv2 reimplementation exists but is unqualified) | [Firmware lineage, boot chain and storage](../experiments/2026-12-08-firmware-lineage-boot-chain-and-storage.md); E-079, E-080 |
| H-021 | Offline | Test whether an MT5581 board is publicly documented with eMMC or NAND | OBSERVED (three independent public sources name eMMC on the same Panasonic `TNP4G633` board; this board itself unmeasured; the KM41 service manual is gated) | [Firmware lineage, boot chain and storage](../experiments/2026-12-08-firmware-lineage-boot-chain-and-storage.md); E-077, E-081, E-082, E-083 |
| H-022 | Offline | Separate documented MStar boot-chain behaviour from inference for MT5581, and check the reference tree's licence | OBSERVED (documented only for 2010-2012 platforms; headers prohibit reuse; MT5581 chain inferred) | [Firmware lineage, boot chain and storage](../experiments/2026-12-08-firmware-lineage-boot-chain-and-storage.md); E-078 |

## Independent review (offline, 2026-12-07)

| ID | Mode | Test | Outcome | Evidence |
| --- | --- | --- | --- | --- |
| Q-001 | Offline | Independent static review of offline tooling safety bounds and input validation (monitor limits and host validation, entropy sample bound, publication checks) | OBSERVED (8 findings addressed; verified and integrated) | [independent tooling review](../experiments/2026-12-07-independent-tooling-review.md) |
| Q-002 | Offline | Regression tests for the review fixes: runtime response-size cap, dotted-host validation, timeout bounds, entropy sample cap, UTF-8 BOM fixtures, success-only latency statistics, CAST_NAME validation, source-file privacy scanning, clean CLI rejection | PASS (software simulation) | [independent tooling review](../experiments/2026-12-07-independent-tooling-review.md) |

## Proposed tests - not yet performed

| ID | Mode | Test and acceptance criterion |
| --- | --- | --- |
| N-004 | Live read-only | Repeat known deviceinfo GET; record status, response validity and latency |
| N-005 | Live read-only | Repeat known Eureka GET; record status, response validity and latency |
| N-006 | Live read-only | Compare identity fields privately; publish only whether they agree |
| N-007 | Live read-only | Compare firmware/component versions against baseline; record differences without attributing cause |
| N-008 | Live read-only | Collect 10 spaced samples of known endpoint latency; record median, range and failures |
| N-009 | Live read-only | Record uptime progression where exposed; do not induce reboots |
| N-010 | Live read-only | Record stock power/Ethernet state where exposed |
| N-014 | Live read-only, proposed | One metadata `GET` on the documented deviceinfo endpoint; acceptance: status and parsed allowlisted fields recorded, or NOT OBSERVED with the error class. See [read-only protocol](live-check-protocol.md) |
| N-015 | Live read-only, proposed | One cast metadata `GET` on the documented Eureka endpoint; acceptance: build/uptime/setup state captured or NOT OBSERVED. See [read-only protocol](live-check-protocol.md) |
| N-016 | Live read-only, proposed | One `GET` each to the two already-known open ports 9000 and 8443, root path only; acceptance: protocol identified or NOT OBSERVED. See [read-only protocol](live-check-protocol.md) |
| N-017 | Live read-only, proposed | Ten spaced metadata samples, no induced reboot; acceptance: uptime series recorded, partial series reported as n of 10. See [read-only protocol](live-check-protocol.md) |
| U-003 | Live read-only | Check only already-documented metadata for an explicit USB-state field; if unavailable, record BLOCKED |
| M-002 | Blocked | Confirm actual playback/audio only with existing documented controls and safe audio hardware; no setting changes |
| L-001 | Blocked | Measure CPU, RAM, kernel, ABI and filesystem only after a legitimate shell is established |
| L-002 | Blocked | Verify USB enumeration and writable temporary storage after legitimate access |
| L-003 | Blocked | Run minimal local service only after legitimate access and compatibility measurement |

Tests marked blocked remain blocked until their stated prerequisites exist. This catalog does not claim that any listed live test has run.

## Preparation artefacts (offline, built ahead of access)

Nothing in this section runs against hardware. Each row exists so that the day access arrives, the work is already specified and reviewable.

| ID | Mode | Artefact | State | Evidence |
|---|---|---|---|---|
| P-001 | Offline | Static execution probe: one read-only C source plus multi-target build recipe | BUILT and SERVE-MODE TESTED on x86_64 (musl targets static, 69,864 B and 61,792 B from commit `43c5aaf`), NOT RUN ON HARDWARE | [probe](../probe/README.md), E-055, E-058, E-060 |
| P-002 | Offline | Day-one checklist: ordered read-only commands for every blocked Goal A unknown | WRITTEN, NOT EXECUTED | [day-one checklist](day-one-checklist.md), E-056 |
| P-004 | Offline | Reachability check for the index: no experiment record or evidence entry may be orphaned | IMPLEMENTED (regression test, runs offline) | [catalog coverage test](../tests/test_catalog_coverage.py), E-059 |
| P-003 | Offline | Level 2 baseline: ten testable stock-capability checks with expected responses | WRITTEN, NOT EXECUTED | [Level 2 baseline](level2-baseline.md), E-057 |
| P-005 | Offline | Evidence-backed component inventory with per-item source and confidence | WRITTEN (documentation only) | [Component inventory](component-inventory.md), E-064, E-065 |
| P-006 | Offline | Public source-channel review | OBSERVED (TPV GPL address documented; no MT5581 source package found) | E-066, E-070 |

## Evidence index

Entries that are cited only in the ledger, because the document describing each one restates the finding without the id. Listed here so the index alone is enough to find them; the topic groups match the ledger's own subject matter.

| Topic | Entries |
|---|---|
| Board and platform identity | E-003 (SoC family from platform strings), E-010 (marked `DEBUG` connector), E-031 (public Widevine table groups the model with MT5581VHBJ), E-037 (SoC sold in several named variants), E-038 (twelve part numbers map to one board), E-040 (`ro.board.platform` corroboration), E-042 (which identification signals survive without a shell) |
| Service documentation | E-033, E-041 (no exact-board manual or schematic located; access is gated) |
| Vendor source channels | E-020, E-036 (opensource-vizio index rechecked, no MT5581 drop), E-029 (the in-TV CCS offer and support route), E-035 (case status as of 2026-12-08) |
| Update container and tooling | E-018 (ZIP manifest), E-019 (bounded header and entropy probe), E-044 (payload opaque to every tested codec), E-045 and E-047 (recovery blocked on the `00199D-0156` modulus), E-048 (record census), E-049 (shared first cipher block across 242 records) |
| Published interfaces and manuals | E-022 (USB media playback), E-023 (port inventory), E-027 (no USB or storage enumeration in the public client), E-021 and E-024 (monitor and its hardening), E-025 (independent tooling review) |
| Sibling prior art | E-032 (MG186 is MT5886, not MT5581), E-039 (transferable trees that still do not cover MT5581) |
| Radio parts | E-051 (vendor cross-reference for the fitted module) |
| Radio exhibits and driver | E-061 (the filing is module-only), E-062 (3.3 V 12-pin interface), E-063 (mainline station-only support), E-068 (which exhibits could not be retrieved), E-069 (RF-exposure data; which exhibits remain unread), E-073 (the only non-source dependency is the firmware blob) |
| Board numbers | E-064 (three candidates against the `LINIXTAU` family), E-074 (one `LINIXTAU` listing carries all three) |
| Panel | E-065 (family interface and backlight topology; no `D03` datasheet) |
| Vendor source channel | E-066 (TPV GPL address), E-067 (Canadian filing not located), E-070 (Vizio filings name TPV; no source portal) |
| SoC and boot prior art | E-071 (public MStar mboot covers older platforms only), E-072 (eMMC indicated by third-party service material) |
| Firmware lineage, boot and storage | E-075 (the package's only version marker is its filename), E-076 (model groups split across the `4.600.601.x` line), E-077 (same-SoC board names a 4 GB eMMC), E-078 (older-generation boot chain; reference tree licence forbids reuse), E-079 (blob is binary-only and no-RE), E-080 (GPL firmware alternative, unqualified), E-081 (repair reference names eMMC 4GB 4FPD3R), E-082 (technician dump names eMMC Samsung 4FPD3R, verified by reflash), E-083 (KM41 service manual exists but is gated) |

## Software regression tests

`python -m unittest discover -s tests -v` exercises documentation checks and the offline firmware-manifest utility using synthetic data. It also covers the firmware entropy probe and SmartCast monitor parsing/safety behavior (synthetic/offline only). These tests are separate from hardware experiment IDs and run without contacting the TV. Record the actual commit and CI run when reporting their outcome.
