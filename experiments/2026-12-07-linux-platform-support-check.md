# Experiment: L-004 — Mainline Linux and U-Boot platform-support check for MT5581

- Record date / UTC time: 2026-12-07 (UTC date; exact time not recorded)
- Specimen label: N/A (public source review; no device contact)
- Model, board, firmware: Vizio D40f-G9 / TP.MT5581.PB761 / MT5581 family; installed system `4.600.601.0-8`
- Test catalog ID: L-004
- Mode: offline (public source review)
- Tool and version: GitHub contents API; Python 3.11 `base64`/`json`; no device access
- Prerequisites and safety conditions: no TV contact, no scan, no firmware or USB action
- Expected observation: determine whether Linux mainline or U-Boot already carries device-tree targets for the MT5581 platform, which would give an exact-platform starting point
- Method: fetched the Mediatek device-tree Makefiles at the recorded upstream commits and searched for `mt55*`/`mtk55*` DTB targets.
- Outcome: OBSERVED (negative)
- Measured results and units:
  - Linux `arch/arm/boot/dts/mediatek/Makefile` at `13781efe819fdb9a5f5b786f7711214566dde6f0` (2026-12-07): 19 lines, 0 matching targets.
  - Linux `arch/arm64/boot/dts/mediatek/Makefile` at the same commit: 190 lines, 0 matching targets.
  - U-Boot `arch/arm/dts/Makefile` at `ece349ade2973e220f524ce59e59711cc919263f` (2026-07-06): 1202 lines, 0 matching targets.
- Evidence reference (redacted): upstream Makefiles retrieved through the GitHub contents API; commit identifiers above. No files mirrored or committed.
- Confidence: Confirmed for the reviewed upstream branches. Absence of a DTB target means no mainline platform support at those revisions.
- Limitations: name-based search; support under an unrelated platform name would not be caught. Only Linux arm/arm64 and U-Boot were checked, not vendor kernels (the Vizio OSS index has no MT5581 package; F-003). No ABI, kernel version or boot-chain data is available from this check.
- Follow-up or stop reason: close the "mainline support" direction. Exact-platform Linux would require a new port (device tree, drivers, boot chain) and measured ABI, none of which exists. Reopen only if a vendor source drop or a legitimate execution path appears.
