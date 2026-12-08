# Evidence log

This summarizes recorded specimen observations and offline verification. Private identifiers (serial, MAC, DIID, private IP, tokens) are intentionally omitted.

| ID | Finding | Evidence basis | Confidence | Limitation |
|---|---|---|---|---|
| E-001 | Target is Vizio D40f-G9 | Read-only SmartCast deviceinfo (`/state/device/deviceinfo`, port 7345) | Confirmed | Private identifiers omitted |
| E-002 | Mainboard is TP.MT5581.PB761 | Board label/photo + YouTube repair video metadata matching exact board/model | Confirmed (reported visual + public metadata) | Full BOM not decoded |
| E-003 | SoC family MT5581 / MTK5581P | Platform strings in read-only deviceinfo (`VIZIOS`, ACR/DAI binaries) | Confirmed at family level | Exact silicon revision unknown |
| E-004 | Headless Ethernet boot works | Physical power-off/power-on correlation: device disappeared then returned with same identity and fresh uptime | Confirmed | No shell; no display |
| E-005 | Platform build observed `MTK5581-1.3.1127.946.1-b591289-793345a` (post power-cycle) | Read-only deviceinfo | Confirmed observation | Earlier session observed `MTK5581-1.3.1119.943.1-a4dbf13-8cd88c6`; same hardware IDs |
| E-006 | System version `4.600.601.0-8` | Read-only deviceinfo | Confirmed observation | Vizio support lookup listed `4.600.601.0-10` as most recent (E-012) |
| E-007 | SCPL/API `3.0.9-2450.0001`; Cast build `1.50.243780` | Read-only deviceinfo + Eureka info | Confirmed observation | Version strings do not prove vulnerability or safety |
| E-008 | Ports 7345/9000/8008/8443 open (targeted check) | Targeted local port check against confirmed target only | Confirmed at check time | Point-in-time snapshot |
| E-009 | SSH/Telnet/ADB 22/23/5555 closed (targeted check) | Targeted local port check | Confirmed at check time | Does not rule out all access methods |
| E-010 | Four-position connector marked `DEBUG` on PCB | Board photograph/visual report | Visual observation (operator-reported) | Protocol/pinout/voltage/baud unknown; not probed |
| E-011 | USB flash drive physically connected | Operator report | Confirmed physical insertion | Enumeration/mount/boot/execution unknown |
| E-012 | Official MG156 firmware package located for D40f-G9 | Vizio support firmware-search (serial-confirmed locally) + Firmware Information 156 page + CDN URL | Confirmed (public Vizio source) | Package is update container, not installer |
| E-013 | MG156 ZIP contents inspected offline | Downloaded `https://cdn.vizio.com/misc/FW/MG156/71582904638.zip`; zip contains `updatelogic.txt` + `4.600.601.0-10.utv`; `.utv` magic `BDC\tCDB\t...` + high entropy | Confirmed offline | Not decrypted/extracted; no plaintext kernel/rootfs |
| E-014 | opensource-vizio has no MT5581/D40f-G9 package (2026-12-07) | GitHub API enumeration of `opensource-vizio` repos (20 repos): 5583/5586/5691/5693/5695/NT72690 only | Confirmed at check time | Repo availability may change |
| E-015 | CVE-2021-27944 targets specific older SmartCast configs | MITRE CVE record (CVE-2021-27944): lists P65-F1 `6.0.31.4-2` and E50x-E1 `10.0.31.4-2`; L9 advisory describes SCPL upload/install path | Confirmed (public record) | Does not prove applicability/non-applicability to D40f-G9 4.600.601.0-8 |
| E-016 | ViziOwn reports MT5581VHBJ uses different software stack/payload | exploitee.rs ViziOwn blog post (2021) | Reported (third-party) | Not tested on this target; no exploit executed |
| E-017 | Vizio-Root MG186 is a different-platform case study | Vizio-Root README/resume/alpine guide (public) | Reported (third-party) | V505-G9/MG186 != D40f-G9/TP.MT5581.PB761; not transferable |

## Evidence update rule

For each new finding record: date/time/timezone, exact target firmware, method (read-only/live/offline), source, result, confidence, and limitations. Redact private identifiers before publication.

See the [baseline report](../experiments/2026-12-07-baseline.md) for the consolidated historical record and the [methodology](methodology.md) for future entries.

## 2026-12-07 offline cycle additions

| ID | Finding | Evidence basis | Confidence | Limitation |
|---|---|---|---|---|
| E-018 | Local MG156 ZIP manifest recorded (size/SHA-256/members) | `tools/firmware_manifest.py` output on locally retained `71582904638.zip`; see experiment `2026-12-07-firmware-offline-analysis.md` | Confirmed for local copy | Hash not compared to a second independent download in this cycle; vendor package not redistributed |
| E-019 | MG156 `.utv` bounded header/entropy probe recorded | `tools/firmware_entropy.py` (1 MiB sample, no extraction): header `BDC\tCDB\t...`, entropy 7.999841 bits/byte | Confirmed for sampled bytes | Not proof of encryption/signing; no decryption/extraction |
| E-020 | opensource-vizio repo index rechecked; no MT5581 package | GitHub API `orgs/opensource-vizio/repos` on 2026-12-07 (20 repos, 5583/5586/5691/5693/5695/NT72690 only) | Confirmed at check time | Future repo additions possible |
| E-021 | Read-only SmartCast monitor + offline safety tests added | `tools/smartcast_monitor.py`, `tests/test_smartcast_monitor.py` (synthetic fixtures; redirect/malformed/missing/timeout/unavailable/privacy cases) | Confirmed (software simulation) | No live TV test performed |

## 2026-12-07 phase 3 additions

| ID | Finding | Evidence basis | Confidence | Limitation |
|---|---|---|---|---|
| E-022 | D40f-G9 manual documents USB media playback (FAT32, music/video/photos, .mp3/.jpg examples) in addition to firmware-update USB flow | Vizio UM D24h-G9/D40f-G9/D50x-G9/V505-G9 (2019), pp. 9, 42-45 | Confirmed (manufacturer documentation) | Not physically verified on specimen; codec/container matrix incomplete |
| E-023 | D40f-G9 manual documents ports/outputs: 1 USB, 1 Ethernet, 2 HDMI, 1 Component, 1 Composite, 1 RF, audio out HDMI ARC/RCA/Digital Optical; Wireless-N | Vizio UM (pp. 9, 25, 50) | Confirmed (manufacturer documentation) | Not physically verified on specimen |
| E-024 | SmartCast monitor hardened with bounded/offline-safe controls | `tools/smartcast_monitor.py` + `tests/test_smartcast_monitor.py` (synthetic/local servers) | Confirmed (software simulation) | No live TV test; real device response shapes may vary |

## 2026-12-07 independent tooling review

| ID | Finding | Evidence basis | Confidence | Limitation |
|---|---|---|---|---|
| E-025 | Independent review found and fixed eight offline-tooling gaps: the monitor's response-size flag was parsed but not applied, dotted hostnames raised an uncaught `ValueError`, the request timeout had no upper bound, the entropy probe's sample size was unbounded, the offline reader rejected the published BOM-prefixed JSON sample, latency statistics mixed failed-attempt durations with successful response times, `CAST_NAME` was allowlisted without value validation, and the privacy scan skipped source/config files | Static review plus synthetic/loopback regression tests; [independent tooling review](../experiments/2026-12-07-independent-tooling-review.md) | Confirmed (software simulation) | Offline/synthetic only; no TV contact; verified and integrated into main (2026-12-07) |

## 2026-12-07 public hardware source review

| ID | Finding | Evidence basis | Confidence | Limitation |
|---|---|---|---|---|
| E-026 | Public-source component identification is inconclusive: a limited FCC index search did not locate a filing from the model/board identifiers, and public board photographs show the SoC under a heatsink with no visible RAM/eMMC markings | Public FCC equipment-authorization indexes and public replacement-part listings reviewed 2026-12-07; [public hardware source review](../experiments/2026-12-07-public-hardware-source-review.md) | Inconclusive (limited search; photographs not of the specimen) | Not exhaustive; label FCC ID unavailable; no disassembly or heatsink removal attempted |

## 2026-12-07 offline USB metadata prep

| ID | Finding | Evidence basis | Confidence | Limitation |
|---|---|---|---|---|
| E-027 | Public SmartCast client source reviewed shows no USB/storage/media enumeration field or endpoint | get-air/vizio source (`Protocol.ts`, `Client.ts`, `Schemas.ts`, `Remote.ts`, fetched 2026-12-07) | Confirmed for reviewed snapshot | Not proof firmware lacks USB-state field; U-003 live read-only check still blocked by safety gate |

## 2026-12-07 Linux platform support check

| ID | Finding | Evidence basis | Confidence | Limitation |
|---|---|---|---|---|
| E-028 | No MT5581/MTK5581 device-tree target exists in Linux mainline (arm/arm64 Mediatek) or U-Boot as of the recorded revisions; exact-platform Linux would require a new port | Linux master `13781efe819f` (2026-12-07) and U-Boot master `ece349ade297` (2026-07-06) Makefile inspection; [Linux platform support check](../experiments/2026-12-07-linux-platform-support-check.md) | Confirmed for reviewed branches | Name-based search; no vendor kernel source; no hardware ABI measurement |

## 2026-12-08 source channel and identifier review

| ID | Finding | Evidence basis | Confidence | Limitation |
|---|---|---|---|---|
| E-029 | Vizio's CCS channel is the in-TV Extras → About → License List offer (internet-connected only) plus a support-mediated request by phone/chat/text with a processing fee; SFC's case concerns D32h-J09, not D40f-G9 | SFC v. Vizio case page, 2025 summary-adjudication exhibit, LWN and case-status reporting reviewed 2026-12-08; trial began 2026-08-10, no verdict identified as of 2026-10-24 | Confirmed (public record) | Does not establish that Vizio will produce CCS for D40f-G9 or that the case covers MT5581 models |
| E-030 | No public MT5581/MTK5581 vendor source archive found in GitHub repository/code search, archive.org or Wayback CDX; the one Vizio Services manifest repository found is a six-file unlicensed build manifest with no MT5581 content | GitHub API/search, archive.org advancedsearch, Wayback CDX, reviewed 2026-12-08; [source channel review](../experiments/2026-12-08-source-channel-and-identifier-review.md) | Confirmed for searched indexes at review time | Private or unindexed archives may exist; this is a negative search result, not proof of absence |
| E-031 | Public-widevine device table groups D40f-G9 with MT5581VHBJ and D24h-G9/D32f-F1/D32h-F0/D32h-F4/D32h-G9/D43fx-F4 | `Cronick/WV-System-ID-Overview` `Overview.csv`, row `Vizio,COMMON_MTK5581_2017/.../MT5581VHBJ`, reviewed 2026-12-08 | Reported (third-party data) | Not a hardware measurement; table may be community-maintained and outdated |
| E-032 | V505-G9/MG186 is MT5886, not MT5581; documented as 4× Cortex-A53, Mali-450 MP4, 1,038 MiB RAM, stock Linux 3.18.25, with a mainline 6.12 bring-up | Vizio-Root `docs/mg186-mainline-6x-log.md` (public), reviewed 2026-12-08 | Reported (third-party, one physical TV) | Sibling SoC; no binary/address/DTB compatibility with MT5581 established |
| E-033 | No exact-board service manual or schematic located; public results are parts listings and a non-authoritative generic instruction sheet | Public parts listings and search reviewed 2026-12-08; [source channel review](../experiments/2026-12-08-source-channel-and-identifier-review.md) | Inconclusive (public search) | Service documentation may exist in technician channels; not proof of absence |
| E-034 | Vizio service/factory menu is publicly documented as MENU → 1 → 9 → 9 → 9 → Return/Back; no developer mode, ADB, sideloading or third-party SDK is documented for SmartCast | Public service-menu write-ups and fightback-consumer-tv Vizio guide, reviewed 2026-12-08 | Reported (not tested on specimen) | Requires a display/remote; entering it is a live action and can change display settings |

## 2026-12-08 docket, OSS drops and silicon identification

| ID | Finding | Evidence basis | Confidence | Limitation |
|---|---|---|---|---|
| E-035 | No verdict, judgment, settlement or published CCS model list was identified in SFC v. Vizio as of 2026-12-08; the SFC case page is still stamped 2026-02-27 and its document list ends at the 2025-12-23 minute order; secondary sources report the jury trial opened 2026-08-10 with a verdict expected three to six months after conclusion | SFC case page, 2025 summary-adjudication exhibit, and dated secondary reporting (2026-08-18, 2026-09-17, 2026-10-02, 2026-11-24) reviewed 2026-12-08; [docket and identification review](../experiments/2026-12-08-docket-oss-and-silicon-identification.md) | Confirmed (public record) | Court register not queried directly; secondary sources conflict on schedule |
| E-036 | The `opensource-vizio` source channel is active and current for other SoCs but has never published an MT5581/MTK5581 drop: 20 repos covering 5583/5586/5586F/5586L/5691/5693/5695/5695s/NT72690, last pushed 2026-12-01, org-wide commit search for `5581` = 0 results | GitHub REST API (org repo list, org commit search, branch list), 2026-12-08 | Confirmed for public repos at review time | Point-in-time; private or unindexed archives cannot be excluded |
| E-037 | `MT5581VHBJ/B` is sold as a television mainboard SoC in several named variants (MT5581ZUBJ/OSEJ/SSEJ/PUIJ, suffix forms such as -BCAH); this is the expected physical chip marking, but no datasheet, pinout or MediaTek product page was located | Marketplace/distributor listings reviewed 2026-12-08 | Reported (commercial metadata) | No manufacturer documentation; seller specifications conflict (one lists 4K for a 1080p model) |
| E-038 | D40f-G9 shipped in several mainboard/panel revisions: at least twelve Vizio part numbers map to TP.MT5581.PB761 and vendors distinguish eleven or more sticker version prefixes; additional named components include Wi-Fi module W7LM1110, keyboard PCB KB-6160 and panel V400HJ9-D03 | Replacement-part vendor listings (ShopJimmy, TVPartsGuy, Torres, TVPartsToday, AVSystemParts) reviewed 2026-12-08 | Reported (vendor metadata) | Vendor cross-reference may include substituted parts; board revision of the specimen not recorded publicly |
| E-039 | Transferable sibling prior art exists but none covers MT5581: a Sony-released MT53xx/MT58xx Linux 3.10 tree including Cortex-A53 MT5890/MT5891, and a Vizio-released MT53xx/MT588x GCC toolchain under a 2016 written offer | `yath/mediatek-linux-3.10` and `spartan263/vizio_oss-toolchain` README files, reviewed 2026-12-08 | Reported (third-party source drops) | Different SoCs and kernels; no device tree, address map or boot chain for MT5581 |
| E-040 | `MT5581VHBJ` is independently corroborated as a shipped runtime platform identifier (`ro.board.platform`) on affected sets, consistent with the earlier Widevine grouping | Public ViziOwn technical write-up (2021), reviewed 2026-12-08 | Reported (third-party, exploit write-up) | Write-up is exploit-oriented; no technique was used; model coverage of the statement is general |
| E-041 | No exact service manual or schematic for D40F-G9/TP.MT5581.PB761 was located; service documentation sits behind commercial or technician gates (servicemanuals.net per-model sales with a contact route for unlisted models, badcaps attachment-only photos and a separate schematic/boardview search) | Aggregator and forum pages reviewed 2026-12-08 | Inconclusive (public search; gates recorded) | Not proof of absence; unindexed technician archives likely exist |
| E-042 | Without a shell, the only non-invasive identification signals are the parts-sticker part number and (shell-dependent) `ro.board.platform`; public photographs show the SoC under a heatsink, so SoC marking, RAM and eMMC part are not publicly observable | Public board photographs, vendor listings and prior-art write-ups reviewed 2026-12-08 | Confirmed (observation from public sources) | No disassembly, power or measurement performed on the specimen |
| E-043 | The MG156 update package is a structured UpdateTV component archive, not a raw image: 243 records of a 32-byte clear header plus payload; header carries signature `BDC\tCDB\tBDC\tCDB\t`, versions 1/1, key-header type 3, OUI `0x00199D`, image/MG `0x0156`, and the record length; records cover the file exactly (506,037,824 B of payload + 7,776 B of headers = 506,045,600 B) | Local offline parse of the retained package, validated against published UTV structure; [container format record](../experiments/2026-12-08-container-format-and-study-map.md) | Confirmed (structural) | Layout of the update archive only; says nothing about on-device partitioning |
| E-044 | The container payload yields no plaintext offline: all of zlib/deflate/gzip/lzma/bz2 fail on six sampled records, XOR of record pairs stays at 7.9993 bits/byte, no repeated 16-byte blocks within a payload, and no 4 KiB block of 123,546 falls below 7.5 bits/byte | Local offline tests (codec, keystream, block-repetition, entropy sweep); [container format record](../experiments/2026-12-08-container-format-and-study-map.md) | Confirmed (negative) | Does not prove cryptographic strength, only that naive recovery fails |
| E-045 | Recovery is blocked on one named input: the RSA modulus for model group `00199D-0156`. The public UTV key set holds only `00199D-0274` and `00199D-3118`, and neither recovers this package's key header (both fail the documented signature check) | Public extractor key set read 2026-12-08 and tested locally against the package's first key header; [container format record](../experiments/2026-12-08-container-format-and-study-map.md) | Confirmed (negative) | Other groups' keys, or a vendor PC-side updater, are not covered by this test |
| E-046 | The only primary technical artifact held is the public OTA package: there is no firmware dump, partition image, boot log, UART or packet capture, service-manual scan, specimen board photograph or service-menu capture | Local inventory of the ignored storage tree, 2026-12-08; [study map](study-map.md) | Confirmed (inventory) | Says what is held, not what could exist elsewhere |
| E-047 | No legitimate public source for the `00199D-0156` modulus exists: the extractor's UTV collection holds exactly two entries (`00199D-0274`, `00199D-3118`), both of which record device-memory extraction rather than vendor publication, and Vizio documents only on-device updates (Wi-Fi or FAT USB), so no PC-side tool ships the modulus. Adjacent private keys cover a different container family and were not used | Full enumeration of the public key collection, its provenance notes, and Vizio update documentation across several generations, reviewed 2026-12-08; [key-material hunt](../experiments/2026-12-08-key-material-hunt.md) | Confirmed (negative, point-in-time) | Unlisted forks, later publications or private key sets cannot be excluded |
| E-048 | The MG156 archive is one directory record plus 242 module records: 241 at 2,097,568 B (offsets 39,520 … 503,455,840, step 2,097,568) and one final 492,192 B record at 505,553,408; all 243 carry OUI `0x00199D` and image id `0x0156`, ordering is strictly ascending with no gap or overlap, and ciphertext lengths are 39,232 / 2,097,280 / 491,904 B, all multiples of 16 | Local record-chain walk of the retained package, 2026-12-08; [record census](../experiments/2026-12-08-record-census-and-decryption-yield.md) | Confirmed (structural) | Describes the update archive, not the on-device layout |
| E-049 | 242 of the 243 records share one identical first cipher block (`5ac017e9…`) while record 0 alone differs, and the last block is distinct in all 243. Under the documented zero-IV AES-128-CBC this requires one AES key and one identical 16-byte plaintext prefix across the module records, despite 243 distinct signed key headers (the documented fast-decrypt path). It does not reveal those bytes, does not duplicate any module, and does not show that record 0 uses a different key | Local clustering of first/last blocks and key-header hashes across all records, 2026-12-08; [record census](../experiments/2026-12-08-record-census-and-decryption-yield.md) | Confirmed (ciphertext equality); inferred (identity of the 16 bytes) | The prefix contents are inferred from published format documentation, not observed |
