# Research plan

Goal: obtain the most useful, safe functionality from this D40f-G9 without spending money, damaging stock, or using unauthorized exploit paths.

## Track A — Stock SmartCast (read-only, local)
- Build a PC-side read-only status collector using the already-known deviceinfo/eureka endpoints for the confirmed target only.
- Record availability, response time, and redacted model/firmware/power state.
- No subnet scan, no pairing, no settings writes, no app launch without explicit approval.

Acceptance: repeatable local report; no TV writes; no private identifiers in Git.

## Track B — USB (evidence-only)
- Record drive make/capacity/filesystem locally only if directly observed by owner; keep private.
- Exact-model documented behavior: official `.utv` firmware update only (Firmware Information 156).
- Do not format, partition, write files, create autorun content, or install firmware.
- Do not describe physical insertion as mount/boot/execution.

Acceptance: every USB claim backed by exact-model documentation or direct observation.

## Track C — Prior-art / compatibility (offline)
- Compare ViziOwn/CVE-2021-27944 claims with exact target (model/firmware/SCPL) at document level only; no exploit execution.
- Read Vizio-Root MG186 docs as precedent only; extract non-transferable assumptions.
- Track opensource-vizio for MT5581 package appearance (manual check; no assumptions).
- Keep vulnerability research high-level; no PoC/payload reproduction.

Acceptance: compatibility matrix cites source + scope + confidence; no MG186 code/assets treated as compatible.

## Track D — Future agent (blocked)
Only after a legitimate, authorized execution path exists and target ABI/kernel/storage are known: minimal health/info agent (static ARM, read-only). Not started.

## Stop conditions
Stop if remaining path requires exploit/auth bypass, firmware/bootloader/partition modification, unverified electrical work, hardware purchases, or unsupported custom kernel/driver port.
