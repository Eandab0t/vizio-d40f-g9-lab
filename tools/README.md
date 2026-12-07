# Tools

Offline, stdlib-only utilities. No TV/network access unless explicitly stated.

- `check_docs.py` — validates tracked Markdown links and common privacy-pattern leaks. No TV or internet access.
- `firmware_manifest.py PATH_TO_LOCAL_ZIP` — computes SHA-256 and lists ZIP member names/sizes without extracting or executing anything. Run only against a locally retained, lawfully obtained archive.
- `firmware_entropy.py ARCHIVE --member NAME [--sample-bytes N]` — reads a bounded sample (default 1 MiB, maximum 64 MiB) from a ZIP member (no extraction to disk) and reports header bytes and Shannon entropy. High entropy is reported as an observation, not proof of encryption.
- `smartcast_monitor.py` — read-only SmartCast metadata reporter for a single explicitly configured target. Default mode parses saved JSON fixtures offline (`--deviceinfo-json` / `--eureka-json`). Live mode (`--fetch --host <host>`) performs only known read-only GETs (deviceinfo/eureka), uses a bounded timeout (0.1–60 s), bounded response size (1 KiB–5 MiB, `--max-bytes`), rejects redirects, redacts identifiers by allowlist, reports latency from successful responses only and failed-attempt durations separately, and never scans, pairs, writes settings, or runs exploit tests.

Review outputs before publishing; do not commit raw captures, firmware, or identifiers.
