# Component inventory

Evidence-backed inventory of the D40f-G9 specimen as of 2026-12-08. Every row names its source and a confidence level. Nothing here was measured on the board; no disassembly, probing or power work was done. Confidence vocabulary follows the rest of the repository: **confirmed** (physical or first-party document), **documented** (manufacturer or regulator document), **reported** (trade listing or third party), **inferred** (reasoning from a sibling part), **unknown** (no evidence).

Unique identifiers and specimen-specific serial information are withheld.

| Item | Identifier | Evidence | Confidence | Notes / what would raise confidence |
| --- | --- | --- | --- | --- |
| Television | Vizio D40F-G9 | Physical rear label; SmartCast deviceinfo (E-001) | Confirmed | — |
| Vizio part number for the set | `10231000233` | Physical label | Confirmed (label) | Does not match any public parts listing found; a Vizio service record would bind it to a board number |
| Mainboard | Innolux `TP.MT5581.PB761` | Physical board label; earlier board photo (E-002) | Confirmed | Board family spans models: `TP.MT5581.PB756` is listed for the D43FX-F4 |
| Candidate replacement numbers | `6M03A0003E00J`, `6M03M0004200R`, `6M03C0003K000` | Trade listings (E-064) | Reported (compatibility) | **Not verified as this specimen's board number.** Only `6M03M0004200R` appears on a printed board-sticker line in a listing; `6M03C0003K000` appears in Vizio's official parts channel for model D40FG9 |
| SoC | MediaTek MT5581 / MTK5581P family, sold as `MT5581VHBJ/B` | Platform strings in deviceinfo (E-003); trade listings (E-037) | Confirmed at family level | Exact die marking hidden under a heatsink in every public photograph; no datasheet located |
| RAM | Unknown | — | Unknown | Needs a shell, a heatsink removal (not performed) or a vendor parts list |
| Storage | eMMC; device and capacity unknown | Three independent public sources describe the same-SoC Panasonic `TNP4G633` board as eMMC: a parts/teardown listing naming Samsung `KLM4G1FEPD-B031` 4 GB (E-077), a repair reference naming `eMMC 4GB 4FPD3R` (E-081), and a technician dump listing naming `eMMC Samsung 4FPD3R` and verified by reflashing (E-082); a technician listing advertises an eMMC image for this exact board (E-072) | Reported (type, three independent sources at board-family level); unknown (device, capacity) | Not measured on this board; all three component sources describe `TNP4G633`, not `TP.MT5581.PB761`; the teardown's RAM arithmetic is inconsistent, so only its named parts are used |
| Wireless module | GSD `W7LM1110`, PCB marking `W7L`, Vizio part `317GAAWF672TCL` | Physical label; FCC filing (E-061, E-062, E-069); vendor cross-reference (E-051) | Confirmed (module), documented (electrical) | 3.3 V on a 12-pin header, USB D±/RESET/WoWLAN, IPEX connector, PIFA antenna 3 dBi, 2.4 GHz 1T1R, no Bluetooth |
| Wireless silicon | MediaTek MT7601U, QFN-40 5×5 | Circuit diagram text: `MT7601U-QFN40-5X5` (E-062) | Documented | Mainline `mt7601u` driver, station mode only (E-063) |
| Wireless firmware | `mediatek/mt7601u.bin` (linux-firmware v34) | linux-firmware `WHENCE`; `MODULE_FIRMWARE` (E-063) | Documented | Required before the radio can be brought up on any host |
| Panel | Innolux `V400HJ9-D03` Rev C1, 40 inch | Physical label; ShopJimmy/TVPartsGuy/Torres listings | Confirmed (label) | Family 1920 × 1080, 2ch LVDS 8-bit, 51-pin, 12 V, external WLED (E-065) |
| Panel timing / lane map | — | Sibling V400HJ9 documents only | Inferred | No `D03` datasheet located; do not treat as measured |
| Backlight | 3 LED strips: `JL.D40071330-202CS-M` or `PC65276C`; marking `INNOLUX_40_D03_3X7_3030C_D6T-2D1_7S1P` | ShopJimmy bundle listing | Reported | Marking reads as 3 strips × 7 series × 1 parallel, 3030 LEDs; driven from the main assembly, no driver on the panel |
| Power supply | Integrated with the main board ("Main Board / Power Supply" assemblies) | ShopJimmy, TVPartsGuy, Torres listings | Reported | No separate PSU board identified in the trade; mains section is on the same assembly (safety note applies) |
| IR / remote receiver | `6M02M0000G00R` IR board; `6M02M0000800R` external keyboard; `6915B0000M000` remote | Encompass model page for D40FG9 | Reported | Official parts channel; IR protocol and code set not documented |
| Speakers | `S08-b1`, 8 Ω, 11 W | AVSystemParts parts list | Reported | Impedance/power are seller data |
| Keyboard/control PCB | `KB-6160` | AVSystemParts parts list | Reported | Physical button board; no schematic |
| Tuner | Unknown | — | Unknown | Not named in any listing; requires a board photo or service data |
| USB | 1 × USB-A port, media playback documented | User manual (E-022); STATUS USB section | Documented (port) | Controller and enumeration remain unknown; a USB flash drive is physically inserted (E-011) |
| `DEBUG` header | 4-position, marked `DEBUG` | Visual report (E-010) | Reported | Pinout, voltage, protocol and baud unknown; not probed |
| Ethernet | 1 × RJ45, headless boot works | SmartCast monitor + power-cycle correlation (E-004) | Confirmed | PHY part unknown |

## Confidence gaps worth closing, cheapest first

1. **Board-sticker number on the specimen** — a photograph of the sticker with any barcode redacted, or a Vizio service lookup by part number `10231000233`. This binds the unit to (or excludes) the three candidate numbers without opening anything.
2. **Panel label revision** — already read as `Rev C1`; a `D03` datasheet would convert timing and lane data from inferred to documented.
3. **IR board and tuner markings** — visible only with the back off, which was not done.
4. **CPU/RAM/eMMC** — require a shell or a heatsink removal; both remain blocked.
