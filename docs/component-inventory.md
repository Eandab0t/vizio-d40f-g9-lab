# Component inventory (evidence-backed)

Privacy: no serial numbers, MAC addresses, unique barcodes, or unredacted label photographs. Label-reported fields come from operator-provided physical label observations (2026-12-08) unless noted.

## Confirmed / documented components

| Component | Identifier / marking | Role | Evidence basis | Confidence | Notes |
|---|---|---|---|---|---|
| TV model | Vizio D40f-G9 | Target system | SmartCast deviceinfo + label observation | Confirmed | Exact target identity previously correlated by power-cycle (E-004). |
| Mainboard | Innolux TP.MT5581.PB761 | Main board (TV SoC + power/input/control) | Board label/photo + public repair metadata (E-002) | Confirmed (label/public metadata) | Board carries exposed mains-voltage circuitry; no electrical probing. |
| Mainboard candidate replacement numbers | 6M03A0003E00J, 6M03M0004200R, 6M03C0003K000 | Parts-vendor replacement/cross-reference numbers | ShopJimmy D40f-G9 main board/power supply listing reviewed 2026-12-08 (local record; URL omitted from public record for privacy) | Reported (vendor metadata) | Replacement compatibility references only; not physically verified on specimen. |
| SoC family | MediaTek MT5581 / MTK5581P (platform string `MTK5581`) | TV SoC family | SmartCast deviceinfo platform/build strings (E-003/E-005) | Confirmed at family level | Exact silicon revision, CPU/RAM/eMMC unknown. |
| LCD panel | Innolux V400HJ9-D03 Rev C1 | Display panel (disconnected/broken) | Operator-provided physical label observation (2026-12-08) | Reported (label observation) | Panel not connected; no display-dependent testing assumed. |
| Wireless module (fitted part) | GSD W7LM1110 (PCB marking W7L; part marking 317GAAWF672TCL) | 2.4 GHz Wi-Fi module | Operator-provided label observation (2026-12-08) + FCC ID 2AC23-W7LM1110 + manufacturer spec (E-050/E-051) | Confirmed (label + FCC/manufacturer) | Fitted-part marking reported from label; vendor listings associate 317GAAWF672TCL/W7LM1110 with D40f-G9 revisions (reported, not a board measurement). |
| Wireless chipset | MediaTek MT7601U | 802.11 b/g/n 1T1R USB Wi-Fi silicon | FCC ID 2AC23-W7LM1110 (Hui Zhou Gaoshengda Technology Co.,LTD) + manufacturer product spec v2.0 (2016-11-24) + Linux wireless docs (`mt7601u`) | Confirmed (FCC/manufacturer/upstream docs) | 2.4 GHz only (2412-2462 MHz grant). No Bluetooth documented. |
| Debug connector | 4-position PCB connector labeled `DEBUG` | Unknown debug/service interface | Board visual observation (E-010) | Visual observation | Protocol/pinout/voltage/baud unknown; not probed. |
| USB port / attached drive | 1 USB port (D40f-G9); flash drive physically connected | Media/possible update path (documented) | Manual/ports (E-023) + operator report (E-011) | Port confirmed by docs; drive insertion reported | Enumeration/mount/boot/execution unverified. |

## Wireless subsystem architecture (documented)

| Field | Value | Evidence | Confidence |
|---|---|---|---|
| Module | GSD W7LM1110 / W7LM1110A, 1T/1R USB module | FCC filing 2AC23-W7LM1110; manufacturer spec | Documented |
| Host interface | USB 2.0 (USB D+/D-, WoWLAN wake, reset on 8-pin 1.25mm connector per spec) | Manufacturer spec | Documented |
| Supply | 5V nominal (spec recommends 5V/1A supply) | Manufacturer spec | Documented |
| Radio | 2.4 GHz 802.11 b/g/n, 20/40 MHz, up to 150 Mbps; 2412-2462 MHz | Manufacturer spec + FCC grant | Documented |
| Bluetooth | None documented (DTS equipment class; no BT in spec/block diagram) | FCC/manufacturer spec | Documented (absence) |
| Regulatory | FCC 2AC23-W7LM1110; IC 12290A-W7LM1110; 0.2065 W conducted; single modular approval; OEM/mobile/fixed only | FCC grant | Documented |
| Linux driver | Upstream in-kernel `mt7601u` mac80211 driver (MT7601U 802.11b/g/n 1T1R 2.4GHz USB) | Linux wireless docs / Mediatek driver list | Documented (upstream) |
| AP/monitor mode | Not established as supported on this product; driver capability not fully validated here | Linux mt7601u source/docs not exhaustively validated for this host | Unverified |

## Unknown / not measured

| Component | Status | Blocker |
|---|---|---|
| Exact MT5581 silicon revision / marking | Unknown | Under heatsink in public photos; no disassembly authorized. |
| RAM size/type/part | Unknown | No shell/disassembly/public marking evidence. |
| eMMC capacity/part/layout | Unknown | No shell/disassembly/public marking evidence. |
| PMIC/regulators/audio amp details | Unknown | No FCC internal-photo analysis completed (FCC exhibit pages blocked to scripted fetch in this session; main filing metadata accessible). |
| USB controller/enumeration behavior | Unknown | No shell/USB test evidence. |
| DEBUG pinout/protocol/voltage | Unknown | No probe/measurement authorized. |

## FCC exhibit access note (2026-12-08)

FCC ID 2AC23-W7LM1110 main filing page was accessible and confirms exhibit availability (internal photos, schematics/circuit diagram, block diagram, user manual, test reports, RF exposure, cover letters; 2016-12-27 original + 2018-05-16 C2PC). Direct exhibit page/PDF downloads were blocked (HTTP 403) to scripted fetch in this session; no exhibit contents were downloaded or re-published.
