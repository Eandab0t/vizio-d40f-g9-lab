# Outreach dispatch and platform source review

Dated 2026-12-08. Records the repository side of the owner-approved §1c correspondence, then four independent research strands: the remaining FCC exhibits, the Vizio/ODM question, public MStar bootloader coverage for MT5581, and the radio's non-source dependencies.

Nothing here was measured on the television. No mail was sent from this workstation, no mail account or SMTP was used, no firmware was obtained, and no device was contacted. Every finding below comes from a public document read on 2026-12-08.

## 1. Correspondence: approved and going out

| Item | Value |
| --- | --- |
| Recipient | `open.source@tpv-tech.com` (the GPL address TP Vision prints in its Philips manuals) |
| Subject | GPL/LGPL corresponding source request - Vizio D40F-G9, mainboard TP.MT5581.PB761 |
| Approval | Owner, 2026-12-08; the archived file carries the approval timestamp |
| Status | Approved; dispatch in progress from the owner's own account |
| Archived text | [docs/outreach/2026-12-08-tpv-source-request.md](../docs/outreach/2026-12-08-tpv-source-request.md), verbatim |
| Status log | [docs/outreach-log.md](../docs/outreach-log.md) |

The message asks an identity question first - whether `TP.MT5581.PB761` is a TP Vision/TPV platform - and treats a redirect back to Vizio as a satisfactory answer. It states that no fee is agreed for the source itself. It carries no serial number, MAC address, barcode, purchase record, personal address or network detail. A reply is data, not instruction, and would be held under `local-only/` and summarised without private identifiers.

Two repository consequences, both recorded rather than assumed: the pre-existing §1c draft is **superseded** by the approved text (the approved version is longer and adds device details, six numbered requests and the no-fee statement), and the status remains "dispatch in progress" until the owner confirms sending. No reply is recorded, and no expectation about one is written down.

## 2. FCC exhibits: the MPE report is recoverable, the photos are not

The earlier attempt used `fccid.io/m/<sha256>.pdf`, which returns 403. The exhibit list exposes a per-document path scheme instead, and one document is readable through it:

| Document | Path tried | Result |
| --- | --- | --- |
| MPE report `3240685` | `/2AC23-W7LM1110/RF-Exposure-Info/MPE-Report-3240685.pdf` | **Read** (8 pages, report `EED32I00297002`) |
| User Manual `3240694` | `/2AC23-W7LM1110/User-Manual/User-Manual-3240694.pdf` | HTTP 403 |
| Internal Photos `3851911` (2018) | `/2AC23-W7LM1110/Internal-Photos/Internal-Photos-3851911.pdf` | HTTP 403 |
| Internal Photos `3240687` (2016) | `/2AC23-W7LM1110/Internal-Photos/Internal-Photos-3240687.pdf` | HTTP 403 |

**What the MPE report settles.** The antenna is a **PIFA with 3 dBi gain**; maximum conducted peak power is **23.15 dBm** at 2462 MHz, giving EIRP 26.15 dBm / 412.10 mW; the evaluation distance is **20 cm**, producing **0.082 mW/cm²** against a 1.0 mW/cm² limit - **PASS**. Both model numbers `W7LM1110` and `W7LM1110A` are covered, but only `W7LM1110` was tested, "since the modules ontology, antenna type and antenna gain are all the same, only the antenna size is different". The test software was `MT7601USB.exe`, and the report refers to `EED32I00297001` for the power measurement and to that report for the construction photographs.

**One conflict, reconciled rather than hidden.** The MPE report describes the EUT as "Power Supply: DC 5V". That is the USB bus the module was tested on, not the host header: the 2018 circuit diagram shows `VCC33` on pins 1-2 with an on-module 3.3-to-1.2 V regulator (E-062). Both statements are true at different points in the chain. The earlier "5 V, 8-pin" record most likely came from exactly this kind of test-house description, which is why the 5 V figure kept resurfacing.

**One label correction.** Document `3240694` is the **User Manual** exhibit, not a product specification. The filing has no separate product-specification exhibit; the closest item is a confidential Operational Description whose metadata only is public. Earlier notes that called `3240694` a product specification are corrected here.

**What remains unknown.** The shield can, module dimensions, mounting and host-board relationship are in the internal photographs, which stayed 403 on the direct path as well. Following the stopping rule: the 403s are recorded once, and this line of retrieval is closed. A different network or a browser session may retrieve them; nothing in this repository depends on it any more.

## 3. Vizio side: no source portal, and an ODM finally named first-party

**No public OSS portal exists.** The only documented source routes remain the in-TV Extras → About → License List offer and a support-mediated request (F-009). Vizio publishes `copyright@vizio.com` and a Copyright Agent postal address for DMCA claims; that is an infringement-notice channel, **not** a GPL source channel, and addressing a source request there would be a category error. The corporate Legal Department address is public but equally not a source channel.

**Vizio's own filings name its contract manufacturers.** The FY2023 Form 10-K states that Vizio outsources manufacturing to "BOE, Foxconn, Innolux, KIE, Tonly, TPV and Zylux", which "purchase components and assemble" the products. The 2021 Form S-1 gives the earlier picture: purchases for 2018, 2019 and 2020 from Innolux ($166.3M / $622.2M / $687.7M), CTTUS ($285.5M / $170.1M / $122.1M) and AmTRAN ($166.7M / $125.9M / $17.9M), with the AmTRAN supply relationship terminated in November 2020.

That is the first first-party statement that **TPV manufactures Vizio televisions**, which is a real strengthening of the `open.source@tpv-tech.com` route: the hypothesis is no longer only "the board follows TPV's naming convention". It still does not establish that TPV built *this* board. The 2018-2019 purchase figures point at Innolux, CTTUS and AmTRAN as the volume suppliers in the years this set was made, so `LINIXTAU` cannot be mapped to a build house from public records. The draft's identity-first framing was the right one.

## 4. MT5581 platform: an open MStar bootloader, for older silicon

`neuschaefer/mstar-mboot` is a public MStar `mboot` plus U-Boot 2011.06 tree with per-platform directories for **25+ MStar TV SoCs**, named by code word: `nugget`, `emerald`, `einstein`, `einstein3`, `nike`, `nadal`, `clippers`, `celtics`, `monaco`, `miami`, `madison`, `milan`, `amethyst`, `agate`, `kriti`, `nikon`, `eagle`, `eiffel`, `edison`, `muji`, `napoli`, `keres`, `kaiser`.

**No MT5581 platform directory, and no MT55xx generation.** Its storage layer is NAND through the MStar FCIE controller, not eMMC, which places it in an earlier generation than this board. Its `sboot/src/<platform>/bootrom_data_*.c` files do document how MStar describes boot ROM loading and MIU (DRAM) initialisation per platform, which is genuinely useful background for *what an MStar boot chain looks like* - and nothing more.

Provenance is not established: the tree is a vendor BSP-style drop of unknown release status. It is therefore used as a naming and architecture reference only. No code, address, register or configuration from it is copied into this project, and the MG186 rule applies by extension.

**Storage type, from third-party service practice.** A technician's public video listing advertises an **eMMC backup image** for "VIZIO modelo D40F-G9 placa TP.MT5581.PB761". Separately, general MStar Android-TV service guidance describes the MStar ISP tool writing `rom_emmc_boot.bin` through a debug panel, and UART debug consoles at **115200 baud** with `loady`/`loadx`/`boot` commands. Neither is about this exact board's firmware, and the guidance covers MSDxxx/MSD6Axxx Android TV SoCs rather than MT5581. Taken together they make **eMMC** the reasonable expectation for the storage device and corroborate that MStar TV boards of this era commonly expose a UART console.

Two limits matter. The backup is third-party material and was **not** obtained; no dump, image or firmware enters this repository. And "MStar boards commonly have a UART console" is background, not evidence about the four-position `DEBUG` header on this board, whose pinout, voltage and protocol remain unknown and which remains unprobed and unauthorised.

## 5. Radio dependencies: one blob, and that is the whole story

linux-firmware's `WHENCE` records `mediatek/mt7601u.bin`, version 34, with "Licence: Redistributable. See LICENCE.ralink_a_mediatek_company_firmware for details". The mainline driver is GPL and requests exactly that file; calibration and EEPROM/efuse data live on the module and are read over USB, not shipped as a host file; the usual userspace is `wpa_supplicant`, which is BSD-licensed.

So the answer to the question asked is: **yes, the firmware blob is the radio's only non-source host dependency.** That has a precise consequence for Goal B. If a shell were ever obtained, the radio is the one subsystem that could be brought up end-to-end from public, redistributable pieces without any MT5581 vendor source: GPL driver, one redistributable blob, standard supplicant. It is also the subsystem that matters least for Goal A, because identifying the radio never needed firmware at all (E-050/E-063). The blob is redistributable but not open source, and it is not committed here - both because the licence is proprietary and because the repository's checks forbid binary blobs.

## 6. Board numbers, refined

A parts listing keyed to `D40F-G9-LINIXTAU` carries all three candidate numbers in one record: manufacturer part numbers `6M03A0003E00J` and `6M03C0003K000`, visible numbers `6M03A0003E00J` and `6M03M0004200R`, and board numbers `TP.MT5581.PB761 / V400HJ9-D03`. That is the first single vendor record in which all three co-occur, which slightly strengthens `6M03A0003E00J` and `6M03M0004200R` as numbers actually printed somewhere on units of this version family. It is still a vendor record with separate fields, not a photograph of one sticker, and it still does not bind any number to this specimen. The classification does not change: replacement compatibility references, not verified specimen part numbers.

## 7. What changed in the repository

- `docs/outreach/2026-12-08-tpv-source-request.md` - the approved text, verbatim.
- `docs/outreach-log.md` - neutral dated status, follow-up rule, and the statement that no reply exists.
- `docs/outreach-drafts.md` - §1c marked superseded; the rest stay unsent drafts.
- `STATUS.md`, `docs/owner-checklist.md`, `docs/study-map.md` - the "should §1c be sent?" question is recorded as decided.
- `docs/evidence-log.md` - E-069 to E-074.
- `docs/hardware-identification.md`, `docs/component-inventory.md`, `docs/compatibility-matrix.md`, `docs/test-catalog.md` - antenna gain, storage expectation, and the two new prior-art rows.

## 8. Limits

- FCC photography, module dimensions and mounting remain unread; only the RF-exposure report was recovered.
- The 403s may be network-specific; the attempt is recorded once and not repeated.
- SEC filings were read as text extracts, not paginated PDFs; the manufacturer list is quoted from the 10-K and the purchase figures from the S-1.
- `mstar-mboot` provenance is unverified and its generation predates MT5581; no transferability is claimed.
- The eMMC indication is a third-party listing plus general service practice, not a measurement of this set.
- No reply from TPV exists, and none is characterised.

## 9. Sources

| Source | Used for |
| --- | --- |
| `fccid.io/2AC23-W7LM1110` exhibit list and `/RF-Exposure-Info/MPE-Report-3240685.pdf` | Antenna gain, power, exposure result, EUT description |
| Vizio Holding Corp. Form 10-K, FY2023 (SEC EDGAR) | Contract manufacturers including TPV |
| Vizio Holding Corp. Form S-1, 2021 (SEC EDGAR) | 2018-2020 purchases by manufacturer; AmTRAN termination |
| `vizio.com/termsofuse` | `copyright@vizio.com` as the DMCA/copyright-agent contact |
| `github.com/neuschaefer/mstar-mboot` and its platform documentation | MStar platform list, NAND storage layer, boot ROM data files |
| Technician video listing and MStar Android-TV service guidance (search results, 2026-12-08) | eMMC backup advertised for this board; 115200 UART and ISP practice in general |
| linux-firmware `WHENCE`; Buildroot `linux-firmware.mk` | `mt7601u.bin` v34 and its redistributable licence |
| GoTVParts listing for `D40F-G9-LINIXTAU` | Co-occurrence of the three candidate numbers |
