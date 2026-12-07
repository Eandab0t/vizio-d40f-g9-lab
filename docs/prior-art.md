# Prior art and related projects

Research status checked: 2026-12-07.

## Vizio-Root — V505-G9 / MG186 (different platform)

- Repo: https://github.com/Alexflo98/Vizio-Root
- Current status: https://github.com/Alexflo98/Vizio-Root/blob/main/docs/mg186-resume-here.md
- Alpine USB guide: https://github.com/Alexflo98/Vizio-Root/blob/main/docs/mg186-alpine-usb-os-guide.md

Observed from public docs (2026-12-07): author documents a V505-G9 / MG186 one-device case study. Reported accomplishments include owner-key-only root SSH (after locally verified vendor factory credential for first root login; credential-free first access not tested on stock TV), a TV-local native Home dashboard, warm handoff to an owner Linux 3.18 kernel in RAM (zero flash writes, watchdog recovery), USB mass-storage/FAT confirmation, visible panel output via inherited framebuffers, a 1080p interactive console/shell, 512 MiB Alpine ARMv7 USB Live OS, and native 5 GHz Wi-Fi + key-only Dropbear SSH inside that Alpine USB OS. Cold-boot persistence (B1 efuse / B2 nfsb_verify) is reported closed/frozen by the author.

**Relevance:** strong engineering/documentation precedent (especially RAM warm-handoff + USB OS workflow on a Vizio MTK TV).

**Compatibility with this project:** **not compatible by assumption.** V505-G9/MG186 is a different model/platform than D40f-G9/TP.MT5581.PB761 (MT5581 family). Do not reuse kernel, device tree, physical addresses, drivers, modules, firmware components, boot scripts, or credentials. Any reuse requires exact-board evidence.

## ViziOwn — MT5581VHBJ family (related security research)

- Article: https://blog.exploitee.rs/?p=901

Published 2021. Describes a pre-auth SmartCast vulnerability class and notes `MT5581VHBJ` devices share the vulnerability but use a different software stack/payload than other model families. The post describes SCPL/lighttpd/manage/Python service behavior and a file-upload/install flow leading to command execution as root (exploit details in source; not reproduced here).

**Relevance:** closest public security-research lead for MT5581-family SmartCast.

**Compatibility:** our target reports `MTK5581` platform strings (not explicitly `MT5581VHBJ` in observed fields) and different firmware line (D40f-G9, SCPL 3.0.9-2450.0001, system 4.600.601.0-8) than CVE-listed examples. **Applicability unverified.** No exploit commands, payloads, or reproduction performed.

## CVE-2021-27944 / L9 Group

- MITRE CVE: https://cveawg.mitre.org/api/cve/CVE-2021-27944 (fetched 2026-12-07)
- L9 advisory: https://www.l9group.com/advisories/vizio-tv-unauthenticated-remote-code-execution/
- OpenCVE mirror (requested source): https://opencve.alliance.unm.edu/cve/CVE-2021-27944 (not fetched in this session due network fetch failure; MITRE record used)

MITRE description names Vizio P65-F1 `6.0.31.4-2` and E50x-E1 `10.0.31.4-2` as affected examples (unauthenticated access to privileged API / file upload -> OS command execution). L9 advisory demonstrates the same SCPL update/install endpoint family on a P65-F1 example.

**Compatibility:** not the D40f-G9 model/firmware. Same service family (SCPL) exists on target; exact applicability remains unverified and no test is authorized.

## Vizio open-source organization

- https://github.com/opensource-vizio

README maps chipset identifier `4` to chipset name `5581`. GitHub API enumeration (2026-12-07, 20 repos) found only: 5583, 5586(F/L), 5691, 5693, 5695(s), NT72690 package repos (plus `.github`). **No MT5581 / D40f-G9 package found.** Mapping is not proof of a matching public source package.

## get-air/vizio (SmartCast control library)

- https://github.com/get-air/vizio

TypeScript library for SmartCast pairing/control (device state, inputs, volume, app launch, Conjure HTML app launch). Requires pairing/PIN for normal control; not a root method or arbitrary Linux execution interface. Useful only as a reference for read-only/control-surface behavior.

## Newer SmartCast research (other hardware)

- https://github.com/vindeckyy/smartcast-backdoor — different VIZIO OS / onn. hardware; not evidence for D40f-G9/MT5581.

## Research rule

Every claim must name exact model, board, platform string, firmware, source, and test scope. Family similarity is a lead, not proof.
