# Hardware identification

| Field | Value | Confidence |
|---|---|---|
| TV | Vizio D40f-G9 | Confirmed (read-only SmartCast deviceinfo) |
| Mainboard | TP.MT5581.PB761 | Confirmed (board label/photo; public repair metadata matches) |
| SoC family | MediaTek MT5581 / MTK5581P | Confirmed at family/platform level (deviceinfo/platform strings) |
| Platform build (observed) | `MTK5581-1.3.1127.946.1-b591289-793345a` | Observed after power-cycle confirmation |
| System version | `4.600.601.0-8` | Observed |
| SCPL/API | `3.0.9-2450.0001` | Observed |
| Cast build | `1.50.243780` | Observed |
| Display | Broken/disconnected | Observed |
| Network | Headless Ethernet boot confirmed | Confirmed |
| DEBUG connector | Four-position connector marked `DEBUG` on PCB | Visual observation (reported); protocol/pinout/voltage/baud unknown |
| USB | Flash drive physically connected | reported; enumeration/mount/boot unverified |

## Physical label observations (2026-12-08)

These are physical label observations, not measurements. Specimen-specific serial values are withheld.

| Field | Value | Confidence |
| --- | --- | --- |
| TV | Vizio D40F-G9 | Confirmed (label) |
| Vizio part number | `10231000233` | Confirmed (label); no public listing match found |
| Model-version family | Withheld | Confirmed (label); serial information withheld |
| Mainboard | Innolux `TP.MT5581.PB761` | Confirmed (label), consistent with the earlier board photo |
| Panel | Innolux `V400HJ9-D03` Rev C1 | Confirmed (label) |
| Wireless module | `W7LM1110`, PCB marking `W7L` | Confirmed (label) |
| Wireless part marking | `317GAAWF672TCL` | Confirmed (label); matches the vendor cross-reference in E-051 |
| FCC ID | `2AC23-W7LM1110` | Confirmed (label); filing read, E-061 |
| Canadian certification | `12290A-W7LM1110` | Confirmed (label); no REL record located, E-067 |

Candidate replacement board numbers `6M03A0003E00J`, `6M03M0004200R` and `6M03C0003K000` are **replacement-compatibility references, not this specimen's verified part number**; see E-064 and the [component inventory](component-inventory.md).

## Identity correlation (confirmed)

During the recorded power-cycle correlation, the SmartCast device disappeared when power was removed and returned with the same identity and fresh uptime after power restoration. This established target identity without relying on private identifiers in this repo.

Private identifiers (serial, MAC, DIID, local IP) are intentionally omitted. Keep them only in a gitignored local inventory.

## Inference ladder (2026-12-08)

Reasoning only; nothing in this table is a measurement. Each row names what would falsify it.

| Claim | Status | Basis | Falsifier |
| --- | --- | --- | --- |
| MediaTek TV SoC in the MT58xx line | Confirmed | Deviceinfo platform string; part sold as MT5581VHBJ/B | - |
| MT5581 is a sibling of MT5582/MT5886/MT5891, not the same die | Inferred | Distinct part numbers and distinct platform strings; no die data | A vendor document or die photograph showing renamed silicon |
| CPU is 64-bit ARM (Cortex-A53 class) | Inferred (disputed) | MT5890/MT5891 in the Sony-released MT58xx tree are Cortex-A53 and 5581 sits in the same line; a third-party board reference instead describes `MT5581PUIJ` as 2x Cortex-A9, 32-bit (E-081) | A vendor tree or userspace containing only 32-bit (armv7) binaries, or a core-type read |
| A vendor drop would ship Linux 3.10/3.18/4.x with MTK display, eMMC, USB, audio, video-decode and IR drivers, plus the in-tree `mt7601u` USB Wi-Fi driver for the fitted module | Inferred | Driver naming in MTK mainline and in sibling vendor trees; module silicon confirmed as MT7601U (wireless section above) | A drop built on a monolithic vendor driver model, or shipping none of those drivers |
| The update package is authenticated (signed key header, encrypted payload) | Confirmed for the package | Container structure (E-043) | - |
| The boot chain enforces those signatures on this board | Unknown | Not observable without a shell or UART | A vendor statement, or a shell showing an unlocked boot state |
| `ro.board.platform` is `MT5581VHBJ` on this unit | Reported | Third-party write-up covering affected sets | A read on this specimen showing another value |

## Wireless module (2026-12-08, documented)

| Fact | Value | Source | Confidence |
| --- | --- | --- | --- |
| Module | GSD `W7LM1110` / `W7LM1110A`, 1T/1R USB module | Manufacturer product specification v2.0, 2016-11-24 | Documented (manufacturer) |
| Silicon | MediaTek **MT7601U** | Same document, section 1 and the 3.1 block diagram; EEPROM vendor/product IDs `0x148F` / `0x7601` | Documented (manufacturer) |
| Bands | 2.4 GHz only: 2400-2497 MHz (b/g), 2400-2483.5 MHz (n). No 5 GHz | Same document, sections 4.1 and 4.3 | Documented |
| Capability | 802.11 b/g/n, 20 and 40 MHz, up to 150 Mbps | Same document; FCC grant lists 20/40 MHz modes | Documented |
| Bluetooth | **None.** No Bluetooth in the block diagram, frequency tables or filing; FCC equipment class is DTS, not DSS | Specification + FCC ID `2AC23-W7LM1110` | Documented (absence) |
| Regulatory | 2412-2462 MHz, 0.2065 W conducted, single modular approval, OEM installation only | FCC filing, grant dated 2016-12-27 with a 2018 class II change | Documented |
| Antenna | PIFA, **3 dBi** gain; RF-exposure evaluation at 20 cm gives 0.082 mW/cm² against a 1.0 mW/cm² limit (PASS) | FCC RF-exposure report `EED32I00297002`, exhibit 3240685, read 2026-12-08 (E-069) | Documented (test report) | The antenna actually fitted and its placement in the set are in the internal photographs, which remain unread |
| Electrical | **3.3 V** on pins 1-2 of a **12-pin** header; pins 3-4 are USB D-/D+, 5 GND, 6 RESET, 7 WoWLAN, 8-12 GND; an on-module regulator makes the 1.2 V core rail. No VBUS pin | 2018 circuit diagram, document 3851915, text read 2026-12-08 (E-062) | Documented (regulator exhibit) | The earlier "5 V, 1 A, 8-pin" wording was the chipset's USB-bus description, not this board's input; the user-manual exhibit returned 403 and the filing contains no separate product-specification exhibit (E-069) |
| Fitted part | Vizio `317GAAWF672TCL` (`W7LM1110`) is listed for D40F-G9 versions `LINIXTAU`/`LINIXTAV`; the `A` variant (`317GAAWF654TCL`) is listed for D40f-E1/D43f-E1/D50f-E1 | Parts-vendor listings | Reported |
| Mainline driver | `mt7601u`, mac80211-based, module name `mt7601u`, merged in Linux 4.2 (commit `c869f77d`, 2015-05-26); Kconfig depends on `MAC80211` and `USB` | Linux master `Kconfig`, `usb.c`, commit message, read 2026-12-08 (E-063) | Documented (source) | The TV's own kernel version is still unknown |
| Firmware | `mediatek/mt7601u.bin`, linux-firmware version 34, redistributable under the Ralink/MediaTek licence | linux-firmware `WHENCE`; `MODULE_FIRMWARE` in `usb.c` | Documented | Required before the radio can be brought up on any host |
| AP mode | **Not supported by the mainline driver.** `interface_modes` is `BIT(NL80211_IFTYPE_STATION)` only, and the 2015 merge commit says "supports only station mode"; OpenWrt closed its AP bug as "upstream does not support AP mode at all". AP exists only in MediaTek's out-of-tree vendor driver | `init.c` line 610 and commit `c869f77d`; OpenWrt issue 8106; MediaTek product page (vendor AP driver) | Documented (source) | Third-party wiki tables listing AP/monitor/injection conflict with the source; the source is stronger evidence |

What this settles:

- The television's radio is **2.4 GHz 802.11n only**, matching the manual's "Wireless-N" for D40f-G9 against "Wireless-AC" for D50x/V-series. A 5 GHz or 11ac expectation for this model is wrong.
- The radio is a **USB interface on an in-tree driver**, soldered to the main board through a 12-pin header rather than being a removable dongle. Any future host-OS work needs `mt7601u` plus `mediatek/mt7601u.bin`, not a vendor Wi-Fi blob.
- On a mainline kernel the radio is **client-only**: station mode is the only advertised interface type. Hosting an access point would need the vendor driver or a patch.
- **No Bluetooth radio is documented** for this hardware, so BLE-dependent accessories (for example a BLE voice remote) have no documented radio path on this model. Voice control documented by Vizio runs through the phone application.
- The FCC grant is for 2412-2462 MHz at 0.2065 W conducted; the module is OEM-install-only and mobile/fixed, which is why the host, not the module, carries the end-product approvals.
- The RF-exposure evaluation assumes a **3 dBi PIFA and 20 cm separation**, and passes with margin. Those are the module's own assumptions; the antenna fitted and its position in the set are in the unread photographs (E-069).
- The test report describes the EUT as `DC 5V`, which is the USB bus it was tested on; the host header is `VCC33` (E-062). The two statements describe different points in the chain and do not conflict.

Falsifier: the D40f-G9 shipped in many revisions, so a unit could be fitted with a different card. The marking on the card settles it; that is one line of the [identification checklist](identification-checklist.md).

## Panel (2026-12-08, documented at family level)

| Fact | Value | Source | Confidence |
| --- | --- | --- | --- |
| Panel | Innolux `V400HJ9-D03` Rev C1, 40 inch, 1920 × 1080 | Physical label; parts listings | Confirmed (label) |
| Interface | 2-channel LVDS, 8-bit, 51-pin connector | V400HJ9-PE1 product specification v1.0 (2017-11-24); V400HJ9-MD1 trade data | Documented for siblings; **inferred** for `D03` |
| Panel supply | 12.0 V typical (PE1 pins 48-51 are VCC +12 V) | PE1 specification | Documented for PE1; inferred for `D03` |
| Backlight | External white-LED strips, no driver on the panel; PE1 is an open cell with no backlight at all | PE1 specification; MD1 trade listing; strip listings | Documented / reported |
| Backlight parts | 3 strips, `JL.D40071330-202CS-M` or `PC65276C`; marking `INNOLUX_40_D03_3X7_3030C_D6T-2D1_7S1P` | ShopJimmy bundle listing | Reported (marking decode) |
| Timing | 60 Hz | MD1 trade data | Inferred for `D03` |

No `V400HJ9-D03` datasheet was located, so lane order, exact timing and backlight electricals remain inferred from sibling suffixes. The panel is a display endpoint, not a repurposable computer: any future host would need an LVDS transmitter and a backlight driver that this SoC does not expose as a general interface.

## Boot chain, storage, panel limits and radio licensing (2026-12-08)

### Boot chain

- For MStar TV SoCs of the `mboot` generation (roughly 2010-2012), the chain is **boot ROM -> IPL/mboot -> U-Boot -> kernel**, with per-platform boot-ROM tables supplying MIU/DRAM initialisation and the boot device. That is documented for those platforms only (E-078).
- For MT5581 it is **inferred**, on vendor lineage rather than evidence. The reference tree has no MT55xx platform and its file headers prohibit use or reproduction, so nothing was copied from it.
- Not established for this board: secure-boot state, partition layout, boot-device order, recovery mode.

### Storage

- **eMMC** is the best-supported reading. Three independent public sources describe the same-SoC Panasonic `TNP4G633` board as eMMC: a parts/teardown listing names a Samsung `KLM4G1FEPD-B031`, 4 GB, BGA-153 at IC8920 (E-077); a repair reference names `eMMC 4GB 4FPD3R` (E-081); and a technician dump listing names `eMMC Samsung 4FPD3R`, read with UFPI and verified by reflashing (E-082). A technician listing also advertises an eMMC image for this exact board (E-072).
- All three component sources describe the same Panasonic board family, not `TP.MT5581.PB761`. Device and capacity on **this** board remain unmeasured, the heatsink covers the part, and the 4 GB figure must not be transferred.
- A Panasonic KM41 service manual exists publicly but its download is gated and it was not read (E-083). Until a manufacturer document is read, the storage type stays **reported**, not documented.

### Panel limits

- The `V400HJ9` family data **constrains** the interface class (51-pin, 2-channel LVDS, 8-bit), the 12 V panel rail, and the fact that the backlight is external with no driver on the panel (E-065).
- It **does not constrain** timing, LVDS lane order or polarity, backlight current and PWM, power sequencing, or EDID behaviour. `V400HJ9-D03` has no public datasheet; sibling timing must not be presented as `D03` data.

### Radio firmware licensing

- The vendor blob `mediatek/mt7601u.bin` is **binary redistribution only**, with no modification and **no reverse engineering, decompilation or disassembly**, and it is not open source. It is therefore neither committed nor analysed here (E-079).
- A GPLv2 alternative exists (`matu6968/open-mt7601u-fw`) and loads through `/lib/firmware/updates/` for the in-tree driver, but its own qualification is incomplete and it has never run on this television (E-080).

## Unknown hardware facts (do not guess)

- CPU model/core count/clock
- RAM size/type
- eMMC capacity/layout/partitions

Public component-level identification is also blocked: replacement-part photographs show the SoC under a heatsink with no visible RAM/eMMC markings, and a limited FCC index search without the label FCC ID was inconclusive (H-004, E-026). These remain unmeasured, not assumed.
- Kernel version / userspace ABI / libc
- USB controller and enumeration behavior
- DEBUG connector protocol/pinout/voltage/baud
- Bootloader details / secure-boot state

Do not copy specifications from MG186/V505-G9 or other MT5581-family devices.

## Physical safety

Board contains exposed mains-voltage circuitry. Do not operate on fabric or leave powered unattended while exposed. No electrical probing/connection instructions are provided here.
