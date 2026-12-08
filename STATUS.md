# Project status

Last reconciled: 2026-12-08 (phase 6 source-channel and identifier review).

## Confirmed
- Target: Vizio D40f-G9, mainboard TP.MT5581.PB761, MediaTek MT5581/MTK5581P family (exact board identity confirmed by owner-observed physical power-off/power-on correlation with the SmartCast device disappearing and returning; same device identity returned with fresh uptime).
- Headless Ethernet operation works without the LCD display connected.
- Platform build observed (read-only SmartCast deviceinfo): `MTK5581-1.3.1127.946.1-b591289-793345a`.
- System version: `4.600.601.0-8`.
- SCPL/API: `3.0.9-2450.0001`.
- Cast build: `1.50.243780`.
- Read-only ports observed open (targeted check): 7345 (SmartCast HTTPS/API), 9000, 8008 (Cast/Eureka), 8443.
- SSH/Telnet/ADB ports 22/23/5555 were closed during the recorded check.
- Vizio serial-confirmed support lookup (owner-performed, browser) listed most recent firmware `4.600.601.0-10` for this unit.
- Official MG156 package located and inspected offline (public Vizio CDN): `71582904638.zip` containing `updatelogic.txt` + `4.600.601.0-10.utv` (~506 MB). `.utv` header begins with `BDC<TAB>CDB<TAB>...` followed by high-entropy data (consistent with proprietary signed/encrypted container). No plaintext kernel/rootfs/userspace extracted.
- Offline manifest (local copy): ZIP SHA-256 `28456439317a290a7acb65ea3ff569ce3d2eb15e8461bf0a73af45ba7927face`, 506,045,930 bytes; members `4.600.601.0-10.utv` (506,045,600 B, stored) + `updatelogic.txt` (18 B). Bounded 1 MiB sample entropy 7.999841 bits/byte (observation, not proof of encryption).
- opensource-vizio GitHub org rechecked 2026-12-07 (API): 20 repos, chipset families 5583/5586/5691/5693/5695/NT72690 only; no MT5581/D40f-G9/MG156 package.
- Public third-party Widevine device table groups D40f-G9 with MT5581VHBJ and D-series models D24h-G9/D32f-F1/D32h-F0/D32h-F4/D32h-G9/D43fx-F4 (2026-12-08; third-party data, not a hardware measurement).
- Read-only SmartCast monitor tool added (`tools/smartcast_monitor.py`) with offline parsing/safety tests (synthetic fixtures only; no live TV contact).
- Independent offline tooling review verified and integrated (2026-12-07): monitor response-size flag now enforced, host/timeout validation bounds added, entropy sample capped, BOM-prefixed fixtures parsed, success-only latency statistics, CAST_NAME value validation, source-file privacy scanning; 10 regression tests added (Q-001, Q-002; 48 offline tests total). No live TV contact.
- Offline review of the public get-air/vizio SmartCast client found no USB/storage/media enumeration field (U-004, E-027); live U-003 remains blocked by the safety/identity gate. A `MEDIA_STATE` playback field exists but was not tested.

## USB
The owner reports a USB flash drive is physically connected. Enumeration, mount, media playback, boot, and application execution are **not verified** on this specimen.
- Manufacturer-documented (D24h-G9/D40f-G9 manual, 2019, pp. 9, 42-45, 50): USB thumb-drive media playback (music/video/photos), FAT32, supported-extension examples `.mp3`/`.jpg` etc.; not for external HDD/MP3 players/cameras/smartphones. D40f-G9 ports/outputs: 1 USB, 1 Ethernet, 2 HDMI, 1 Component, 1 Composite, 1 RF, audio out HDMI ARC/RCA/Digital Optical; Wireless-N (p.25). Complete codec/container matrix not published in cited pages.
- Manufacturer-documented (Firmware Information 156): USB `.utv` firmware update flow (FAT32, two files, "No Signal" input). Proprietary update container, not app/boot path.
- No documented USB boot-to-Linux, USB shell/ADB, autorun script, or arbitrary executable loading for this model. Do not write to or format the drive.

## Blockers / unknowns (exact blockers)
- No supported shell or arbitrary application execution path found on stock firmware (network control APIs only; USB update is signed/encrypted `.utv` only).
- Exact CPU core/clock, RAM, eMMC capacity, kernel version, userspace ABI/libc, filesystem layout, and USB controller/enumeration details unknown (not exposed by SmartCast APIs; no shell).
- DEBUG connector protocol, pinout, voltage, and baud unknown (visually labeled `DEBUG` only).
- CVE-2021-27944 / ViziOwn (MT5581VHBJ) applicability to this exact D40f-G9 firmware is **unverified** (same SCPL API family exists; CVE-listed models/firmwares differ). No exploit/auth-bypass/command-injection test executed or authorized.
- No exact-board Linux port/device tree: no MT5581/MTK5581 DTB target in Linux mainline (arm/arm64) or U-Boot at the recorded revisions (L-004), and no Vizio public MT5581 OSS source package found. A new port with device tree, drivers and boot chain would be required. A sibling MT5886/MG186 mainline 6.12 bring-up exists on V505-G9; it is a methodological reference, not a binary/address-compatible port.
- No public MT5581/MTK5581 vendor source archive found (GitHub repo/code search, archive.org, Wayback CDX; 2026-12-08). The one Vizio Services manifest repository found is a six-file, unlicensed build manifest with no MT5581 content. Not proof that a private archive does not exist.
- Vizio CCS channel identified: in-TV Extras → About → License List offer (internet-connected only) plus a support-mediated request by phone/chat/text with a processing fee. Draft request prepared in [outreach drafts](docs/outreach-drafts.md); not sent. SFC v. Vizio concerns D32h-J09, not D40f-G9; trial began 2026-08-10 and no verdict was identified as of 2026-10-24.
- No exact-board service manual or schematic found; only parts listings and a non-authoritative generic instruction sheet. Public service-menu code MENU-1-9-9-9-Return is documented but was not entered; no developer mode/ADB/sideloading is documented.
- No documented USB boot-to-Linux or USB shell mode for this model.
- D40f-G9 exact supported codec/container/bitrate matrix not fully published in cited manual pages (examples only: .mp3/.jpg).

## Next priorities
1. Keep repo/docs sanitized and tested; maintain evidence ledger (offline-first).
2. If a full codec/container matrix is needed, locate any additional Vizio-published spec sheet for D40f-G9; otherwise treat manual examples as the documented limit.
3. If safe/isolated/enclosed and identity-verified hardware is available, run only the read-only SmartCast monitor against the known single target (N-004..N-010/U-003) with local-only raw output; no scan/pairing/writes/exploits.
4. Do not attempt CVE applicability testing without separate explicit written authorization and a scoped non-destructive plan. **Not authorized.**
5. Keep Linux-agent/USB-boot tracks blocked until a legitimate, authorized execution path and measured ABI/kernel/storage exist.
6. Owner review/approval of the outreach drafts, then send only from the owner's account; record replies locally.
7. Monitor the SFC v. Vizio verdict and any CCS release; keep public archive and service-documentation searches open.
