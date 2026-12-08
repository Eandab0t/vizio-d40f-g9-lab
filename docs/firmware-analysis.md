# Firmware analysis

## Observed installed versions (confirmed, read-only)

- Platform build: `MTK5581-1.3.1127.946.1-b591289-793345a`
- System version: `4.600.601.0-8`
- SCPL/API: `3.0.9-2450.0001`
- Cast build: `1.50.243780`

An earlier observation (same confirmed hardware identity) showed platform component build `MTK5581-1.3.1119.943.1-a4dbf13-8cd88c6` while system version, SCPL/API, and Cast build remained the same. No update was initiated by this project. Cause unknown; dual-slot/component reporting is a hypothesis only.

## Official update package (located and inspected offline)

Vizio support (serial-confirmed lookup performed locally) listed `4.600.601.0-10` as most recent for this D40f-G9.

- Support article: https://support.vizio.com/s/article/Firmware-Information-156?language=en_US
- Official package: https://cdn.vizio.com/misc/FW/MG156/71582904638.zip

Offline inspection (2026-12-07, read-only):
- ZIP size: 506,045,930 bytes.
- Contents: `updatelogic.txt` (18 bytes; text `4.600.601.0-10.utv`) and `4.600.601.0-10.utv` (506,045,600 bytes).
- `.utv` header bytes begin: `42 44 43 09 43 44 42 09 ...` (`BDC<TAB>CDB<TAB>...`), followed by high-entropy data.

Interpretation: proprietary Vizio/MTK update container; consistent with signed/encrypted packaging. No plaintext kernel, boot image, root filesystem, or userspace extracted. The package is a firmware update, not a Linux installer or application package.

## Update container structure (2026-12-08, offline)

The `.utv` is not a single opaque blob; it is a chain of self-describing records. Fields read directly from the file:

| Field | Offset | Observed |
| --- | --- | --- |
| Signature | 0 | `BDC\tCDB\tBDC\tCDB\t` (16 B) |
| `clear_header_version` | 16 | 1 |
| `key_header_version` | 17 | 1 |
| `key_header_type` | 18 | 3 (RSA, alternate) |
| reserved | 19 | 0 |
| OUI | 20 | `0x00199D` |
| image (MG) | 24 | `0x0156`, printed `0156` = MG156 |
| record length | 28 | LE32, total record size |

- 243 records; the record length is the only field that varies; the chain covers 506,045,600 B with zero remainder.
- Record payload is always `256 + 16k` bytes: a 256-byte RSA-signed key header followed by AES-128-CBC data (zero IV, no padding). The first record is the component directory; later records are transport units, each with its own clear header and key header. Whether one module spans several records cannot be settled without the directory.
- Published structure for the same container family gives the remaining identifiers: component directory `BDC\tCOM\tDIR\tSTR\t`, module header `BDC\tMOD\tSIG\tHDR\t`, decryption trailer `CDB\tBDC\tCDB\tBDC\t`.
- Recovery requires the RSA modulus for model group `00199D-0156`. The public key set covers `00199D-0274` and `00199D-3118` only, and neither recovers this package (F-015).
- No plaintext kernel, boot image, root filesystem or userspace has been extracted. The package is a signed update archive, not a Linux installer.

## Decision

- Do not install/flash experimentally (broken panel, unverified recovery, no known path to custom Linux).
- Do not commit the ZIP/`.utv` or any extracted binary.
- No plaintext OS was extracted; cryptographic verification, decryption and key extraction are outside the current scope.
