# Project status

Last reconciled: 2026-12-07.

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

## USB
A USB flash drive was reported physically connected. Enumeration, mount, media playback, boot, and application execution are **not verified**. Firmware Information 156 documents an official `.utv` update flow; ordinary media functionality is a separate research question. No USB execution path has been documented. Do not write to or format the drive.

## Blockers / unknowns (exact blockers)
- No supported shell or arbitrary application execution path found on stock firmware (network control APIs only; the reviewed USB update uses a proprietary `.utv` container).
- Exact CPU core/clock, RAM, eMMC capacity, kernel version, userspace ABI/libc, filesystem layout, and USB controller/enumeration details unknown (not exposed by SmartCast APIs; no shell).
- DEBUG connector protocol, pinout, voltage, and baud unknown (visually labeled `DEBUG` only).
- CVE-2021-27944 / ViziOwn (MT5581VHBJ) applicability to this exact D40f-G9 firmware is **unverified** (same SCPL API family exists; CVE-listed models/firmwares differ). No exploit/auth-bypass/command-injection test executed or authorized.
- No exact-board Linux port/device tree / no Vizio public MT5581 OSS source package found (GitHub API enumeration on 2026-12-07: 20 repos, chipset families 5583/5586/5691/5693/5695/NT72690 only).
- No documented USB boot-to-Linux or USB shell mode for this model.

## Next priorities
1. Keep repo/docs sanitized and tested; maintain evidence ledger (offline-first).
2. Compare ViziOwn's MT5581VHBJ / CVE-2021-27944 claims against the exact target platform/SCPL version at document level only (no exploit execution).
3. Read Vizio-Root MG186 case study and record non-transferable assumptions (different board/SoC family/toolchain).
4. If any future live test is considered, limit to read-only documented SmartCast observation on the confirmed target only; no exploit, no auth bypass, no pairing, no writes, no scans.
5. Decide whether separate explicit authorization is ever warranted for a scoped, non-persistent CVE applicability test. **Not authorized by this status.**

## Reproducibility

See the [test catalog](docs/test-catalog.md), [baseline report](experiments/2026-12-07-baseline.md) and [data management policy](docs/data-management.md). The catalog separates previously recorded observations from planned or blocked tests. No new physical test is claimed by the repository reorganization.
