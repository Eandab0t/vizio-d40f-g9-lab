# Compatibility matrix

| Platform / model | Evidence | Demonstrates | Transferability to D40f-G9 / TP.MT5581.PB761 |
|---|---|---|---|
| **D40f-G9 / TP.MT5581.PB761 / MT5581 family (this target)** | Read-only SmartCast deviceinfo/eureka, power-cycle identity confirmation, offline firmware inspection | Exact target boots headlessly; SmartCast/Cast APIs exposed; no SSH/Telnet/ADB; vendor USB update uses a proprietary `.utv` container | **Exact target baseline** |
| **MT5581VHBJ Vizio SmartCast devices** | ViziOwn (2021, exploitee.rs) | Pre-auth SmartCast vuln class reported; author states MT5581VHBJ uses different software stack/payload | Related family lead only; exact firmware applicability **unknown** |
| **V505-G9 / MG186** | Vizio-Root public case study (2026) | Author-reported root SSH, warm-handoff Linux, Alpine USB live OS, 5GHz Wi-Fi/Dropbear on one TV (different flow) | **Different platform**; no binary/kernel/device-tree/driver/address/boot-script compatibility assumed |
| **P65-F1 (6.0.31.4-2) / E50x-E1 (10.0.31.4-2)** | CVE-2021-27944 (MITRE) / L9 advisory | Older specific SmartCast unauth file-upload -> OS command execution examples | Not target model/firmware; service-family relevance only |
| **onn. 65S4V4 / W4K65M-1030** | smartcast-backdoor research | Newer VIZIO OS/SmartCast research on different hardware | Not compatible evidence |
| **Vizio OSS 5583/5586/5691/5693/5695/NT72690** | opensource-vizio GitHub API enumeration (2026-12-07) | Public source package structure for other chipsets | **No MT5581 package found**; nearest-family reference only |
| **Linux mainline / U-Boot** | Linux master `13781efe819f`, U-Boot master `ece349ade297` DTS Makefiles (2026-12-07) | No MT5581/MTK5581 DTB target; the SoC is not mainlined | **No mainline base**; exact-platform Linux requires a port with DTS, drivers and boot chain |

## Rules

- `MT5581`, `MT5581VHBJ`, `MT5583`, `MT5586`, `MT5886` are not interchangeable.
- Shared SCPL service family does not establish identical security behavior.
- MG186 is an engineering precedent, not an installer for this board.
- Do not record CPU/RAM/eMMC/kernel/ABI/USB specs for D40f-G9 until measured on this exact board.
