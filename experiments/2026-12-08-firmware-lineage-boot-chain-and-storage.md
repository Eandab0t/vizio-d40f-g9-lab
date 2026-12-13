# Firmware lineage, boot chain, storage and panel limits

Dated 2026-12-08. Four questions pursued from public sources only: what the MG156 package and Vizio's support pages say about the `4.600.601.x` line; what a public MStar bootloader tree does and does not document about this generation's boot chain; whether the board generation stores its firmware in eMMC or NAND; and what the `V400HJ9` family data actually constrains. A fifth section records the firmware blob's licence terms, because they decide what this repository may publish.

No device was contacted, no firmware was obtained, no dump was taken, and nothing was disassembled. The retained public update package was read locally for its own metadata only.

## 1. The `4.600.601.x` line: the version lives in the filename

The public MG156 package contains exactly two members, `4.600.601.0-10.utv` and `updatelogic.txt`. The text member is **18 bytes and reads `4.600.601.0-10.utv`** - the payload's filename and nothing else. The binary container's own 32-byte record header starts `BDC\tCDB\tBDC\tCDB`, version 1/1, key-header type 3, OUI `0x00199D`, image `0x0156`, then the record length. There is no semantic version field.

So the package's version identity comes from the filename and the download URL, not from anything inside the container. Two consequences that matter for later work:

- A recovered payload cannot be dated from its header; it has to be matched to a filename or an OTA record.
- The image id `0x0156` identifies the MG156 *group*, not a build. Different builds of MG156 would carry the same id and OUI.

**What Vizio's own pages show.** The support articles put different model groups on different builds of the same line:

| Article | Model group | Version stated |
| --- | --- | --- |
| Firmware Information 151 | D32h-F0, D32h-G0, D39f-F0, D48f-F0 | `4.600.601.0-8` |
| Firmware Information 152 | D24f-F1, D24f-G1, D32f-F1, D32f-G1, D32h-F1, D40f-F1, D43f-F1, D50f-F1 | `4.600.601.0-10` |
| Firmware Information 156 | D24h-G9, D32h-G9, D40f-G9 | page renders client-side; version not retrievable as text |

A public user report describes a D24h-G9 moving from `4.500.11.1-9` to `4.600.601.0-8`, delivered in batches by serial number.

That is enough to say the version string is **not** a model-group identifier and **not** a feature identifier: two groups in the same line sit on different builds, and the same build number appears for a 24-inch and a 50-inch model. No public changelog, release note or diff for MG156 builds was found, and the Vizio article itself documents only the update mechanics, not the changes. The honest answer to "what changed between MG156 builds" is that no public source states it.

## 2. Boot chain: documented for an older generation, inferred for this one

The public MStar `mboot` tree (plus U-Boot 2011.06) documents the chain for MStar TV SoCs of roughly 2010-2012:

1. **Boot ROM** runs first and reads platform parameters - MIU/DRAM initialisation and the boot device - from per-platform `bootrom_data_*` tables.
2. The ROM loads an **IPL** (`mboot`), which brings up DRAM and the storage controller.
3. `mboot` chain-loads **U-Boot**, which starts the **kernel**.

Three limits keep this from being a description of MT5581:

- **Generation.** The tree's platforms are code-named parts (`nugget`, `emerald`, `nike`, `nadal`, `monaco`, `milan` and others), with 25+ directories and no MT5581 or MT55xx entry. Its storage layer is NAND through the MStar FCIE controller.
- **Licence.** Its file headers carry a proprietary MStar notice stating that use, modification, reproduction, retransmission or republication is expressly prohibited without written permission, and that the software is MStar confidential information. **Nothing from that tree may be copied into this project** - not code, not register sequences, not addresses. It is cited only as evidence that this style of chain existed.
- **Silence.** It says nothing about secure boot, signature enforcement, partition layout or the boot device on MT5581.

So: *documented* for the older generation, *inferred* here. The inference is that MT5581 boots through a comparable ROM → IPL → U-Boot → kernel sequence because it is the same vendor lineage; that is a reasonable prior, not a measurement, and it must not be written as fact about this board.

## 3. Storage: eMMC is now the best-supported reading, from a different board

A public parts/teardown listing for a **Panasonic TX-32FSR500** (chassis `TNP4G633`, board `TZRNPD02HKVR`, dated 2018-09-04) names:

| Item | Value |
| --- | --- |
| SoC | `MediaTek MT5581PDUJ` (ARM) |
| RAM | 2× SK hynix `H5TQ4G63EFR` (DDR3) |
| Storage | `Samsung KLM4G1FEPD-B031`, **4 GB eMMC, BGA-153**, position IC8920 |

This is the first public source that names an eMMC part on an **MT5581** board, and it is the same SoC family as this set. It is still not this board: the PB761 could differ in device, capacity and package. The listing also contains an arithmetic error - it describes each `H5TQ4G63EFR` as 512 Mbit and totals 128 MB, which is wrong for that part - so only its named components are used, not its arithmetic.

Three weaker corroborations point the same way: general MStar Android-TV service guidance that programs `rom_emmc_boot.bin` and talks to eMMC through the MStar ISP tool; a public GPL kernel drop from another MStar TV that includes an `eMMCDrv` host driver; and a repair listing advertising an eMMC image for this exact board. The older `mboot` tree's NAND layer is evidence for the *earlier* generation, not against eMMC here.

**2026-12-09 corroboration.** Two more independent public sources name eMMC on an MT5581 board, both for the same Panasonic `TNP4G633` family as E-077:

| Source | What it states | Method and confidence |
| --- | --- | --- |
| tel-spb.ru board reference (E-081) | `MT5581PUIJ`, external DDR3 `H5TQ4G63EFR-RDC`, firmware memory `eMMC 4GB 4FPD3R`; three Panasonic models on the board | Third-party repair reference; no method stated |
| remont-aud.net dump listing (E-082) | `MT5581PUIJ`, archive chip list `eMMC Samsung 4FPD3R`, UFPI read, "verified personally by reflashing" | Third-party technician; method stated |

This removes the single-listing dependency: three independent sites now name eMMC on an MT5581 board, and two of them name the same `4FPD3R` device family. It does **not** identify this board's storage. All three component sources describe `TNP4G633`, a different Panasonic board, and none measures `TP.MT5581.PB761`. The exact device and capacity on this set remain unknown, and the 4 GB figure must not be transferred.

A document-grade source remains unread: Elektrotanya lists a 74-page Panasonic TX-32FSR500 KM41 service manual, but its download is gated by a Turnstile challenge (E-083). Until that or another manufacturer document is read, confidence stays **reported**, not documented.

**Confidence: reported, with three independent public sources at MT5581-board level.** The exact device and capacity on TP.MT5581.PB761 remain unknown. Anything finer - boot partitions, RPMB, wear state - is unmeasured and stays out of the docs.

## 4. Panel: what the family data constrains, and where it stops

`V400HJ9-D03` Rev C1 has no public datasheet. The `PE1`/`MD1` siblings document a 40-inch 1920 × 1080 panel with a **51-pin, 2-channel LVDS, 8-bit** interface, **12.0 V** typical supply and an **external WLED** backlight with no driver on the panel.

**What that does constrain:**

- A substitute panel must present the same interface type, channel count, bit depth and connector, and the board's panel timing table must match it.
- The panel rail is 12 V, so panel power does not come from the SoC's low-voltage rails.
- Backlight drive lives on the main assembly, not the panel, so a panel swap does not bring a backlight driver with it.

**What it does not constrain, and must not be filled in by guessing:**

- Exact timing: HTotal/VTotal, pixel clock, blanking, refresh. `60 Hz` for `D03` is inference from MD1 trade data.
- LVDS lane order, polarity and mapping. Two panels with the same 51-pin connector can still be wired differently.
- Backlight electricals: string current, PWM frequency, dimming curve, protection thresholds.
- Panel power sequencing and any EDID/TCON behaviour.

The family data therefore makes the *interface class* known and the *timing* unknown. That is where this stops; deriving a timing table from a sibling would be an invention, and the record says so.

## 5. Radio firmware: what the vendor licence permits, and the GPL alternative

`mediatek/mt7601u.bin` is covered by `LICENCE.ralink_a_mediatek_company_firmware`, whose terms are narrow:

- redistribution and use **in binary form, without modification**, are permitted if the copyright notice and disclaimer accompany it;
- Ralink/MediaTek names may not be used to endorse products;
- **no reverse engineering, decompilation or disassembly** is permitted;
- a limited, royalty-free patent grant applies to use of the software.

So the blob is redistributable but **not open source** (Debian ships it in non-free firmware). For this repository that settles three things: it must not be committed; it must not be disassembled or decompiled here, which also rules out analysing it as a research route; and if it were ever shipped alongside a build, its notice would have to travel with it.

**A GPL-compatible path exists, with caveats.** `matu6968/open-mt7601u-fw` is a GPLv2 (with non-GPL embedding exceptions) **RAM firmware reimplementation** for MT7601U, written against the in-tree `mt7601u` driver. It is installed under `/lib/firmware/updates/`, uploaded to the adapter's RAM at probe, and the driver continues to read board calibration from eFuse. Its own qualification record is candid: two images carried live WPA2-PSK/CCMP traffic on a phone hotspot, the full hardware release gate is still pending, the quiet LTO build has not been run on hardware, and WEP/TKIP paths await end-to-end validation. It was created 2026-11-21 and has six commits.

The consequence for Goal B is precise: a radio bring-up **can** be done without shipping the vendor blob, by using a GPL firmware - but that firmware is unqualified, and it only matters if a legitimate execution path on this television ever exists. It does not create one, and the television's kernel version is still unknown, so whether the in-tree driver is even present is unknown too.

## 6. What changed in the repository

- `docs/evidence-log.md` - E-075 to E-083.
- `docs/test-catalog.md` - F-022, F-023, H-021, H-022 and the evidence index groups.
- `docs/hardware-identification.md` - boot chain, storage and panel-limits section; firmware-licence row; CPU inference noted as disputed.
- `docs/component-inventory.md` - storage row now carries three independent same-SoC eMMC sources.
- `docs/compatibility-matrix.md` - same-SoC board row and open-firmware row.
- `STATUS.md` - firmware lineage, boot chain and storage summary.
- `PROGRESS.md` - 2026-12-09 storage-corroboration milestone.

## 7. Limits

- The firmware-lineage conclusion rests on two support articles whose text was visible; the MG156 article itself is client-rendered and its version line could not be read, so the set's current published version is taken from the recorded firmware search, not from that page.
- No changelog exists publicly; "no public source states what changed" is a negative search result, not proof that no internal release note exists.
- The eMMC evidence is three public sources for the same different board family (`TNP4G633`); none measures this board. The KM41 service manual exists but is gated (E-083).
- The repair reference also describes the SoC as 2x Cortex-A9, 32-bit (E-081), which conflicts with the repository's Cortex-A53 inference. That claim was not investigated here, so the core class is recorded as disputed.
- The boot-chain section describes an older generation from a tree whose licence forbids reuse; no MT5581 detail is claimed.
- Panel timing, lane order and backlight electricals remain unverified for `D03`.
- The open firmware is third-party, new, and self-reported; it has never run on this hardware.

## 8. Sources

| Source | Used for |
| --- | --- |
| Retained public MG156 ZIP and `.utv` (local, ignored) | `updatelogic.txt` content; record-header fields |
| Vizio support articles 151, 152 and 156 | Version line across model groups; absence of change notes |
| Public user report of a D24h-G9 update | Build progression `4.500.11.1-9` → `4.600.601.0-8`, batched rollout |
| Panasonic TX-32FSR500 parts/teardown listing (KenotronTV) | `MT5581PDUJ`, Samsung `KLM4G1FEPD-B031` eMMC |
| tel-spb.ru TNP4G633 board reference | `MT5581PUIJ`, DDR3, `eMMC 4GB 4FPD3R`, models on the board |
| remont-aud.net TX-32FSR500 dump listing | `MT5581PUIJ`, `eMMC Samsung 4FPD3R`, UFPI read, verified by reflash |
| Elektrotanya / electronica-pt KM41 manual listings | Existence and metadata of a 74-page service manual; download gated, not read |
| `neuschaefer/mstar-mboot` headers and platform documentation | Boot ROM/IPL/U-Boot chain; platform list; proprietary licence notice |
| linux-firmware `LICENCE.ralink_a_mediatek_company_firmware` | Binary-only redistribution, no-RE clause, patent grant |
| `matu6968/open-mt7601u-fw` README and `QUALIFICATION.md` | GPL firmware, load path, qualification state |
| Innolux `V400HJ9-PE1` specification; `MD1` trade data | Panel interface, supply, backlight topology |
