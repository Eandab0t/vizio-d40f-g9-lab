# Firmware analysis

## Observed installed versions (confirmed, read-only)

- Platform build: `MTK5581-1.3.1127.946.1-b591289-793345a`
- System version: `4.600.601.0-8`
- SCPL/API: `3.0.9-2450.0001`
- Cast build: `1.50.243780`

An earlier session observation (same confirmed hardware identity) showed platform component build `MTK5581-1.3.1119.943.1-a4dbf13-8cd88c6` while system version, SCPL/API, and Cast build remained the same. No update was initiated by this project. Cause unknown; dual-slot/component reporting is a hypothesis only.

## Official update package (located and inspected offline)

Vizio support (serial-confirmed lookup performed by owner in browser) listed `4.600.601.0-10` as most recent for this D40f-G9.

- Support article: https://support.vizio.com/s/article/Firmware-Information-156?language=en_US
- Official package: https://cdn.vizio.com/misc/FW/MG156/71582904638.zip

Offline inspection (2026-12-07, read-only):
- ZIP size: 506,045,930 bytes.
- Contents: `updatelogic.txt` (18 bytes; text `4.600.601.0-10.utv`) and `4.600.601.0-10.utv` (506,045,600 bytes).
- `.utv` header bytes begin: `42 44 43 09 43 44 42 09 ...` (`BDC<TAB>CDB<TAB>...`), followed by high-entropy data.

Interpretation: proprietary Vizio/MTK update container; consistent with signed/encrypted packaging. No plaintext kernel, boot image, root filesystem, or userspace extracted. The package is a firmware update, not a Linux installer or application package.

## Decision

- Do not install/flash experimentally (broken panel, unverified recovery, no known path to custom Linux).
- Do not commit the ZIP/`.utv` or any extracted binary.
- Offline container analysis is the limit without vendor keys; decryption/key extraction is out of scope.
