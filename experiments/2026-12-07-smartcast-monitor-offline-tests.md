# Experiment: N-011/N-012/N-013 �?" Offline SmartCast monitor parsing and safety tests

- Record date / UTC time: 2026-12-07 (UTC date)
- Specimen label: N/A (synthetic fixtures only)
- Model, board, firmware: N/A (no TV contact). Baseline reference fields mirror D40F-G9-01 observed values for comparison tests.
- Test catalog ID: N-011, N-012, N-013
- Mode: offline
- Tool and version: `tools/smartcast_monitor.py` (working tree), `python -m unittest tests/test_smartcast_monitor.py` / full suite, Python 3.11.9, stdlib `http.server` fixtures.
- Prerequisites and safety conditions: No network scan; no TV contact; localhost-only synthetic HTTP servers used for redirect/timeout/malformed-response cases.
- Expected observation: Monitor parser accepts sanitized/synthetic deviceinfo/eureka shapes, rejects malformed/non-object JSON and redirects, tolerates missing fields/unavailable endpoints/timeouts, and emits only allowlisted public fields (no serial/MAC/DIID/private name leakage).
- Method: Added `tools/smartcast_monitor.py` (allowlist-based extractor + offline JSON mode + explicit `--fetch --host` live mode). Added `tests/test_smartcast_monitor.py` with synthetic deviceinfo/eureka payloads containing forbidden identifiers, malformed JSON, non-object JSON, redirect, timeout, unavailable endpoint, and offline CLI parsing tests.
- Outcome: PASS (software/offline simulation only)
- Measured results and units: `test_smartcast_monitor` 13 tests OK; full suite 29 tests OK (`python -m unittest discover -s tests -v`). No live target contacted.
- Evidence reference (redacted): `tools/smartcast_monitor.py`, `tests/test_smartcast_monitor.py`, local test run output (this session).
- Confidence: Confirmed for the synthetic/offline cases covered by tests. Not a hardware test.
- Limitations: Real SmartCast responses may vary by firmware/field shape; TLS cert behavior on-device not exercised; latency sampling (N-008) and live read-only endpoint checks (N-004..N-010) not performed. The tool's allowlist reduces leakage risk but does not replace human review of outputs.
- Follow-up or stop reason: Live read-only use requires safely enclosed/isolated/identity-verified hardware and explicit operator instruction; keep bounded to known endpoints only.
