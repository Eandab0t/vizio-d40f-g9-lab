# Coding-agent instructions

- Read `README.md`, `STATUS.md`, and relevant docs before work.
- Preserve the distinction between confirmed, reported, inferred, unknown, and not documented.
- Do not repeat network discovery or scan other devices.
- Do not execute exploits, authentication bypasses, command injection, arbitrary code execution, persistence, or payload delivery.
- Do not flash/update/downgrade/reset the TV, write partitions, alter bootloader/security settings, or write/format the USB drive.
- Do not connect to the DEBUG header; its electrical properties are unverified.
- Do not publish serial, MAC, DIID, private IP, credentials, pairing tokens, keys, or secret-bearing captures.
- Do not commit proprietary firmware, extracted vendor binaries, flash dumps, or third-party exploit payloads.
- Do not copy MG186 kernel/device-tree/driver/address/boot code into this MT5581 project as if compatible.
- No claim of hardware testing unless performed on this exact D40f-G9.
- Prefer standard-library tooling and small, reviewable changes.
- Inspect `git status` before editing; preserve existing work.
- Run `python tools/check_docs.py`, `python -m unittest discover -s tests -v`, and `git diff --check`.
- Report changed files, exact tests/results, evidence, and unresolved uncertainty.

## Research organization

- Use [methodology](docs/methodology.md), [test catalog](docs/test-catalog.md), and [data management](docs/data-management.md).
- Store personal comments, exact host paths, raw evidence, and agent transcripts only in ignored local storage or outside the working tree.
- Use neutral public prose, stable experiment IDs, dated evidence, and actual results. Do not turn planned tests into completed tests.
- Inspect the staged diff for sensitive information; never rely on a heuristic check alone.

- Keep operational assignments, approval conversations and private correspondence outside the public tree. Publish technical summaries only. Do not claim delivery or a reply merely because dispatch was confirmed.
- Preserve existing evidence IDs, source citations and experiment references; do not duplicate trackers or rewrite public history.
