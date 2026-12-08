# Experiment: F-013/F-014/F-015 — MG156 update container: format identification, structural model and key-coverage limit

- Record date / UTC time: 2026-12-08 (UTC date; exact time not recorded)
- Specimen label: D40F-G9-01 (reference only; no device contact)
- Model, board, firmware: Vizio D40f-G9 / TP.MT5581.PB761 / MT5581 family; package declares `4.600.601.0-10`, installed system `4.600.601.0-8`
- Test catalog IDs: F-013, F-014, F-015
- Mode: offline (static analysis of a locally retained vendor package)
- Tool and version: Python 3.11.9 standard library (`zipfile`, `hashlib`, `struct`, `zlib`, `lzma`, `bz2`, `math`); OpenSSL 3.5.9 present on the host but not used for decryption; published UTV format documentation and one open-source extractor's public key set, read only
- Prerequisites and safety conditions: package already held in ignored local storage; no vendor binary committed; no decryption attempted beyond the public key set; no firmware execution; no network access to the TV; no TV contact, flash, USB or pairing action
- Expected observation: determine whether the container is a structured archive with recoverable layout, and whether any recoverable plaintext exists offline

## Method

1. Hashed the ZIP and listed its members from the central directory (F-004/F-005 repeated for identity).
2. Parsed the `.utv` as a chain of self-describing records, starting at offset 0 and advancing by the record length field; verified the magic at every step and that the chain terminates exactly at the file size.
3. Tabulated every header field across all records to establish which fields vary.
4. Tested payload recoverability on six records (first, second, third, middle, second-to-last, last): zlib (wbits 15), raw deflate (-15), gzip (31), lzma and bz2, both on the payload as-is and after skipping 16 bytes.
5. Tested cipher shape: XOR of three payload pairs (entropy and printable ratio), 16-byte block repetition within and across records, and a 4 KiB-block entropy sweep of the whole file.
6. Compared the locally derived header layout with the published UpdateTV structure, then recovered the plaintext key header with each public UTV RSA modulus (`pow(header, 65537, n)`) and tested for the documented signature.

Steps 1–5 were performed before the published structure was consulted; step 6 depends on it.

## Results

**F-013 (OBSERVED; container is a structured UpdateTV archive).**

- ZIP: 506,045,930 B, SHA-256 `28456439317a290a7acb65ea3ff569ce3d2eb15e8461bf0a73af45ba7927face`. Members: `4.600.601.0-10.utv` (506,045,600 B, stored) and `updatelogic.txt` (18 B).
- The `.utv` is a chain of **243 records**, each `32 + payload` bytes. The 32-byte clear header is: 16-byte signature `BDC\tCDB\tBDC\tCDB\t`, `clear_header_version` = 1, `key_header_version` = 1, `key_header_type` = 3, 1 pad byte, `oui` = `0x00199D` (6557), `mg` = `0x0156` (342), `module_size` (LE32, total record length).
- Only `module_size` varies. Record lengths: 39,520 (record 0), 2,097,568 (241 records), 492,192 (last). Payloads: 39,488 / 2,097,536 / 492,160 B; payload total 506,037,824 B; chain end equals file size exactly (difference 0).
- Every payload size is `256 + 16k`, i.e. a 256-byte key header followed by a whole number of 16-byte AES blocks.
- `mg` = `0x0156` printed as `{:04X}` is `0156`, matching `MG156` and the vendor support article number; `oui` `00199D` matches the OUI used by other Vizio UTV packages.
- Structure matches the published UpdateTV layout: clear header, 256-byte RSA-encrypted key header, AES-128-CBC component data (zero IV, no padding), component directory signature `BDC\tCOM\tDIR\tSTR\t`, module header `BDC\tMOD\tSIG\tHDR\t`, decryption trailer `CDB\tBDC\tCDB\tBDC\t`; the first record is the component directory.
- Consequence: the container is a **component/module archive**, not a raw filesystem image or a plain boot image.

**F-014 (OBSERVED; payload is opaque to every offline test).**

- All five codecs fail on all six sampled records, with and without a 16-byte prefix.
- No keystream reuse: XOR of payload pairs gives entropy 7.9993–7.9994 bits/byte and 37–39 % printable bytes.
- No ECB structure: zero repeated 16-byte blocks within either of two 131,096-block payloads.
- Exactly one 16-byte block is duplicated across two records, at payload offset 256 in both. Under zero-IV CBC that is the expected behaviour for an identical first plaintext block, i.e. two modules beginning with the same `BDC\tMOD\tSIG\tHDR\t` header. This corroborates the zero-IV model rather than exposing plaintext.
- Whole-file sweep: 123,546 blocks of 4 KiB, none below 7.5 bits/byte; the earlier 1 MiB sample measured 7.999841.
- Conclusion: no plaintext, no standard compression and no naive cipher weakness. Recovery requires the key material.

**F-015 (BLOCKED; no public key covers this model group).**

- The public UTV key set carries exactly two entries for OUI `00199D`: `00199D-0274` and `00199D-3118`. There is no `00199D-0156` entry and no wildcard for the OUI.
- Applying each modulus to the first record's key header with exponent 65537 produced no ending in the documented signature (tails `9b9c3c63…` and `b6642152…`), i.e. neither key belongs to this model group.
- The recovery step is therefore blocked on one specific input: the RSA modulus for model group `00199D-0156`.

## Outcome

OBSERVED for F-013 and F-014; BLOCKED for F-015. No live test, no message and no decryption with unavailable keys.

## Limitations

- Format identification rests on the observed field behaviour plus published documentation for the same container family; no Vizio or MediaTek document was obtained.
- Only two public moduli exist, so the key-coverage negative is complete for the public set but says nothing about other groups' keys.
- The module list, versions and offsets remain unknown; nothing about the on-device partition table follows from the update layout even once the directory is readable.
- The 4 KiB entropy sweep excludes the final partial block.

## Follow-up or stop reason

Stop. Further work on this package is cryptographic, not analytical: it needs the `00199D-0156` modulus (a public Vizio PC-side updater binary, or another package of the same model group). Do not attempt key recovery from the television. Recorded as question 1 in the [study map](../docs/study-map.md).
