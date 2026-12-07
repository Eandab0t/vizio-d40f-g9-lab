# vizio-d40f-g9-lab

Independent, evidence-led research into repurposing a salvaged **Vizio D40f-G9 / TP.MT5581.PB761 / MediaTek MT5581-family** motherboard.

## Goals
1. Preserve and document stock SmartCast functionality.
2. Investigate local media, audio, and networking capabilities.
3. Compare public Vizio/Linux research with this exact board and firmware.
4. Determine whether a supported, reversible, owner-controlled Linux execution path exists.
5. If access is legitimately established, prototype a minimal service and measure actual hardware resources.

> **Status (2026-12-07):** Board identity confirmed (power-state correlation). Headless Ethernet operation confirmed. Read-only SmartCast/Cast metadata observed. No supported shell or arbitrary-code execution path established. USB drive physically connected; enumeration/mount/boot/execution unverified. No exploit, auth-bypass, firmware modification, or partition write performed.

## Target hardware (redacted)

| Field | Current record |
|---|---|
| TV | Vizio D40f-G9 |
| Mainboard | TP.MT5581.PB761 |
| SoC family | MediaTek MT5581 / MTK5581P |
| Platform string | `MTK5581-1.3.1127.946.1-b591289-793345a` |
| System version | `4.600.601.0-8` |
| SCPL/API | `3.0.9-2450.0001` |
| Cast build | `1.50.243780` |
| Display | Broken/disconnected |
| Network | Headless Ethernet boot confirmed |
| USB | Flash drive inserted; behavior unverified |
| DEBUG header | 4-position connector marked `DEBUG`; protocol/pinout/voltage unknown |

Private identifiers (serial, MAC, DIID, local IP, tokens) are intentionally excluded.

## Confirmed findings
- Exact board confirmed by physical power-off/power-on correlation (device disappeared/returned with same identity, fresh uptime).
- Read-only SmartCast/Cast info available over Ethernet.
- Ports observed open (targeted check): 7345, 9000, 8008, 8443. Closed: 22, 23, 5555.
- SmartCast/Cast APIs are control/metadata surfaces, not a documented Linux shell.
- Vizio support lookup (serial-confirmed by owner) listed `4.600.601.0-10`; installed system observed `4.600.601.0-8`.
- Official MG156 `.utv` package inspected offline; proprietary/encrypted container (no plaintext kernel/rootfs extracted).
- No MT5581/D40f-G9 public OSS source package found in opensource-vizio (2026-12-07 API enumeration).
- No model-specific USB boot-to-Linux or USB shell mode documented.

## Prior art (compatibility-aware)
- [ViziOwn (2021)](https://blog.exploitee.rs/?p=901) — MT5581VHBJ SmartCast vuln research; different stack/payload note; applicability to this exact firmware unverified.
- [CVE-2021-27944 (MITRE)](https://cveawg.mitre.org/api/cve/CVE-2021-27944) / [L9 advisory](https://www.l9group.com/advisories/vizio-tv-unauthenticated-remote-code-execution/) — specific older models/firmwares; not this D40f-G9 firmware.
- [Vizio-Root (MG186/V505-G9)](https://github.com/Alexflo98/Vizio-Root) — different platform case study (root SSH/warm-handoff/Alpine USB OS reported by author); **not transferable**.
- [opensource-vizio](https://github.com/opensource-vizio) — chipset map includes 5581; no matching MT5581 package found.
- [get-air/vizio](https://github.com/get-air/vizio) — SmartCast control library; not root/arbitrary execution.

See `docs/prior-art.md` and `docs/compatibility-matrix.md`.

## Safety and boundaries
- Do not operate exposed mains PSU on fabric or unattended; enclose before powered operation.
- Do not guess DEBUG pinout/voltage or connect unverified adapters.
- Do not flash/downgrade/reset or modify firmware/boot partitions.
- Do not execute exploits, auth bypasses, command injection, persistence, or arbitrary payloads.
- Do not scan/test other network devices.
- Do not commit proprietary firmware, extracted binaries, dumps, private identifiers, credentials/tokens/keys, or exploit payloads.
- Do not format or write to the connected USB drive.

## Repository map
- `STATUS.md` — current state/blockers
- `AGENTS.md` — agent instructions
- `SECURITY.md` — scope/handling rules
- `docs/` — hardware, firmware, network, USB, prior art, evidence, plan
- `tools/check_docs.py` and `tests/` — offline documentation checks
- `prompts/OPENCODE-INITIAL-SETUP.md` — setup/research prompt

## Checks (offline)

Requires Python 3.10+; no third-party packages.

```powershell
python tools/check_docs.py
python -m unittest discover -s tests -v
git diff --check
```

## Evidence vocabulary
- **Confirmed:** observed on this exact target or supported by exact-model primary documentation.
- **Reported:** claimed by an external project for their own device.
- **Inferred:** plausible from platform-family info, not measured here.
- **Unknown:** no reliable evidence yet.
- **Not documented:** no supported method found in reviewed sources; not proof none exists.

No license selected. Do not copy third-party code without reviewing its license.
