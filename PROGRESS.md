# Research changelog

Major research results and software milestones. The [test catalog](docs/test-catalog.md) and [evidence ledger](docs/evidence-log.md) contain the authoritative test records.

| Date | Milestone | Result and limitation |
| --- | --- | --- |
| 2026-12-07 | Baseline characterization | Model and board identified; headless Ethernet and metadata observed; no shell established |
| 2026-12-07 | Offline firmware analysis | Archive manifest, bounded entropy and firmware comparison recorded; payload not recovered |
| 2026-12-07 | Stock-interface review | Exact-model USB/media documentation and read-only monitor added |
| 2026-12-07 | Independent tooling review | Response limits, host validation, timeouts, privacy checks and latency summaries improved; software tests only |
| 2026-12-07 | Mainline support review | No matching MT5581 DTB target found in reviewed Linux and U-Boot revisions |
| 2026-12-08 | Execution preparation | C probe and build recipe added; glibc portability and HTTP/parser defects fixed; no target execution |
| 2026-12-08 | Probe reproducibility | Static musl builds and hashes recorded at `43c5aaf` (E-060); host smoke test 7/7; ARM binaries not executed |
| 2026-12-08 | Component and FCC review | Wireless module, public driver constraints, panel-family references and replacement-board candidates recorded (E-061–E-068) |
| 2026-12-08 | Platform source review | RF-exposure exhibit retrieved, TPV manufacturer relationship documented, older MStar tree ruled out, radio firmware dependency identified (E-069–E-074) |
| 2026-12-08 | Source-channel review | TPV GPL address documented; no public MT5581 source package obtained (E-066, E-070) |
| 2026-12-08 | Firmware lineage and storage review | The `4.600.601.x` line resolves to filenames and support pages, with no public changelog; a same-SoC board is documented with a 4 GB eMMC; the MStar boot chain is separated into documented (older platforms) and inferred (MT5581); radio firmware licensing and the GPL alternative recorded (E-075–E-080) |
| 2026-12-09 | Storage corroboration | Two more independent public sources (a repair reference and a verified dump listing) name eMMC on the MT5581 `TNP4G633` board; the conclusion no longer rests on one parts listing. All sources describe the same Panasonic board family, so this board's device and capacity remain unmeasured; the KM41 service manual exists but is gated (E-081–E-083) |
