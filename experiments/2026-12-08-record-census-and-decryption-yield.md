# Experiment: F-017/F-018 — Record census, shared-first-block result and decryption yield forecast

- Record date / UTC time: 2026-12-08 (UTC date; exact time not recorded)
- Specimen label: D40F-G9-01 (reference only; no device contact)
- Model, board, firmware: Vizio D40f-G9 / TP.MT5581.PB761; package `4.600.601.0-10` (MG156)
- Test catalog IDs: F-017, F-018
- Mode: offline (static analysis of the retained package)
- Tool and version: Python 3.11.9 standard library (`struct`, `hashlib`, `collections`)
- Prerequisites and safety conditions: retained package in ignored storage; no decryption; no TV contact; no firmware execution
- Expected observation: catalogue every record from its clear header, test whether the size classes imply module roles, and state exactly what the shared ciphertext block does and does not prove

## Method

1. Walked the record chain and recorded offset, length, OUI and image id for every record.
2. Grouped records by length and computed the ciphertext length for each class.
3. Hashed the 256-byte key header of every record and counted distinct values.
4. Read the first and last 16-byte ciphertext block of every record and grouped records by value.
5. Compared the resulting module-granularity arithmetic with the published extraction result for a sibling Vizio package.

## Results

**F-017 (OBSERVED; census).**

| Class | Records | Record length | Ciphertext | Offsets |
| --- | --- | --- | --- | --- |
| Directory | 1 (index 0) | 39,520 | 39,232 | 0 |
| Module | 241 (indices 1-241) | 2,097,568 | 2,097,280 | 39,520 … 503,455,840, step 2,097,568 |
| Module (last) | 1 (index 242) | 492,192 | 491,904 | 505,553,408 … 506,045,600 |

- All 243 records carry OUI `0x00199D` and image id `0x0156`; ordering is strictly ascending with no gaps or overlaps (chain sum equals the file size).
- Every ciphertext length is a multiple of 16, as the format requires.
- The 241 module records carry 2,097,280 bytes, i.e. exactly **2 MiB + 128**.
- Key headers: **243 distinct** 256-byte blobs — each record has its own signed key header, so they are not literal copies.

**F-018 (OBSERVED; one AES key and one plaintext prefix across the module set).**

- The first ciphertext block takes only **two** distinct values in the whole file.
  - `5ac017e951e21baa9e2b6bd5ede8c277` — **242 records**, indices 1-241 and 242.
  - `cd47e5058cf56d79d4a97db9f53936ff` — **record 0 only**.
- The last ciphertext block is distinct in all 243 records.

What this **proves**, given the documented parameters (AES-128-CBC, zero IV per record):

1. Every module record begins with the **same 16-byte plaintext block**. Identical ciphertext under CBC with a zero IV requires identical key *and* identical plaintext block; a collision under different keys is a 2^-128 event.
2. Records 1-242 therefore use the **same AES key**, even though each carries a different signed key header. This is exactly the behaviour of the documented "fast decrypt" path, where a module reuses the initialised key when OUI and image id match.
3. Record 0 does not share that prefix. It is consistent with being the component directory, which would begin with a different signature.

What it **does not prove**:

- It does not reveal the 16 bytes. That they are the module-header signature `BDC\tMOD\tSIG\tHDR\t` is an **inference** from the published format, not an observation.
- It does not show that record 0 uses a different key; only that its first plaintext block, or its key, differs.
- It does not indicate a duplicated or repeated module. The remaining 131,080 blocks of each stream differ; nothing after the first block repeats.
- It says nothing about module contents, component boundaries, or key recoverability.

**Inference from module granularity (labelled, with falsifiers).**

- A sibling Vizio package of the same container family reports 345,407,828 bytes over 165 modules (mean ≈ 2.09 MB) and 42,181,120 bytes over 21 modules (≈ 2.01 MB). Our module class is 2,097,280 ciphertext bytes, effectively 2 MiB.
- **Inference:** the archive holds roughly 242 modules of ~2 MiB plus a directory, i.e. about 482.5 MiB of component content, split between one or more components whose boundary is invisible in the clear headers.
- **Falsifier:** decryption showing module sizes that are not ~2 MiB, or a component count other than the two the sibling package shows.
- The 128-byte residual per module (2,097,280 − 2,097,152) is consistent with the 16-byte decryption trailer plus padding, but the exact split is unknown; the true plaintext length is stored in the encrypted key header. **Falsifier:** the `plaintext_length` field after decryption.
- The small record is **not** demonstrated to be a bootloader. It is the first record, and the format places the component directory first; a preloader or boot image would be a module inside a component, not the directory. **Falsifier:** decryption showing record 0 begins with something other than the directory signature.

## Decryption yield forecast (falsifiable)

If the `00199D-0156` modulus were obtained, the first decode would produce the component directory, then reassembled components. From the sibling package, expect an OTA component and a RECOVERY component.

| Open question | Answerable from the archive alone? | How |
| --- | --- | --- |
| Component count, names, versions, sizes, module granularity | Yes | Component directory: names, versions, sizes, module counts, offsets, per-module SHA-256 |
| SoC core type and count | Yes, if a device tree is present | `cpu` nodes in an appended DTB |
| RAM capacity | Yes, if a device tree is present | `memory` node `reg` |
| DTB / board name and SoC compatible string | Yes, if a device tree is present | `model` and `compatible` properties |
| Kernel version, ABI and libc | Yes | Version string in the boot image; ELF machine type of binaries in the OTA |
| Driver set actually shipped | Partly | Device-tree nodes and module/binary names; loaded-vs-built remains unknown |
| DEBUG header UART base and baud | Partly | UART node address gives the base; baud and pinout remain unknown |
| Secure-boot enforcement | **No** | Fuse/boot state is a property of the device, not the package |
| eMMC part number and capacity | **No** | A device tree names the controller, not the fitted part |
| Panel and backlight revision | **No** | Not carried in an update image |
| HDCP key state, actual clocks, thermal behaviour | **No** | Device-only |

Falsifiers for the whole table: if the RECOVERY component is not a boot image, or carries no appended device tree, every "Yes" row that depends on it drops to device-only.

## Outcome

OBSERVED for F-017 and F-018. No decryption, no live test.

## Limitations

- Cipher-parameter assumptions come from the published format and are corroborated by this package's structure, not from a vendor document.
- The sibling module arithmetic is third-party reported, not measured here.
- The yield forecast is a forecast; no component has been decoded.

## Follow-up or stop reason

Stop until the modulus exists. The resume input and acceptance test are recorded in the [study map](../docs/study-map.md).
