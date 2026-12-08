# Experiment: F-009/F-010/H-005/H-006/D-001 — Source channels, identifiers and service documentation

- Record date / UTC time: 2026-12-08 (UTC date; exact time not recorded)
- Specimen label: D40F-G9-01 (reference only; no device contact)
- Model, board, firmware: Vizio D40f-G9 / TP.MT5581.PB761 / MT5581 family; installed system `4.600.601.0-8`, platform build `MTK5581-1.3.1127.946.1-b591289-793345a`
- Test catalog IDs: F-009, F-010, H-005, H-006, D-001
- Mode: offline (public-source review)
- Tool and version: GitHub REST/code search, archive.org advanced search, Wayback CDX, public web pages; no TV, network scan or account action
- Prerequisites and safety conditions: no device contact, no scan, no pairing, no firmware/USB action, no messages sent
- Expected observation: establish whether a legitimate complete-corresponding-source (CCS) channel exists, whether MT5581 vendor source is publicly archived, whether sibling identifiers improve reuse, whether exact-board service documentation exists, and which diagnostic interfaces are publicly documented

## Method

1. Reviewed the Software Freedom Conservancy v. Vizio record, court exhibits and current case status for the source-offer mechanics and model coverage.
2. Searched GitHub repositories and code, archive.org and Wayback CDX for MT5581/MTK5581/TP.MT5581 archives; inspected the one Vizio Services build-manifest repository that appeared.
3. Cross-checked a public Widevine device table for Vizio platform groupings and compared the V505-G9/MG186 case study's documented SoC with MT5581.
4. Searched for exact-board service manuals/schematics by board and Vizio part numbers.
5. Reviewed public Vizio service-menu and developer-interface documentation.

## Results

- **F-009 (OBSERVED; channel identified, model coverage unconfirmed).** Vizio's source offer is in the TV UI at Extras → About → License List and is visible only after the TV is internet-connected (SFC complaint and LWN summary). Requests are handled through Vizio support by phone/chat/text, not a public form; support escalates the request and quotes a processing fee (2025 court exhibit). SFC's case concerns model **D32h-J09**, not the D40f-G9; the court found a contractual duty to provide CCS for that purchased model, but this does not establish D40f-G9 coverage. The jury trial began 2026-08-10; no verdict was identified as of 2026-10-24, with a verdict expected within three to six months of trial conclusion. Historical public Vizio source is limited to `opensource-vizio` (5583/5586/5691/5693/5695/NT72690) and the 2016 `unitedcolorsofg/vizio_oss` (MT53xx/MT588x); no MT5581 package.
- **F-010 (OBSERVED; none found).** GitHub repository search returned 0 results for `MT5581`, `MTK5581` and `TP.MT5581`. Code search found no genuine MT5581 source archive; most hits were unrelated false positives. The `megharavi-globallogic/manifest` repository is a six-file, unlicensed Vizio Services build manifest (Makefile dated 2020, Snapcraft/Docker build structure) with no MT5581 content. archive.org has 0 items for `MT5581`; its Vizio/GPL hits are unrelated videos. Wayback CDX returned no captures for candidate Vizio GPL URLs. This is a negative search result, not proof that no private archive exists.
- **H-005 (OBSERVED grouping / INFERRED sibling architecture).** A public Widevine device table row groups `D24h-G9/D32f-F1/D32h-F0/D32h-F4/D32h-G9/D40f-G9/D43fx-F4` under `COMMON_MTK5581_2017/MT5581VHBJ`. This is third-party data and not a hardware measurement. The V505-G9/MG186 case study documents **MT5886**, 4× Cortex-A53, Mali-450 MP4, 1,038 MiB RAM and stock Linux 3.18.25, with a mainline 6.12 bring-up — a sibling platform, not the same SoC. MediaTek publishes no MT5581 product page; Wikipedia lists MT5582 as a 4× Cortex-A53 Full-HD part, so MT5581 is likely a sibling 1080p part, but that remains unverified.
- **H-006 (INCONCLUSIVE; not found).** No exact-board service manual or schematic was located. Public results are replacement-part listings (board TP.MT5581.PB761 and variants including TP.MT5581.PB861; Vizio part numbers `6M03M0004200R`, `6M03A0002W00J`, `6M03M0003J00R`, `6M03M0004V00R`, `6M03A0004L00J`, `6M03C000K000X`, `6M03M0003300R`, `6M03A0002300V`, `6M03A0003E00J`, `6M03C0003K000`, `6M03M0004110R`; panel V400HJ9-D03) and a generic manuals.plus "instruction manual" that is not authoritative service documentation. A ShopJimmy repair tutorial video exists but is not a schematic. Absence in public search is not proof that service documentation does not exist.
- **D-001 (OBSERVED; documented, not tested).** Public sources document the Vizio service/factory menu as MENU → 1 → 9 → 9 → 9 → Return/Back (also described as Menu, 1999, Back). It exposes panel calibration, white balance and firmware information; incorrect changes can affect display settings. No developer mode, ADB, sideloading or third-party SDK is documented for SmartCast (also confirmed by the fightback-consumer-tv guide). The service menu needs a display/remote and was not entered; no settings were changed.

## Outcome

OBSERVED for F-009, F-010, H-005 and D-001; INCONCLUSIVE for H-006. No live test was performed and no message was sent.

## Confidence and limitations

- F-009: confirmed that the offer and support-mediated request channel exist; unconfirmed whether Vizio will produce CCS for the D40f-G9 and whether the SFC case covers MT5581 models.
- F-010: confirmed for the searched public indexes at the time of review; private or unindexed archives may exist.
- H-005: grouping is third-party data; sibling architecture is inference, not a measurement of this board.
- H-006: public-search negative only; service documentation may exist in technician channels.
- D-001: key sequence is publicly reported, not verified on this specimen; entering the service menu is a live action requiring authorization and a display.

## Follow-up or stop reason

Draft the Vizio CCS request and maintainer questions in `docs/outreach-drafts.md`; do not send without owner approval. Keep public-source, service-documentation and SFC-verdict monitoring open. A service-menu check is a candidate live diagnostic only with authorization and a display; it is not a substitute for a legitimate shell.
