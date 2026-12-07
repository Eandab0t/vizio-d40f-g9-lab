# Experiment: Q-001/Q-002 — Independent review of offline tooling safety bounds

- Record date / UTC time: 2026-12-07 (UTC date; exact time not recorded)
- Specimen label: N/A (software review; no TV contact)
- Model, board, firmware: N/A. The reviewed tools are target-scoped; no device response was collected or replayed.
- Test catalog ID: Q-001, Q-002
- Mode: offline
- Tool and version: `tools/smartcast_monitor.py`, `tools/firmware_entropy.py`, `tools/firmware_manifest.py`, `tools/check_docs.py` (review branch working tree); Python 3.11.9; stdlib `http.server` loopback fixtures; `unittest`
- Prerequisites and safety conditions: separate Git worktree on a review branch, so the integration checkout was not edited; no TV contact; loopback-only synthetic HTTP servers; no scan, pairing, settings write, firmware extraction or modification, or external network access.
- Expected observation: the documented bounds and input validation of each offline tool should hold under erroneous or adversarial arguments; any gap should be reproduced, fixed minimally, and covered by a regression test.
- Method: (1) static review of argument handling, host validation, fetch limits, sampling and publication checks; (2) dynamic probes against loopback synthetic servers and a synthetic ZIP; (3) minimal fixes; (4) regression tests plus the full offline suite and documentation check.

## Findings

| # | Tool | Finding | Class | Disposition |
| --- | --- | --- | --- | --- |
| R-1 | `smartcast_monitor.py` | `--max-bytes` was parsed and range-checked but had no effect: `fetch_json` bound `max_bytes=MAX_BYTES` as a default at import time, so the CLI's module-level assignment never applied. A 5,000-byte response was accepted while a 1,024-byte cap was intended. | Defect | Fixed: the default resolves from the module value at call time |
| R-2 | `smartcast_monitor.py` | `normalize_host` called `int()` on every label of any four-label name, so a dotted hostname such as `a.b.c.d` raised an uncaught `ValueError` instead of `MonitorError`, producing a CLI traceback. | Defect | Fixed: only all-numeric four-label names are validated as IPv4; other dotted names validate as hostnames |
| R-3 | `smartcast_monitor.py` | `--timeout` accepted unbounded values (for example 100000 s), so a sampling run could block for roughly count × timeout after a configuration typo. | Hardening | Fixed: 0.1–60 s enforced in the library and rejected by the CLI with exit status 2 |
| R-4 | `firmware_entropy.py` | `--sample-bytes` was checked only for positivity; `probe()` read the whole member for larger values, contradicting the "bounded sample" description. | Hardening | Fixed: maximum 64 MiB, exit status 2 above it |
| R-5 | `smartcast_monitor.py` | `summarize_samples` included failed-attempt latency in min/median/max, mixing time-to-failure with successful response time. | Review note -> Defect fixed | Fixed: `success_latency_ms` and `failure_duration_ms` reported separately; `latency_ms` retained as compatibility alias for successful requests only |
| R-6 | `smartcast_monitor.py` | `CAST_NAME` was allowlisted without value validation. On this firmware it holds a platform build string, but the field name could carry a personalized/unrecognized value on other firmware. | Review note -> Defect fixed | Fixed: `CAST_NAME` accepted only when it matches a technical build-identifier heuristic (allowed charset, at least two separators and four digits); otherwise omitted. Heuristic only; manual review remains required |
| R-7 | `check_docs.py` | The privacy-pattern scan covered `.md`, `.txt`, `.csv`, `.json`, `.yaml` and `.yml` only, so an identifier committed in a source/config file would not be flagged by this heuristic. | Review note -> Defect fixed | Fixed: scan extended to relevant tracked source/config suffixes (`.py`, `.toml`, `.ini`, `.cfg`, `.ps1`, `.sh`, `.js`, `.ts`); narrowly scoped synthetic-fixture exceptions added for test/data fixtures and the scanner-definition file |
| R-8 | `smartcast_monitor.py` | The published sample report `data/public/smartcast-monitor.sample.json` carries a UTF-8 BOM, but offline mode read plain UTF-8, so the repository's own sample could not be parsed. | Defect | Fixed: JSON inputs are read as UTF-8 with BOM tolerated; a regression test reads the published sample |

## Result

- Outcome: PASS (software simulation; Q-002)
- Measured results and units:
  - `python -m unittest discover -s tests -v` — 48 tests, OK (38 before the review; 10 regression tests added).
  - `python tools/check_docs.py` — passed.
  - `git diff --check` — clean.
  - Probe before the fix: a synthetic 5,000-byte JSON response was accepted with the monitor's byte cap set to 1,024.
  - Probe before the fix: `normalize_host("a.b.c.d")` raised `ValueError`; `fetch_target(..., timeout=100000)` was accepted; `probe(..., sample_bytes=999999999)` read the entire synthetic member.
  - Probe before the fix: offline mode rejected the published sample report (UTF-8 BOM) with a JSON decode error.
- Evidence reference (redacted): `tools/smartcast_monitor.py`, `tests/test_smartcast_monitor.py`, `tools/firmware_entropy.py`, `tests/test_firmware_entropy.py`, `data/public/smartcast-monitor.sample.json`; synthetic fixtures only.
- Confidence: Confirmed for the synthetic/loopback cases exercised. This is not a hardware test and not a live-target test.
- Limitations: no live target contact; no real SmartCast response was parsed; the fixes were verified and integrated into main on 2026-12-07. The review covered the four offline tools listed, not the firmware container contents or toolchain beyond them.
- Follow-up or stop reason: the review was adopted and integrated; R-5, R-6 and R-7 remain documented review notes. No live behavior, firmware claim or vulnerability claim is made here.
