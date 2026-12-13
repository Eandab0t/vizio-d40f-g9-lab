# Tools

Offline, stdlib-only utilities. No TV/network access unless explicitly stated.

- `check_docs.py` — validates tracked Markdown links and common privacy-pattern leaks. No TV or internet access.
- `firmware_manifest.py PATH_TO_LOCAL_ZIP` — computes SHA-256 and lists ZIP member names/sizes without extracting or executing anything. Run only against a locally retained, lawfully obtained archive.
- `firmware_entropy.py ARCHIVE --member NAME [--sample-bytes N]` — reads a bounded sample (default 1 MiB, maximum 64 MiB) from a ZIP member (no extraction to disk) and reports header bytes and Shannon entropy. High entropy is reported as an observation, not proof of encryption.
- `smartcast_monitor.py` — read-only SmartCast metadata reporter for a single explicitly configured target. Default mode parses saved JSON fixtures offline (`--deviceinfo-json` / `--eureka-json`). Live mode (`--fetch --host <host>`) performs only known read-only GETs (deviceinfo/eureka), uses a bounded timeout (0.1–60 s), bounded response size (1 KiB–5 MiB, `--max-bytes`), rejects redirects, redacts identifiers by allowlist, reports latency from successful responses only and failed-attempt durations separately, and never scans, pairs, writes settings, or runs exploit tests.

Review outputs before publishing; do not commit raw captures, firmware, or identifiers.

## Verification state (2026-12-13)

Run the offline checks with one command:

```sh
python -m unittest discover -s tests -v
```

`tests/test_offline_tools.py` runs each tool from the command line on synthetic input, so the suite fails when a tool crashes, stops accepting a documented argument, or stops catching bad input.

| Tool | Offline state on the research workstation (Python 3.11.9, Windows 11) |
| --- | --- |
| `check_docs.py` | Passes on the tracked tree. Scans `.c` and `.h` sources since 2026-12-13 |
| `firmware_manifest.py` | Reported the local 506 MB archive and both members. A damaged archive still prints a traceback, and a directory given as input reports `Cannot read archive: PermissionError`; fixes are open in PR #18 |
| `firmware_entropy.py` | Reported entropy 7.999841 for a 1 MiB sample. An unknown member exits 1; an encrypted member still raises `RuntimeError` (fix open in PR #13) |
| `smartcast_monitor.py` | Saved fixtures parse and redact. Live mode needs the TV |
| `probe/smoke-test.sh` | Fails when the probe exits or answers nothing on the chosen port. Needs a built binary |
| `probe/build.sh` | No C compiler on this workstation, so no target was built; the static-detection path was exercised only with a fake toolchain |

Still needs the device: live SmartCast fetches, the probe's report and serve modes on ARM, and every hardware measurement.

## Issue and PR tracker (2026-12-13)

| Issue | PR | What it covers |
| --- | --- | --- |
| #22 | #27 | `probe/smoke-test.sh` printed 7 PASS when another server held the port and the probe exited |
| #23 | #28 | `check_docs.py` did not scan `.c` and `.h`, so `probe/probe.c` was outside the privacy gate |
| #26 | #29 | No test ran a tool from the command line, so a crash on bad input passed the suite |
| #24 | none, blocked | `probe.c` matches `/health` by prefix, so `GET /healthz` returns 200 |
| #25 | none, blocked | `probe.c` `print_ifaces()` passes one buffer to `inet_ntop()` and `snprintf()` |
| none | #30 | Docs: the staged doc updates, plus the eMMC corroboration they cite |

Blocked means the workstation has no C compiler: the code cannot be built, so it is not changed.
