# Compatibility matrix

| Platform / model | Evidence | Demonstrates | Transferability to D40f-G9 / TP.MT5581.PB761 |
|---|---|---|---|
| **D40f-G9 / TP.MT5581.PB761 / MT5581 family (this target)** | Read-only SmartCast deviceinfo/eureka, power-cycle identity confirmation, offline firmware inspection | Exact target boots headlessly; SmartCast/Cast APIs exposed; no SSH/Telnet/ADB; vendor USB update uses a proprietary `.utv` container | **Exact target baseline** |
| **MT5581VHBJ Vizio SmartCast devices** | ViziOwn (2021, exploitee.rs) | Pre-auth SmartCast vuln class reported; author states MT5581VHBJ uses different software stack/payload | Related family lead only; exact firmware applicability **unknown** |
| **MT5581VHBJ D-series group (D24h-G9/D32f-F1/D32h-F0/D32h-F4/D32h-G9/D40f-G9/D43fx-F4)** | Public Widevine device table (`Cronick/WV-System-ID-Overview`, 2026-12-08) | Groups D40f-G9 with MT5581VHBJ and other 2017–2019 D-series models | Family grouping only; third-party data, not a hardware measurement; exact board still unmeasured |
| **V505-G9 / MG186 / MT5886** | Vizio-Root public case study (2026) | Author-reported root SSH, warm-handoff Linux, Alpine USB live OS, 4× Cortex-A53, Mali-450 MP4, 1,038 MiB RAM, mainline 6.12, 5 GHz Wi-Fi/Dropbear on one TV | **Sibling SoC, not MT5581**; no binary/kernel/device-tree/driver/address/boot-script compatibility assumed; methodological reuse only |
| **P65-F1 (6.0.31.4-2) / E50x-E1 (10.0.31.4-2)** | CVE-2021-27944 (MITRE) / L9 advisory | Older specific SmartCast unauth file-upload -> OS command execution examples | Not target model/firmware; service-family relevance only |
| **onn. 65S4V4 / W4K65M-1030** | smartcast-backdoor research | Newer VIZIO OS/SmartCast research on different hardware | Not compatible evidence |
| **Vizio OSS 5583/5586/5691/5693/5695/NT72690** | opensource-vizio GitHub API enumeration (2026-12-07) | Public source package structure for other chipsets | **No MT5581 package found**; nearest-family reference only |
| **Linux mainline / U-Boot** | Linux master `13781efe819f`, U-Boot master `ece349ade297` DTS Makefiles (2026-12-07) | No MT5581/MTK5581 DTB target; the SoC is not mainlined | **No mainline base**; exact-platform Linux requires a port with DTS, drivers and boot chain |

| **MT7601U USB radio (mainline `mt7601u`)** | Linux master `init.c`/`usb.c` and commit `c869f77d`, read 2026-12-08 | Station mode only; firmware `mediatek/mt7601u.bin` v34; AP only via the out-of-tree vendor driver | Applies to the fitted module's silicon; says nothing about MT5581 and nothing about the TV's kernel |
| **TP.MT5581 board family (`PB756`, D43FX-F4)** | Trade listings, 2026-12-08 | The same board family appears in another Vizio model with a different panel (`PB756` / `60101-03237`) | Family-level only; no document covers `PB761`, and board numbers do not transfer between suffixes |
| **V400HJ9 panel family (PE1, MD1, D03)** | Innolux PE1 specification v1.0 (2017-11-24); MD1 trade data | 40 inch 1080p, 2-channel LVDS 8-bit 51-pin, 12 V, external WLED without driver | `D03` itself has no located datasheet; family data is inferred for it |
| **MStar `mboot` / U-Boot 2011.06 tree (25+ platforms)** | `neuschaefer/mstar-mboot` platform documentation, read 2026-12-08 | Public MStar bootloader source with per-platform boot ROM and MIU/DRAM data; platforms are code-named, the storage layer is NAND, and there is no MT5581 directory | **Different generation, no MT5581 support**; naming and architecture reference only, no code or address reuse (E-071) |
| **MT7601U radio on a generic Linux host** | mainline `mt7601u`, linux-firmware `WHENCE`, read 2026-12-08 | One GPL driver plus one redistributable-but-proprietary blob (`mediatek/mt7601u.bin` v34); no vendor daemon or host calibration file | The only bring-up that needs no MT5581 source - and still not source-only (E-073) |
| **MT5581PUIJ / MT5581PDUJ / TNP4G633 (Panasonic TX-32FSR500 / TX-40FSR500 / TX-49FSR500)** | Parts/teardown listing (E-077), repair reference (E-081) and technician dump listing verified by reflashing (E-082), read 2026-12-09 | Same SoC family on a 2018 board with Samsung `4FPD3R` / `KLM4G1FEPD` 4 GB eMMC (BGA-153) and DDR3 | Corroborates **eMMC** at MT5581-board level from three independent public sources; all describe the same Panasonic board family, so it says nothing about this board's device or capacity |
| **open-mt7601u-fw (GPLv2 RAM firmware)** | Repository and qualification notes, read 2026-12-08 | GPLv2 firmware for the in-tree `mt7601u` driver, loaded from `/lib/firmware/updates/` | A radio path that needs no vendor blob, but unqualified and never run on this TV (E-080) |

## Rules

- `MT5581`, `MT5581VHBJ`, `MT5583`, `MT5586`, `MT5886` are not interchangeable.
- `MT7601U` (the Wi-Fi chip) and `MT5581` (the TV SoC) are different dies on different buses; a fact about one is never a fact about the other.
- `6M03...` numbers are replacement cross-references until a document or a board sticker binds one to the specimen.
- Shared SCPL service family does not establish identical security behavior.
- MG186 is an engineering precedent, not an installer for this board.
- Do not record CPU/RAM/eMMC/kernel/ABI/USB specs for D40f-G9 until measured on this exact board.
