# Data management and publication

## Storage layers

| Layer | Location | Publication |
| --- | --- | --- |
| Curated conclusions | `docs/`, `STATUS.md` | Public, neutral prose |
| Experiment reports | `experiments/` | Public, redacted and reproducible |
| Compact machine-readable results | `data/public/` | Public, reviewed allowlisted fields only |
| Reusable tools and synthetic fixtures | `tools/`, `tests/` | Public; no real device identifiers |
| Source references | `research/` | Public citations, not mirrored packages |
| Raw captures, logs, firmware and device inventory | `local-only/` | Local only; never staged |
| Personal notes, decisions and agent transcripts | `local-only/notes/` | Local only; never staged |

Prefer placing sensitive or large material outside the Git working tree altogether. If using the ignored local directory, restrict OS access and back it up separately. Git ignore is not encryption, access control or protection for a file that was previously tracked.

## Local layout (create on the research workstation)

```text
local-only/
  inventory/
  notes/
  raw/
  firmware/
  captures/
  logs/
  work/
```

Use UTC dates and experiment IDs in filenames. Preserve raw files without rewriting them; record size, SHA-256 and source locally. Deduplicate large files by hash. Keep raw firmware and binary dumps out of Git and Git LFS. Retain original evidence as needed; publish small summaries instead of repeated full responses.

## Public data

Only publish allowlisted technical fields that are necessary for a finding: specimen label, model/board, firmware, test ID, date, outcome, non-identifying measurements and limitations. Review values as well as keys. Never publish device names, serials, MACs, DIIDs, private IPs, local absolute paths, credentials, cookies, pairing tokens, personal details or unreviewed responses.

## Review before pushing

- Inspect `git status --short` and `git diff --cached`.
- Verify local-only material is ignored and not tracked.
- Run `python tools/check_docs.py` and the test suite after staging.
- Check images, filenames, metadata and binary artifacts manually; automated checks are heuristics, not a guarantee.
- Do not store personal comments in public issues, pull requests, commit messages or CI artifacts.

Deleting content in a new commit does not erase earlier public commits, forks or clones. If a real secret is exposed, treat it as exposed, rotate it where possible and assess coordinated history cleanup separately.

## Correspondence and attribution

Do not publish verbatim private correspondence, sender addresses, individual signatures, approval timestamps, personal decisions or AI session transcripts. Publish a neutral dated summary of the technical request and verified outcome.

When a finding originates in private material, publish only the technical fact and the public source that supports it. Do not reproduce the private document, its identifiers, or the exchange around it, and do not phrase an operator decision as a research instruction. Public organizational contacts and source attributions may remain where relevant. Device-specific serial prefixes remain local; public model/version references from vendor sources may be cited without linking them to a unique specimen identifier.
