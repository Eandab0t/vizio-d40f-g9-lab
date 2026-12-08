# Compatibility matrix

| Platform / model | Evidence | Demonstrates | Transferability to D40f-G9 / TP.MT5581.PB761 |
|---|---|---|---|
| **D40f-G9 / TP.MT5581.PB761 / MT5581 family (this target)** | Read-only SmartCast deviceinfo/eureka, power-cycle identity confirmation, offline firmware inspection | Exact target boots headlessly; SmartCast/Cast APIs exposed; no SSH/Telnet/ADB; vendor USB update uses a proprietary `.utv` container | **Exact target baseline** |

| **GSD W7LM1110 / MediaTek MT7601U Wi-Fi module (D40f-G9 fitted wireless component)** | FCC ID 2AC23-W7LM1110, manufacturer spec, Linux wireless docs | 2.4 GHz 802.11 b/g/n 1T1R USB Wi-Fi; no Bluetooth documented; upstream Linux `mt7601u` driver exists | **Component-level compatibility only** (USB Wi-Fi peripheral). Does not imply MT5581 platform/boot/kernel compatibility. |
| **MT5581VHBJ Vizio SmartCast devices** | ViziOwn (2021, exploitee.rs) | Pre-auth SmartCast vuln class reported; author states MT5581VHBJ uses different software stack/payload | Related family lead only; exact firmware applicability **unknown** |
| **MT5581VHBJ D-series group (D24h-G9/D32f-F1/D32h-F0/D32h-F4/D32h-G9/D40f-G9/D43fx-F4)** | Public Widevine device table (`Cronick/WV-System-ID-Overview`, 2026-12-08) | Groups D40f-G9 with MT5581VHBJ and other 2017–2019 D-series models | Family grouping only; third-party data, not a hardware measurement; exact board still unmeasured |
| **V505-G9 / MG186 / MT5886** | Vizio-Root public case study (2026) | Author-reported root SSH, warm-handoff Linux, Alpine USB live OS, 4× Cortex-A53, Mali-450 MP4, 1,038 MiB RAM, mainline 6.12, 5 GHz Wi-Fi/Dropbear on one TV | **Sibling SoC, not MT5581**; no binary/kernel/device-tree/driver/address/boot-script compatibility assumed; methodological reuse only |
| **P65-F1 (6.0.31.4-2) / E50x-E1 (10.0.31.4-2)** | CVE-2021-27944 (MITRE) / L9 advisory | Older specific SmartCast unauth file-upload -> OS command execution examples | Not target model/firmware; service-family relevance only |
| **onn. 65S4V4 / W4K65M-1030** | smartcast-backdoor research | Newer VIZIO OS/SmartCast research on different hardware | Not compatible evidence |
| **Vizio OSS 5583/5586/5691/5693/5695/NT72690** | opensource-vizio GitHub API enumeration (2026-12-07) | Public source package structure for other chipsets | **No MT5581 package found**; nearest-family reference only |
| **Linux mainline / U-Boot** | Linux master `13781efe819f`, U-Boot master `ece349ade297` DTS Makefiles (2026-12-07) | No MT5581/MTK5581 DTB target; the SoC is not mainlined | **No mainline base**; exact-platform Linux requires a port with DTS, drivers and boot chain |

## Rules

- `MT5581`, `MT5581VHBJ`, `MT5583`, `MT5586`, `MT5886` are not interchangeable.
- Shared SCPL service family does not establish identical security behavior.
- MG186 is an engineering precedent, not an installer for this board.
- Do not record CPU/RAM/eMMC/kernel/ABI/USB specs for D40f-G9 until measured on this exact board.
