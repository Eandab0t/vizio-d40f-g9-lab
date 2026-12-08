# Study map

Dated 2026-12-08. Inventory of the primary material actually held for the D40f-G9 / TP.MT5581.PB761 study, what each item has already yielded, what is unmined, which unknowns the held material can answer, and the ranked questions for the next rounds.

Status words follow the project scale: Confirmed (observed or measured), Reported (third-party/public), Inferred (labelled reasoning), Unknown.

## 1. Material actually held

| Material | Identity | Already yielded | Not yet mined |
|---|---|---|---|
| MG156 update package `71582904638.zip` | 506,045,930 B, SHA-256 `28456439317a290a7acb65ea3ff569ce3d2eb15e8461bf0a73af45ba7927face`; members `updatelogic.txt` (18 B) and `4.600.601.0-10.utv` (506,045,600 B, stored) | Member manifest; container format identified as UpdateLogic UpdateTV; complete record geometry; header schema verified against the published structure | Payload contents (component directory, modules): blocked on the per-model-group RSA modulus |
| Extracted `.utv` working copy | 506,045,600 B, derived from the ZIP | 243-record chain, 32-byte clear headers, exact payload sizes, cipher-shape negatives | Nothing further without the same modulus |
| Device inventory note | Local, ignored | Observed version strings, open ports, identity correlation | Nothing; identifiers must stay local |
| Operator notes | Local, ignored | Scope and safety decisions | Nothing |
| Repository records | 12 experiment records, evidence E-001–E-046 | All prior observations and negatives | Cross-checks only |
| Source request to TPV (§1c) | Approved text archived in [docs/outreach/2026-12-08-tpv-source-request.md](outreach/2026-12-08-tpv-source-request.md) | Approved 2026-12-08; dispatch in progress from the owner's account | A reply, or a reminder after 30 days |

**Absent (the important negative):** there is no firmware dump, no partition image, no boot log, no UART capture, no packet capture, no service-manual scan, no board photograph of this specimen, no service-menu capture, and no saved raw SmartCast response. The only primary technical artifact is the public OTA package. Every board-level fact therefore still depends on disassembly, a shell, or technician documentation.

## 2. Known, reported, inferred, unknown

| Statement | Status | Basis |
|---|---|---|
| Board is TP.MT5581.PB761; SoC family MT5581/MTK5581P; platform build `MTK5581-1.3.1127.946.1-b591289-793345a` | Confirmed | Deviceinfo reads and board label |
| Installed system `4.600.601.0-8`; SCPL `3.0.9-2450.0001`; Cast `1.50.243780` | Confirmed | Deviceinfo reads |
| The OTA is an UpdateLogic UpdateTV container with OUI `0x00199D` and image/MG `0x0156` | Confirmed | Header parse; MG number printed as `{:04X}` matches `MG156` |
| The container carries 243 records; clear header is 32 B; payload is a 256-byte RSA-signed key header plus AES-128-CBC data | Confirmed | Chain parse covers the file exactly; payload sizes are all `256 + 16k` |
| Payload is not recoverable from the package alone | Confirmed (negative) | Codec, keystream, block and entropy tests; key-coverage test |
| Physical chip marking `MT5581VHBJ/B`, variants `ZUBJ/OSEJ/SSEJ/PUIJ` | Reported | Marketplace listings |
| `ro.board.platform` = `MT5581VHBJ` on affected sets | Reported | Third-party write-up |
| The radio is a GSD `W7LM1110` module on MediaTek MT7601U: 802.11 b/g/n 1T/1R, 2.4 GHz only, no Bluetooth | Confirmed | Manufacturer specification and FCC filing `2AC23-W7LM1110` (E-050) |
| CPU is 64-bit ARM | Inferred | MT58xx line contains Cortex-A53 parts (MT5890/MT5891) in a released vendor tree; no 5581 datasheet |
| A vendor drop would ship MTK display, eMMC, USB, audio, video-decode and IR drivers, plus the in-tree `mt7601u` USB Wi-Fi driver for the fitted module | Inferred | Naming conventions of MTK mainline and sibling vendor trees; module silicon confirmed as MT7601U (E-050) |
| Secure-boot state of this board | Unknown | No shell, no UART, no vendor documentation |
| CPU cores/clock, RAM size, eMMC capacity and layout, kernel version, libc/ABI | Unknown | Not exposed by any read-only API; heatsink covers the parts |

## 3. What the held material can still answer

| Unknown | Answerable from what we hold? | How |
|---|---|---|
| Component/module list, names, versions, sizes and offsets in MG156 | Yes, with one missing input | Needs the `00199D-0156` RSA modulus; everything else is implemented and verified (resume input below) |
| Partition/boot-chain order | Only via the above | Module offsets would give the update image layout, not the on-disk partition table |
| CPU architecture, kernel version, libc | No | Requires the payload (above) or a shell |
| RAM/eMMC part numbers | No | Requires a technician manual or disassembly |
| Whether the update path enforces signature checks | Reported only | Vendor USB-update flow is signed; on-device enforcement is Unknown |

## 4. Service/factory menu status

| Element | Status |
|---|---|
| Entry sequence MENU → 1 → 9 → 9 → 9 → Return | Documented publicly (E-034); not entered on this specimen |
| Item list and per-item effect | **Not documented in any source reviewed, and not captured.** No item may be listed as known |
| Reachability headless | Inferred unavailable: the sequence needs the on-screen menu, and this specimen's panel is broken |
| Use as a shell substitute | No. No developer mode, ADB, sideloading or command interface is documented for SmartCast |

Every service-menu item remains unverified. Nothing was entered.

## 5. Safe surfaces: what is learnable, and what it costs

| Surface | Learnable now, read-only | Cost to learn more | Gate |
| --- | --- | --- | --- |
| Wi-Fi module `W7LM1110` | Fully identified without the firmware: GSD module on MediaTek MT7601U, 802.11 b/g/n 1T/1R, 2.4 GHz only, no Bluetooth (H-011). AP and monitor mode remain unverified | A shell to read the loaded driver and its interface modes; nothing else is needed | No shell |
| Bluetooth and voice remote | Not documented for this model in the manual pages reviewed; whether a BLE radio exists at all is Unknown | Remote model documentation and the module datasheet; runtime confirmation needs a shell or a pairing attempt | Pairing is a live action |
| HDMI / HDCP | Two HDMI inputs documented; no HDCP state is exposed by any read-only interface we hold | Shell access, or vendor kernel/TEE source | No shell |
| IR and input handling | Remote key injection is a control operation, not a read; no keycode map is public for this model | A paired client session (a write), or a shell | Pairing is a live action |
| LAN API documented only by accident | The two verified endpoint paths; operation families in client code; ports 9000 and 8443 still unexplained | One read-only GET per already-known port, or the service binary (needs a shell) | Live-contact gate |

The premise that firmware configs were needed to identify radios proved wrong: the radio was identified from a public manufacturer specification and an FCC filing, with no firmware access at all.

## 6. Resume input for the archive thread

The thread resumes with exactly one input: a 2048-bit, big-endian RSA modulus `n` for model group `00199D-0156`, such that `pow(first_key_header, 65537, n)` ends with the signature `BDC\tCDB\tBDC\tCDB\t`. The first key header sits at byte 32 of the package.

A candidate from any source is accepted only if it passes that check **and** the decoded directory then starts with `BDC\tCOM\tDIR\tSTR\t` and ends with `CDB\tBDC\tCDB\tBDC\t`.

| Route to the modulus | Verdict |
|---|---|
| Public key set covering this group | The only legitimate route; none exists as of 2026-12-08 (F-016) |
| Vendor PC-side updater | Does not exist; Vizio updates on-device from Wi-Fi or a FAT USB drive |
| Device-side extraction (memory dump) | **Excluded** by the project gates, and it is how the two public keys were obtained |
| Private keys for the sibling Qterics format | **Not legitimate**: circumvention, not the legitimate key |

Everything downstream of the key is already written and verified against the format: directory parse, module reassembly, and the yield list in the [census record](../experiments/2026-12-08-record-census-and-decryption-yield.md).

## 7. Ranked questions for the next rounds

Re-ranked again after the radio was identified: that question is answered and leaves the list. What remains is ordered by value, discounted by whether it can be acted on today, and every open item now has its input written down.

| # | Question | Status | Cheapest legitimate answer | Blocked today by |
|---|---|---|---|---|
| 1 | Which board/panel revision is this specimen? | **Open, input ready** | Five label and board values, no power or disassembly ([owner checklist](owner-checklist.md)) | Nothing — awaiting the owner's values |
| 2 | Do ports 9000 and 8443 expose a documented-but-unlisted API? | **Open, approval ready** | One read-only `GET` per port under the [sign-off sheet](live-check-signoff.md) | Owner's one-sentence approval |
| 3 | Does the USB port enumerate the attached drive, as seen by metadata? | **Open, approval ready** | One allowed metadata read (U-003) under the same approval | Owner's approval |
| 4 | What components/modules does MG156 contain, and in what order? | Blocked | The `00199D-0156` modulus, then the written parse | No legitimate source (F-016); the largest single lever, ranked here only because it cannot be acted on |
| 5 | Is a legitimate execution path available (shell or developer interface)? | Blocked | Service documentation for a diagnostic mode; the `DEBUG` header only with a verified protocol | No documented interface; protocol, pinout and voltage unknown and unauthorized |
| 6 | Does the boot chain enforce signature checks? | Blocked | Vendor documentation, or a shell/UART observation of boot state | No shell, no UART access, no documentation |
| 7 | What are the RAM and eMMC parts and capacities? | Blocked, ask ready | Technician service manual or parts list, now drafted as a support question ([outreach drafts](outreach-drafts.md) §1b), or a bare-board photograph | Heatsink covers the parts; disassembly not authorized; no public listing names them (H-012) |
| 8 | What kernel version, libc and filesystem layout does it run? | Blocked | The directory (#4) names modules; a shell would confirm at runtime | #4 or #5 |
| 9 | Is CVE-2021-27944 applicable to this firmware? | Blocked | Compare SCPL version and endpoint family against the advisory, without exercising it | No exploit authorization; and it would not be used if applicable |
| 10 | What does Vizio's corresponding source for MT5581 contain? | Blocked | The prepared CCS/OSS request, or the SFC outcome | §1c is dispatching (2026-12-08) but asks TPV; the Vizio §1 request is still unsent and possibly fee-bearing; no verdict as of 2026-12-08. Answers Goal A only: the 2025-12-23 order confirms no reinstall obligation (F-019) |

## 8. If the archive stays closed

The archive is one lever, not the programme. Without it the following still happens, and only the last group is genuinely lost.

| Still achievable offline or with owner approval | Needs the archive, a shell or vendor source |
|---|---|
| Every non-compute subsystem identified and documented: radio (done), board and panel revisions, ports and network surface, update mechanics | Kernel version, ABI and libc |
| Model and firmware history, and a compatibility matrix across the revision families | RAM size and type, eMMC part and capacity |
| The update container documented as a design, without its payload | Secure-boot and fuse state |
| A fully specified, approvable live test plan with acceptance criteria | Any execution, boot or port story, and any thermal or performance work |
| The CCS request, which is the only legitimate route to the source itself | Driver set as actually built and loaded |

Bluntly: offline work can explain what the television *is* and how its update and network surfaces behave. It cannot produce a specification of the software it runs, and no amount of further static analysis changes that. The three real doors are the model-group modulus, a legitimate shell, or vendor source - in that order of cost, and the last of them is the weakest for execution: the 2025-12-23 order holds that GPLv2 grants no right to reinstall modified software, so source buys understanding and a port base, never a way in (F-019).

## 9. Directions now closed

- **Wireless identification** — closed: module and silicon established from a manufacturer specification and an FCC filing, with 2.4 GHz-only and no-Bluetooth settled (H-011/E-050).
- **OTA static analysis** — closed to the limit of public key material (F-013/F-014/F-015).
- **Public UTV key coverage for this model group** — closed (two entries tested, both fail the signature oracle).
- **Key-material hunt** — closed: the public set was enumerated in full, its provenance is device-memory extraction, no vendor PC-side updater exists, and private keys were declined (F-016).
- **Record-level signal** — closed: all 243 records are catalogued and the ciphertext-block structure is characterised; nothing further is derivable from clear headers alone (F-017/F-018).
- **Public MT5581 source and mainline support searches** — closed in earlier rounds (E-030, E-028).
- **Service-menu item documentation** — closed: no item-level source exists in anything reviewed.
- **Public MStar bootloader support for MT5581** — closed: the public mboot tree covers 25+ older code-named MStar platforms, has no MT5581 directory, and is NAND-era (E-071).
