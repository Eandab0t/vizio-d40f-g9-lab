# FCC exhibits, wireless architecture and board evidence

Date: 2026-12-08. Scope: read-only document work. Nothing here was measured on the TV, and the set was not opened, powered or contacted. All identifiers below are public regulatory or parts-trade data; no serial, MAC, DIID or unique barcode appears in this file.

## Why this cycle exists

Owner-read label values arrived (2026-12-08), which made regulatory and parts documentation searchable by exact identifier for the first time: FCC ID `2AC23-W7LM1110`, Canadian certification `12290A-W7LM1110`, Vizio part number `10231000233`, serial prefix `LINIXTAU`, panel `V400HJ9-D03 Rev C1`, wireless part `317GAAWF672TCL`. This record covers the four documents that search produced. Two of them changed a fact the project had recorded wrongly.

## 1. What the FCC filing actually contains

Filing `2AC23-W7LM1110`, grantee **Hui Zhou Gaoshengda Technology Co., LTD** (GSD), product code `W7LM1110`, equipment class DTS - Digital Transmission System, single modular approval. Original grant 2016-12-27; class II permissive change 2018-05-16. Frequency 2412-2462 MHz; conducted output 0.2065 W; 20 and 40 MHz modes. Test firm Shenzhen UnionTrust (2018 filing) and Centre Testing International (2016 filing).

Exhibit set as listed by the public index (all marked available):

| Exhibit | Document id | Date | What it is |
| --- | --- | --- | --- |
| User Manual (product specification, title 产品规格书) | 3240694 | 2016-12-27 | 15 pages, 1.1 MB |
| Block Diagram | 3240682 | 2016-12-27 | 1 page |
| Schematic | 3240692 | 2016-12-27 | 1 page, 64 KB |
| Circuit Diagram (class II) | 3851915 | 2018-05-16 | 1 page, 80 KB |
| Internal Photos | 3240687 | 2016-12-27 | 473 KB |
| Internal Photos (class II) | 3851911 | 2018-05-16 | 602 KB |
| External Photos | 3240686 / 3851910 | 2016 / 2018 | 519 KB / 1.4 MB |
| Label / ID location | 3240688 | 2016-12-27 | 52 KB |
| Test Report | 3240684 / 3851908 / 3851916 | 2016 / 2018 | 3.6-5.1 MB |
| MPE Report | 3240685 | 2016-12-27 | 8 pages, 181 KB |
| Modular Approval Letter | 3240690 | 2016-12-27 | 117 KB |
| Declaration of Difference | 3851912 | 2018-05-16 | 816 KB |

Retrieval result, stated honestly: only the 2018 **Circuit Diagram** PDF could be read in full. The manual, MPE report and internal-photo PDFs return HTTP 403 to this workstation through both `fccid.io/m/<sha>.pdf` and the FCC EAS endpoint, so their contents are known only from index metadata and, for the MPE cover, from a search-engine snippet of the PDF's first page (report `EED32I00297002`, models `W7LM1110` and `W7LM1110A`, standards 47 CFR 1.1307/1.1310 and KDB 447498 D01 v06, result PASS, issued 2016-12-19). That is metadata, not a read of the body.

**Scope limit that matters for the whole project:** this filing covers the **radio module only**. It contains no mainboard schematic, no SoC, no panel data, no backlight, no power-supply topology and no boot chain. The FCC route is structurally empty for a television: the host is a Part 15 Subpart B unintentional radiator and the only certified radio is this module. Nothing in the filing can answer a Goal A hardware question, and nothing in it should be quoted as if it described the TV.

## 2. The circuit diagram changes two recorded facts

The 2018 circuit diagram (document 3851915, one page, 80,342 bytes, file sha256 `2cc03d43…a18be`) extracts as machine-readable text. It shows one IC, `MT7601U-QFN40-5X5` (IC1), with the full 40-pin QFN pin list; a 40 MHz crystal (X1, 2.5 × 3.2 mm); an **IPEX** antenna connector; an RF matching network (1 nH/2.7 nH/18 nH inductors, 1.2-10 pF capacitors); and an on-module step-down regulator (`VIN 4`, `LX/SW 3`, `FB 5`, `EN 1`, 1 µF in, 1 µF out) producing the 1.2 V core rail from 3.3 V.

The host-side connector is **12 pins**, and the pin names are unambiguous:

| Pin | Name | Meaning |
| --- | --- | --- |
| 1 | VCC33 | 3.3 V supply |
| 2 | VCC33 | 3.3 V supply |
| 3 | USB_D- | USB 2.0 data |
| 4 | USB_D+ | USB 2.0 data |
| 5 | GND | ground |
| 6 | RESET | module reset |
| 7 | WoWLAN | wake-on-WLAN signal |
| 8-12 | GND | ground |

Consequences, each of which corrects or sharpens an earlier record:

1. **The module's supply is 3.3 V, not 5 V.** The 2016 schematic shows the same 12-pin list (`VCC33 1`, `VCC33 2`, `USB_D- 3`, `USB_D+ 4`, …), so this is not a one-revision quirk. The 5 V figure in the earlier wireless table is the **USB bus** voltage in the chipset's nominal description, not this board's input: no VBUS pin exists on the module, and only D+/D- cross to the host. The 3.3 V rail feeds the module's own regulator, which makes 1.2 V.
2. **It is a 12-pin header, not an 8-pin connector.** The earlier "8-pin 1.25 mm" wording is wrong for this module. Pins 8-12 are ground; there is no separate 5 V input to mistake for a pin.
3. **It is soldered/wired down, not a removable USB device.** USB is the *logical* interface (D+/D- to an on-SoC host controller); physically the module terminates in a pin header with a reset line and a WoWLAN line. A "USB Wi-Fi dongle" description of this part is wrong in the way that matters if anyone plans to unplug it or expect a USB-A connector inside the set. The 2016/2018 internal photographs would confirm the mounting, but they could not be retrieved (403); the header pinout is the documentary basis, and it is sufficient to falsify "removable USB device".
4. **Antenna:** IPEX/u.FL connector on the module, with the matching network on-board, so the antenna is a separate part connected by coax, not printed on the module.

What remains unread: shield-can construction, exact module dimensions, the antenna's gain and the EEPROM contents. Those are in the internal photos and product specification, both blocked here.

## 3. Mainline Linux support for the radio, audited from source

Read from `torvalds/linux` master on 2026-12-08 (`drivers/net/wireless/mediatek/mt7601u/`):

| Property | Value | Source |
| --- | --- | --- |
| Driver | `mt7601u`, mac80211-based, module name `mt7601u` | `Kconfig`, `Makefile` |
| First merged | Linux 4.2 (commit `c869f77d`, authored 2015-05-26 by Jakub Kicinski) | commit message; LKDDb lists 4.2-4.20, 5.0-5.19, 7.4-rc+HEAD |
| Kconfig deps | `MAC80211` + `USB` | `Kconfig` |
| Firmware | `mediatek/mt7601u.bin`, requested via `MODULE_FIRMWARE`; linux-firmware lists version 34 and the Ralink/MediaTek redistribution licence | `usb.c`, linux-firmware `WHENCE` |
| USB IDs | `0b05:17d3`, `0e8d:760a/760b`, `13d3:3431/3434`, `148f:7601/760a/760b/760c/760d`, `2001:3d04`, `2717:4106`, `2955:0001/1001/1003`, `2a5f:1000`, `7392:7710` | `usb.c` device table |
| Advertised interface modes | **`BIT(NL80211_IFTYPE_STATION)` only** | `init.c:610` |

The 2015 commit message says it plainly: *"The driver supports only station mode. I'm hoping to add AP support when time allows."* Eleven years later the master tree still advertises station only. OpenWrt closed its AP-mode bug with *"The upstream linux driver simply doesn't support AP mode at all."*

So the earlier repository line — that the mainline driver "imposes no interface-type restriction" — is **wrong**, and is corrected here. What this means for the project:

- **Client Wi-Fi only** on a mainline kernel. Joining an existing network, yes; hosting an access point or running a soft-AP on the TV, not without patching the driver.
- **Monitor mode / injection is contradicted by the source.** Third-party wiki tables list monitor and injection as supported for this chip; the kernel source advertises station only, which is the stronger evidence. Treat monitor mode as unverified and probably unavailable without a driver change.
- **AP mode exists only in the vendor driver** (`DPO_MT7601U_LinuxSTA_3.0.0.4_20130913`, published by MediaTek). MediaTek's own product page lists "Linux AP" alongside station support. A vendor-driver build is a separate, out-of-tree, GPL source drop with its own kernel-version friction — not the same thing as `mt7601u`.
- **Kernel config needed** for even client mode: `CONFIG_USB` (host controller), `CONFIG_MAC80211`, `CONFIG_CFG80211`, `CONFIG_MT7601U`, the firmware blob in `/lib/firmware/mediatek/mt7601u.bin`, plus a regulatory database and a supplicant/network manager in userspace. None of that is exotic, which is the point: **if a shell and a suitable kernel ever exist, the radio needs no reverse engineering**, only modules and firmware.

**Keep the two silicons separate.** The MT7601U is a 1T1R 2.4 GHz USB Wi-Fi chip with its own QFN-40 package, crystal, regulator and antenna connector, connected to the TV SoC by USB D+/D- and a wake line. The MT5581 is the television SoC that runs the OS and drives the panel over LVDS. They are different dies on different buses with different drivers. Every "MT7601U" statement above says nothing about MT5581, and the panel and backlight sections say nothing about either.

Goal mapping: for Goal B (headless appliance), this radio is a **client uplink of last resort** — 2.4 GHz, single stream, 150 Mbps PHY at best, mainline-supported, no AP. It is not a path to control, not an execution path, and not evidence about the SoC.

## 4. The three candidate mainboard numbers

These are replacement-compatibility references supplied by the owner. None is a physically verified specimen part number, and no document here shows a board carrying one of them. What the listings support:

| Number | Where it appears | What the listing states | Strength |
| --- | --- | --- | --- |
| `6M03A0003E00J` | ShopJimmy, LINIXTAU/LINIXTAV/LINIXTBV listing | "Also replaces part number"; also "Manufacturer Part Number: Vizio 6M03A0003E00J" | Vendor cross-reference, tied to this serial family |
| `6M03M0004200R` | ShopJimmy same listing; TVPartsGuy listing | "Also replaces part number"; TVPartsGuy prints the board sticker line as `TP.MT5581.PB761 / 6M03M0004200R / U19041041` with `PANEL NUMBER: V400HJ9-D03` | Vendor cross-reference with a board-sticker triple; strongest of the three |
| `6M03C0003K000` | ShopJimmy same listing | **"Manufacturer Part Number: Vizio 6M03C0003K000"**, not in the "also replaces" list | Vendor cross-reference only in that listing |
| `6M03C0003K000` (again) | Encompass, Vizio's official replacement-parts channel, model D40FG9 variation `LINIXTM` | Listed as "Mainboard", $144.95, in stock | **Official parts-channel listing** — the only one of the three with a first-party Vizio distributor behind it |

So all three numbers are genuinely associated with the D40F-G9 line, and the panel number `V400HJ9-D03` travels with the board in the same listings. But the associations are **compatibility folklore** in the strict sense used by this project: a parts seller's cross-reference, not a document from Vizio or the board maker. The one upgrade in confidence is `6M03C0003K000` appearing in Encompass's catalogue for this model. The one downgrade is that the three numbers do **not** co-occur on a single board sticker in any listing; `6M03M0004200R` is the only one shown that way.

Adjacent numbers that appear in the same trade, useful for falsification later: `6M03A0002W00J` / `6M03M0003J00R` (LINIXTKW), `6M03M0004V00R` / `6M03A0004L00J`, `6M03M0003300R` / `6M03A0002300V`, `6M03C000K000X` (a different suffix), and `TP.MT5581.PB756` for the D43FX-F4. The existence of `PB756` shows the board family spans models; a `PB761` result does not automatically transfer.

**Consequence for the specimen:** the owner's `10231000233` is the Vizio part number on the set, and it does not appear in any public listing found. A unit-specific service record would be the only way to bind it to one of the three candidates. Until then, the specimen is "a `TP.MT5581.PB761` D40f-G9 in the `LINIXTAU` family", and no candidate number should be written as its board number.

## 5. Panel and backlight

`V400HJ9-D03 Rev C1` is the panel the owner read. No datasheet for the `D03` suffix was located. What the family documents establish, from Innolux specifications that are public:

| Property | Value | Source and transferability |
| --- | --- | --- |
| Family | Innolux V400HJ9, 40 inch, 1920 × 1080 | V400HJ9-PE1 product specification v1.0, 2017-11-24 (public PDF mirror) |
| Interface | 2-channel LVDS, 8-bit, 51-pin connector | PE1 specification; V400HJ9-MD1 trade specifications agree (51 pins) |
| Panel supply | 12.0 V typical | MD1/PE1 trade specifications; PE1 pins 48-51 are VCC +12 V |
| Backlight | White LED, **no driver on the panel**; PE1 is an open cell with no backlight at all, MD1-style parts carry the LED array only | PE1 specification; MD1 trade listing |
| Colour / contrast | 16.7 M (8-bit), 5000:1 typical | MD1 trade listing; PE1 states 16.7 M |
| Timing | 60 Hz | MD1 trade listing |

The `D03` suffix is listed by trade sellers as a 40-inch a-Si TFT with a built-in WLED backlight and no backlight driver — consistent with the family, but that is a seller description, not a datasheet. **Resolution, LVDS lane mapping, and exact timing for `D03` are therefore inferred from siblings, not documented for this suffix.** Do not treat them as measured.

Backlight parts that do carry identifiers, from the parts trade: strips `JL.D40071330-202CS-M` and `PC65276C`, sold as a set of three, with the marking `INNOLUX_40_D03_3X7_3030C_D6T-2D1_7S1P` appearing as a cross-reference. That marking reads as **3 strips × 7 LEDs in series × 1 parallel**, 3030-package LEDs — a plausible 21-LED string per set, but the reading is a decode of a part marking, not a datasheet. The main board/power-supply assembly drives them; there is no separate LED driver board in the listings.

Panel conclusion for Goal A/B: the display is a standard 1080p 2-channel LVDS panel with an external LED string. Any future host would need a 2-channel LVDS transmitter and a backlight boost driver, neither of which exists on the SoC's documented interfaces here. The panel is a **display**, not a peripheral that can be repurposed as a second computer.

## 6. Vendor source, and the one real new channel

The Vizio channel is unchanged (no MT5581 drop; `E-036`). New ground opened by `TP.MT5581` is that the board naming is TPV's, and TPV/TP Vision publishes a GPL offer in its Philips manuals:

> "TP Vision Europe B.V. hereby offers to deliver, upon request, a copy of the complete corresponding source code … please write in English to **open.source@tpv-tech.com**" — Philips TV user manual, legal information section

That is a real, documented compliance address, and TPV is the ODM whose naming convention the board follows. It is **not** established that TPV made this Vizio board, and the GPL obligation for a Vizio-branded set runs to Vizio, not to a contract manufacturer. The draft in [outreach drafts](../docs/outreach-drafts.md) §1c therefore asks an identity question first (is `TP.MT5581` a TPV platform, and is a source package held for it) and only then the source request, with an explicit note that a redirect to Vizio is a satisfactory answer.

No public MStar/MediaTek BSP tree with MT5581 and a matching panel init was found. `linux-chenxing` covers older MStar set-top/camera SoCs; OpenIPC lists three MStar chips with no build for any of them; the public Sony MT53xx/MT58xx tree remains the nearest transferable artefact and still does not name MT5581 (`E-039`).

## 7. What this cycle did not establish

- The module's internal construction, shield can and antenna gain: internal photos and product specification are behind a 403.
- The Canadian filing's contents: no ISED REL record for `12290A-W7LM1110` was found by public search; the number is accepted from the owner's label and remains unconfirmed against a regulator record.
- Which of the three candidate numbers, if any, is on this specimen.
- `V400HJ9-D03` timing, lane order and backlight electricals.
- Anything about MT5581's CPU, RAM, storage, kernel or boot chain. The radio documents say nothing about the SoC, and the board documents say nothing about either.

## Sources

- FCC ID `2AC23-W7LM1110` index and exhibit metadata (fccid.io), read 2026-12-08.
- Circuit Diagram, document 3851915 (2018-05-16), text extracted from the public PDF.
- Schematic, document 3240692 (2016-12-27), partial text extraction.
- MPE Report, document 3240685, cover page via search index only.
- `torvalds/linux` master, `drivers/net/wireless/mediatek/mt7601u/{usb.c,init.c,mac.c,Kconfig}`, and linux-firmware `WHENCE`, read 2026-12-08.
- MediaTek MT7601U product page (specifications and vendor Linux driver link).
- Linux wireless documentation, MediaTek driver page.
- ShopJimmy LINIXTAU listing, TVPartsGuy listing, Torres TV Parts, Encompass model page, AVSystemParts parts list, reviewed 2026-12-08.
- Innolux V400HJ9-PE1 product specification v1.0 (2017-11-24) public mirror; V400HJ9-MD1 trade specifications.
- Philips TV user manual, legal information (TP Vision GPL offer).
