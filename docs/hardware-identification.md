# Hardware identification

| Field | Value | Confidence |
|---|---|---|
| TV | Vizio D40f-G9 | Confirmed (read-only SmartCast deviceinfo) |
| Mainboard | TP.MT5581.PB761 (Innolux marking observed on label; owner-reported photo) | Confirmed (board label/photo; public repair metadata matches) |
| Mainboard candidate replacement numbers | 6M03A0003E00J, 6M03M0004200R, 6M03C0003K000 | Reported (ShopJimmy D40f-G9 listing reviewed 2026-12-08; not physically verified on specimen) |
| Panel | Innolux V400HJ9-D03 Rev C1 | Reported (operator-provided physical label observation, 2026-12-08) |
| SoC family | MediaTek MT5581 / MTK5581P | Confirmed at family/platform level (deviceinfo/platform strings) |
| Platform build (observed) | `MTK5581-1.3.1127.946.1-b591289-793345a` | Observed after power-cycle confirmation |
| System version | `4.600.601.0-8` | Observed |
| SCPL/API | `3.0.9-2450.0001` | Observed |
| Cast build | `1.50.243780` | Observed |
| Display | Broken/disconnected | Operator-confirmed |
| Network | Headless Ethernet boot confirmed | Confirmed |
| DEBUG connector | Four-position connector marked `DEBUG` on PCB | Visual observation (operator-reported); protocol/pinout/voltage/baud unknown |
| USB | Flash drive physically connected | Operator-reported; enumeration/mount/boot unverified |

## Identity correlation (confirmed)

During the recorded power-cycle correlation, the SmartCast device disappeared when power was removed and returned with the same identity and fresh uptime after power restoration. This established target identity without relying on private identifiers in this repo.

Private identifiers (serial, MAC, DIID, local IP) are intentionally omitted. Keep them only in a gitignored local inventory.

## Inference ladder (2026-12-08)

Reasoning only; nothing in this table is a measurement. Each row names what would falsify it.

| Claim | Status | Basis | Falsifier |
| --- | --- | --- | --- |
| MediaTek TV SoC in the MT58xx line | Confirmed | Deviceinfo platform string; part sold as MT5581VHBJ/B | - |
| MT5581 is a sibling of MT5582/MT5886/MT5891, not the same die | Inferred | Distinct part numbers and distinct platform strings; no die data | A vendor document or die photograph showing renamed silicon |
| CPU is 64-bit ARM (Cortex-A53 class) | Inferred | MT5890/MT5891 in the Sony-released MT58xx tree are Cortex-A53 and 5581 sits in the same line | A vendor tree or userspace containing only 32-bit (armv7) binaries |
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
| Electrical | 5 V, 1 A supply recommended; 8-pin 1.25 mm connector carrying USB D+/D-, WoWLAN wake and reset | Specification, section 5 and pin list | Documented |
| Fitted part | Vizio `317GAAWF672TCL` (`W7LM1110`) is listed for D40F-G9 versions `LINIXTAU`/`LINIXTAV`; the `A` variant (`317GAAWF654TCL`) is listed for D40f-E1/D43f-E1/D50f-E1 | Parts-vendor listings | Reported |
| AP and monitor mode | Not documented by the module specification. The mainline `mt7601u` driver imposes no interface-type restriction and implements other-BSS/promiscuous receive filtering, but userspace monitor support depends on hardware flags that were not reviewed | Linux `drivers/net/wireless/mediatek/mt7601u/main.c` (master, read 2026-12-08) | Inferred / unverified |

What this settles:

- The television's radio is **2.4 GHz 802.11n only**, matching the manual's "Wireless-N" for D40f-G9 against "Wireless-AC" for D50x/V-series. A 5 GHz or 11ac expectation for this model is wrong.
- The radio is a **USB device on an in-tree driver**, so any future host-OS work needs `mt7601u`, not a vendor Wi-Fi blob. This replaces the earlier guess about an out-of-tree Wi-Fi driver.
- **No Bluetooth radio is documented** for this hardware, so BLE-dependent accessories (for example a BLE voice remote) have no documented radio path on this model. Voice control documented by Vizio runs through the phone application.
- The FCC grant is for 2412-2462 MHz at 0.2065 W conducted; the module is OEM-install-only and mobile/fixed, which is why the host, not the module, carries the end-product approvals.

Falsifier: the D40f-G9 shipped in many revisions, so a unit could be fitted with a different card. The marking on the card settles it; that is one line of the [owner checklist](owner-checklist.md).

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
