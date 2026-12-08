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
| A vendor drop would ship Linux 3.10/3.18/4.x with MTK display, eMMC, USB, audio, video-decode and IR drivers plus an out-of-tree Wi-Fi driver | Inferred | Driver naming in MTK mainline and in sibling vendor trees | A drop built on a monolithic vendor driver model, or shipping none of those drivers |
| The update package is authenticated (signed key header, encrypted payload) | Confirmed for the package | Container structure (E-043) | - |
| The boot chain enforces those signatures on this board | Unknown | Not observable without a shell or UART | A vendor statement, or a shell showing an unlocked boot state |
| `ro.board.platform` is `MT5581VHBJ` on this unit | Reported | Third-party write-up covering affected sets | A read on this specimen showing another value |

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
