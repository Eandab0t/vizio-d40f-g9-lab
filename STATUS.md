# Project status

Last reconciled: 2026-12-08.

## Confirmed
- Target: Vizio D40f-G9, mainboard TP.MT5581.PB761, MediaTek MT5581/MTK5581P family (exact board identity confirmed by recorded physical power-off/power-on correlation with the SmartCast device disappearing and returning; same device identity returned with fresh uptime).
- Headless Ethernet operation works without the LCD display connected.
- Platform build observed (read-only SmartCast deviceinfo): `MTK5581-1.3.1127.946.1-b591289-793345a`.
- System version: `4.600.601.0-8`.
- SCPL/API: `3.0.9-2450.0001`.
- Cast build: `1.50.243780`.
- Label observations recorded 2026-12-08: Vizio part `10231000233`, panel `V400HJ9-D03` Rev C1, wireless part `317GAAWF672TCL`, FCC `2AC23-W7LM1110`, Canadian certification `12290A-W7LM1110`.
- Candidate board numbers `6M03A0003E00J`, `6M03M0004200R` and `6M03C0003K000` are replacement cross-references, not verified specimen values: all three appear in trade listings for this serial family, only `6M03M0004200R` on a printed board-sticker line, and `6M03C0003K000` also in Vizio's official parts channel (E-064).
- Radio: GSD `W7LM1110` module on MediaTek MT7601U, 802.11 b/g/n 1T/1R, 2.4 GHz only, no Bluetooth. The module is a **3.3 V, 12-pin** device (pins 1-2 `VCC33`, 3-4 USB D±, 5 GND, 6 RESET, 7 WoWLAN, 8-12 GND), with an on-board 3.3-to-1.2 V regulator and an IPEX antenna connector; the earlier 5 V / 8-pin record was the USB bus description and is corrected in E-062. It is soldered/wired down, not a removable USB dongle.
- Mainline `mt7601u` (Linux 4.2+, firmware `mediatek/mt7601u.bin`) is **station-mode only**; AP mode needs MediaTek's out-of-tree vendor driver, and monitor mode is contradicted by the source although third-party tables claim it (E-063).
- Panel: 40-inch Innolux `V400HJ9-D03` Rev C1, documented at family level as 1920x1080, 2-channel LVDS 8-bit with a 51-pin connector, 12 V typical, external LED backlight with no panel-side driver; backlight strips are a set of three with the `3X7_3030C` marking (E-065).
- Read-only ports observed open (targeted check): 7345 (SmartCast HTTPS/API), 9000, 8008 (Cast/Eureka), 8443.
- SSH/Telnet/ADB ports 22/23/5555 were closed during the recorded check.
- Vizio model-specific support lookup listed most recent firmware `4.600.601.0-10` for this unit.
- Official MG156 package located and inspected offline (public Vizio CDN): `71582904638.zip` containing `updatelogic.txt` + `4.600.601.0-10.utv` (506,045,600 B). The container is a structured UpdateLogic UpdateTV archive, not a raw image: 243 records of a 32-byte clear header (OUI `00199D`, image `0x0156` = MG156) plus a 256-byte RSA-signed key header and AES-128-CBC data; the record chain covers the file exactly. No plaintext kernel, boot image or root filesystem is recoverable offline: the public key set covers model groups `00199D-0274` and `00199D-3118` only, and neither matches this package. Recovery is blocked on the `00199D-0156` RSA modulus.
- Offline manifest (local copy): ZIP SHA-256 `28456439317a290a7acb65ea3ff569ce3d2eb15e8461bf0a73af45ba7927face`, 506,045,930 bytes; members `4.600.601.0-10.utv` (506,045,600 B, stored) + `updatelogic.txt` (18 B). Bounded 1 MiB sample entropy 7.999841 bits/byte (observation, not proof of encryption).
- opensource-vizio GitHub org rechecked 2026-12-07 (API): 20 repos, chipset families 5583/5586/5691/5693/5695/NT72690 only; no MT5581/D40f-G9/MG156 package. Re-listed by push date 2026-12-08: the org is actively publishing (latest push 2026-12-01), and an org-wide commit search for `5581` returned 0 results — the public source channel works and is current for other SoCs but has no MT5581 drop.
- Public third-party Widevine device table groups D40f-G9 with MT5581VHBJ and D-series models D24h-G9/D32f-F1/D32h-F0/D32h-F4/D32h-G9/D43fx-F4 (2026-12-08; third-party data, not a hardware measurement).
- Read-only SmartCast monitor tool added (`tools/smartcast_monitor.py`) with offline parsing/safety tests (synthetic fixtures only; no live TV contact).
- Independent offline tooling review verified and integrated (2026-12-07): monitor response-size flag now enforced, host/timeout validation bounds added, entropy sample capped, BOM-prefixed fixtures parsed, success-only latency statistics, CAST_NAME value validation, source-file privacy scanning; 10 regression tests added (Q-001, Q-002; 48 offline tests total). No live TV contact.
- Offline review of the public get-air/vizio SmartCast client found no USB/storage/media enumeration field (U-004, E-027); live U-003 remains blocked by the safety/identity gate. A `MEDIA_STATE` playback field exists but was not tested.

## USB
A USB flash drive was reported physically connected. Enumeration, mount, media playback, boot, and application execution are **not verified** on this specimen.
- Manufacturer-documented (D24h-G9/D40f-G9 manual, 2019, pp. 9, 42-45, 50): USB thumb-drive media playback (music/video/photos), FAT32, supported-extension examples `.mp3`/`.jpg` etc.; not for external HDD/MP3 players/cameras/smartphones. D40f-G9 ports/outputs: 1 USB, 1 Ethernet, 2 HDMI, 1 Component, 1 Composite, 1 RF, audio out HDMI ARC/RCA/Digital Optical; Wireless-N (p.25). Complete codec/container matrix not published in cited pages.
- Manufacturer-documented (Firmware Information 156): USB `.utv` firmware update flow (FAT32, two files, "No Signal" input). Proprietary update container, not app/boot path.
- No documented USB boot-to-Linux, USB shell/ADB, autorun script, or arbitrary executable loading for this model. Do not write to or format the drive.

## External correspondence

- TPV platform identity and corresponding-source request sent on 2026-12-08; outgoing mail service confirmed dispatch. Response pending. See [request summary](docs/outreach/2026-12-08-tpv-source-request.md) and [correspondence register](docs/outreach-log.md).
- Other potential contacts remain unsent. Vizio's published DMCA contact is not a source-code request channel (E-070).

## Firmware lineage, boot chain and storage (2026-12-08)
- The update package's only version marker is its filename: `updatelogic.txt` is 18 bytes and reads exactly `4.600.601.0-10.utv`, and the record header carries OUI `00199D` and image `0x0156` but no semantic version (E-075).
- Vizio's public articles put different model groups on different builds of the same `4.600.601.x` line (Information 151: `4.600.601.0-8`; Information 152: `4.600.601.0-10`), so the version string identifies neither a model group nor a feature set. No public changelog for MG156 builds was found (E-076).
- Storage is best supported as **eMMC**: a same-SoC board (`MT5581PDUJ`, Panasonic `TNP4G633`) is documented with a Samsung `KLM4G1FEPD-B031` 4 GB eMMC in BGA-153. That is a different board; this set's device and capacity remain unmeasured (E-077).
- The MStar `mboot` reference chain (boot ROM -> IPL -> U-Boot -> kernel) is documented only for 2010-2012 platforms, and its headers prohibit reuse; MT5581's own boot chain and secure-boot state remain inferred and unknown (E-078).
- The radio's vendor firmware blob is binary-only with a no-reverse-engineering clause, so it is neither committed nor disassembled here; a GPLv2 replacement exists but is not hardware-qualified (E-079, E-080).

## Blockers / unknowns (exact blockers)
- No supported shell or arbitrary application execution path found on stock firmware (network control APIs only; USB update is signed/encrypted `.utv` only).
- Exact CPU core/clock, RAM, eMMC capacity, kernel version, userspace ABI/libc, filesystem layout, and USB controller/enumeration details unknown (not exposed by SmartCast APIs; no shell).
- DEBUG connector protocol, pinout, voltage, and baud unknown (visually labeled `DEBUG` only).
- CVE-2021-27944 / ViziOwn (MT5581VHBJ) applicability to this exact D40f-G9 firmware is **unverified** (same SCPL API family exists; CVE-listed models/firmwares differ). No exploit/auth-bypass/command-injection test executed or authorized.
- No exact-board Linux port/device tree: no MT5581/MTK5581 DTB target in Linux mainline (arm/arm64) or U-Boot at the recorded revisions (L-004), and no Vizio public MT5581 OSS source package found. A new port with device tree, drivers and boot chain would be required. A sibling MT5886/MG186 mainline 6.12 bring-up exists on V505-G9, and a Sony-released MT53xx/MT58xx Linux 3.10 tree covers Cortex-A53 parts (MT5890/MT5891); both are methodological references, not binary/address-compatible ports.
- No public MT5581/MTK5581 vendor source archive found (GitHub repo/code search, archive.org, Wayback CDX; 2026-12-08). The one Vizio Services manifest repository found is a six-file, unlicensed build manifest with no MT5581 content. Not proof that a private archive does not exist.
- Vizio CCS channel identified: in-TV Extras → About → License List offer (internet-connected only) plus a support-mediated request by phone/chat/text with a processing fee. Potential inquiries are recorded in [external research channels](docs/outreach-drafts.md), including a three-question technical set for the same support thread (service manual or parts list, any documented diagnostic interface, kernel and libc version); not sent. SFC v. Vizio concerns D32h-J09, not D40f-G9; the jury trial opened 2026-08-10 and, as of 2026-12-08, no verdict, judgment, settlement or published CCS model list was identified (SFC case page still stamped 2026-02-27; secondary reporting expects a verdict three to six months after conclusion). The pleaded model list remains V435-J01/D32h-J09/M50Q7-J01. On 2025-12-23 the court granted Vizio summary adjudication that GPLv2/LGPLv2.1 do not require supplying what is needed to reinstall modified software on the device; the recognised obligation is source that can be obtained and revised for use in other applications. Vendor source would therefore settle the kernel, ABI and driver questions but would not create an execution path (F-019/E-052).
- No exact-board service manual or schematic found; only parts listings, the radio module's FCC exhibits and a non-authoritative generic instruction sheet. The FCC exhibits are module-only by design: no mainboard, SoC or panel data exists there (E-061).
- FCC circuit diagram and RF-exposure report were retrieved; the user-manual and internal-photo exhibits remain inaccessible in the recorded retrieval attempts (E-068, E-069).
- No public `V400HJ9-D03` datasheet; panel timing, lane order and backlight electricals are inferred from the PE1/MD1 siblings (E-065).
- No ISED Radio Equipment List record was found for `12290A-W7LM1110`; the number is accepted from the label only (E-067). Public service-menu code MENU-1-9-9-9-Return is documented but was not entered; no developer mode/ADB/sideloading is documented.
- No documented USB boot-to-Linux or USB shell mode for this model.
- D40f-G9 exact supported codec/container/bitrate matrix not fully published in cited manual pages (examples only: .mp3/.jpg).
- Exact mainboard replacement sticker remains unverified; other label information is recorded in the [identification checklist](docs/owner-checklist.md).
- Exact board hardware still unmeasured. The SoC is sold publicly as `MT5581VHBJ/B` and related variants, and public board photographs show it under a heatsink, so SoC marking, RAM and eMMC part cannot be confirmed without disassembly (not authorized) or a legitimate shell (none found). The model shipped in several mainboard/panel revisions — at least twelve Vizio part numbers map to TP.MT5581.PB761 — so any result from another unit must record its exact part number.

## Next priorities
1. Keep repo/docs sanitized and tested; maintain the evidence ledger and the [study map](docs/study-map.md) (offline-first).
2. If a full codec/container matrix is needed, locate any additional Vizio-published spec sheet for D40f-G9; otherwise treat manual examples as the documented limit.
3. If safe/isolated/enclosed and identity-verified hardware is available, run only the read-only SmartCast monitor against the known single target (N-004..N-010/U-003) with local-only raw output; no scan/pairing/writes/exploits.
4. Do not attempt CVE applicability testing without separate explicit written authorization and a scoped non-destructive plan. **Not authorized.**
5. Keep Linux-agent/USB-boot tracks blocked until a legitimate, authorized execution path and measured ABI/kernel/storage exist.
6. Await the TPV source/identity response; any follow-up requires authorization. Other external requests remain unsent.
7. Monitor the SFC v. Vizio verdict and any CCS release (expected three to six months after trial conclusion; nothing published as of 2026-12-08); keep public archive and service-documentation searches open, prioritizing technician-gated schematics over repeated open-web searches.
8. Resume the archive thread only on a newly published `00199D-0156` modulus: no public source exists (F-016), there is no vendor PC-side updater, and device-side or private-key routes are excluded. The acceptance test and the full resume input are in the [study map](docs/study-map.md).
