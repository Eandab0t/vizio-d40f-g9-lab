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
