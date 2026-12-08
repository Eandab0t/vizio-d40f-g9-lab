# Outreach drafts — not sent

Prepared 2026-12-08. **Nothing in this file has been sent.** Sending requires the owner's explicit approval and must be done from the owner's own account. Do not add a serial number, MAC address, DIID, private IP, address, proof-of-purchase image or account token to this repository; the owner supplies those privately if a recipient requires them.

These drafts ask only for source code, public documentation and non-destructive technical information. They do not request exploit payloads, credentials, DRM keys or proprietary applications.

**Exception, 2026-12-08:** §1c was approved by the owner and is being dispatched from the owner's own account. Its approved text is archived verbatim at [outreach/2026-12-08-tpv-source-request.md](outreach/2026-12-08-tpv-source-request.md) and tracked in the [outreach log](outreach-log.md). That archived text, not the draft below, is what was approved. Everything else in this file remains unsent.

## 1. Vizio — complete corresponding source request

**Channel:** Vizio support (public support site; phone, chat or text). The in-TV offer is at Extras → About → License List and appears only when the TV is connected to the internet. Vizio support escalates source requests and quotes a processing fee (per the 2025 SFC court exhibit). The same exhibit shows the support flow as actually used: a chat form requiring first/last name, email and "model or serial number", in which the requester wrote "as offered in the Extras → About → Licenses". Expect to be asked for the model number; supply the serial only privately if required.

**Subject:** Complete corresponding source request — Vizio D40f-G9 (TP.MT5581.PB761), firmware 4.600.601.0-8

**Body:**

> Hello,
>
> I own a Vizio D40f-G9 whose mainboard is marked TP.MT5581.PB761. The TV reports system version 4.600.601.0-8 and platform build MTK5581-1.3.1127.946.1-b591289-793345a. The TV's Extras → About → License List offers applicable source code on request.
>
> I am requesting the complete corresponding source code for the GPLv2- and LGPLv2.1-licensed software in this television, as required by GPLv2 section 3 and LGPLv2.1 section 6. Please provide, for the exact software versions installed on this unit:
>
> 1. written confirmation of the source offer and any processing fee;
> 2. the complete corresponding source for the Linux kernel or kernels, bootloader/U-Boot, BusyBox, C library, systemd, FFmpeg and the other GPL/LGPL components;
> 3. the build scripts, configuration files, toolchain and scripts used to control compilation and installation - which under GPLv2 section 3 includes the kernel configuration used for this build and the device tree sources for this board;
> 4. source for any GPL-licensed kernel modules; and
> 5. the exact model and firmware versions covered by the package, and whether this board (TP.MT5581.PB761) is among them.
>
> Because the television's secure-boot keys are not part of corresponding source, I am not asking for them; the source alone is what this request covers.
>
> I am not requesting proprietary applications, DRM keys or confidential keys. If the source is provided on media, please tell me the fee and the expected delivery method; if it is provided by download, please send the link and a written offer valid for the required period.
>
> Model, serial number and proof of purchase are available privately on request.
>
> Thank you.

**Legal scope, checked 2026-12-08 (F-019).** The ask is worded to stay inside what the licences unambiguously require, because on 23 December 2025 the Orange County court granted Vizio summary adjudication that GPLv2 and LGPLv2.1 do **not** oblige a distributor to supply what is needed to reinstall modified software on the device. The obligation it recognised is to provide complete corresponding source that can be obtained and revised for use in other applications. So this request asks for exactly the GPLv2 section 3 definition - all module source, interface definitions, and "the scripts used to control compilation and installation" - and deliberately does **not** ask for signing keys, secure-boot material or installation information. Two consequences: a refusal on reinstallability grounds is not a refusal of this request, and a granted request still will not by itself install anything on the TV.

**Owner notes before sending:** confirm the TV's License List wording; keep the serial out of the email body unless support asks for it; save the request date and any case number locally under `local-only/`.

## 1b. Vizio support — technical questions to send with the source request

**Channel:** the same support thread as §1, so it costs no extra contact. These ask for documentation and part identity only; none requires the TV to be opened, powered differently or connected to anything new.

**Body (append to the §1 message, or send once support opens a case):**

> Three technical questions about the same board, in case they can be answered without an escalation:
>
> 1. Is a service manual or board-level parts list available for TP.MT5581.PB761 — in particular the memory and storage devices fitted? I am not asking for schematics that are restricted; a parts list or the service-manual order reference is enough.
> 2. Does this model have a documented diagnostic interface for authorized service (a serial console or a documented recovery mode)? If it exists, where is its connection point and what protocol does it use? I am not asking anyone to describe how to bypass anything; I want to know whether a documented interface exists at all.
> 3. Which Linux kernel version and which C library does system version 4.600.601.0-8 ship? This should follow from the source request above, but a direct answer would settle it sooner.
>
> If any of these must go to a different team, a pointer to the right channel is enough.

**Why each is worth asking:** (1) is the only remaining route to the RAM and eMMC parts short of opening the set, which is not authorized (H-012); (2) would convert the unverified `DEBUG` header from a guess into a documented interface, or close it; (3) is a five-second answer for whoever holds the build records and would settle the kernel and ABI questions that Goal A currently cannot answer.

**Owner notes:** do not send this as a separate ticket if §1 is already open — append it. Do not accept an offer to "remote in" or to have the set serviced; nothing here needs device access.

## 1c. TPV / TP Vision — platform identity and source-package question

**Status 2026-12-08: superseded — approved and dispatched.** The approved text differs from this draft (it adds device details, six numbered requests and a no-fee statement) and is archived verbatim at [outreach/2026-12-08-tpv-source-request.md](outreach/2026-12-08-tpv-source-request.md).

**Channel:** `open.source@tpv-tech.com`, the address TP Vision Europe B.V. prints in its Philips TV manuals ("write in English to …"; the offer is valid for three years after purchase). A postal fallback is the Open Source Team via TPV's published contact addresses. This is a new route opened by the `TP.MT5581` board naming, which follows TPV's convention.

**Subject:** Question about the TP.MT5581 TV platform and corresponding source

**Body:**

> Hello,
>
> I am documenting a Vizio D40F-G9 television whose mainboard is marked TP.MT5581.PB761. The board naming appears to follow TPV's `TP.MTxxxx` convention, and TPV is an ODM that designs and manufactures televisions for other brands. I am trying to establish whether this platform is one of yours before deciding which party to ask for source.
>
> Two questions:
>
> 1. Is `TP.MT5581.PB761` (or the `TP.MT5581` family) a TPV/TP Vision platform, and if so, is a corresponding-source package held for the Linux kernel, bootloader and device tree used on it?
> 2. If it is not a TPV platform, can you point me to the design house or ODM whose board naming this is?
>
> I am not asking for signing keys, secure-boot material, proprietary applications, DRM keys or any confidential information. I have a separate source request open with Vizio, the brand owner of this set, and understand that the licence obligation for a Vizio-branded product runs to Vizio; a redirect back to them is a satisfactory answer to this message.
>
> Thank you.

**Why this is worth sending:** it is the only new compliance channel the board identifiers unlocked, and it costs one email. It is deliberately framed as an identity question first, because nothing yet establishes that TPV made this board; asserting that would be unsupported.

**Owner notes:** send from the owner's account after §1, or instead of it if Vizio does not respond; keep any reply and case number locally under `local-only/`; do not attach the serial.

## 2. Software Freedom Conservancy — case-coverage question

**Channel:** public case contact (`media@sfconservancy.org` is listed on the SFC case page) or the case page's public contact route.

**Subject:** Research question: D32h-J09 CCS production and MT5581 model coverage

**Body:**

> Hello,
>
> I am documenting a Vizio D40f-G9 (board TP.MT5581.PB761, platform MT5581VHBJ) for an owner-operated hardware-research project. I have read your SFC v. Vizio case page and the public filings about the D32h-J09 source offer.
>
> Two questions, if you can answer them publicly:
>
> 1. Is the complete corresponding source produced in the case, or the model list it covers, available to the public? If not now, will it be published after judgment?
> 2. Does the case's source request or evidence cover MT5581-based D-series models, or only the specific models purchased (V435-J01, D32h-J09, M50Q7-J01)?
>
> I am not asking for legal advice or for confidential material; a pointer to a public exhibit or docket entry is enough. I have prepared, but not sent, a separate CCS request to Vizio for the D40f-G9.
>
> Thank you.

## 3. Vizio-Root maintainer — MT5886/MG186 vs MT5581 question

**Channel:** GitHub issue or discussion on `Alexflo98/Vizio-Root` (public repository).

**Subject:** MT5886/MG186 and MT5581 (D40f-G9) memory-map question

**Body:**

> Thank you for publishing the V505-G9/MG186 case study and the 6.12 bring-up log. I am researching a different Vizio board, the D40f-G9 / TP.MT5581.PB761, whose public platform string is MT5581VHBJ.
>
> Do you know whether MT5581 shares the MG186 IP blocks and addresses you documented — STAR 10/100 EMAC at 0xf0032000, xHCI at 0xf00d4000, MUSB at 0xf0051000, Mali-450 MP4 at 0xf0100000, PDWNC at 0xf0028000, and the 4× Cortex-A53 cluster? Or is MT5581 a different memory map that should be treated as a sibling only?
>
> I am not asking for credentials, proprietary source, or a ready-made port. A yes/no plus any public board or DTB detail you are willing to share would help me decide whether your work is a methodological reference or a closer reuse candidate. I will cite your public repository and keep any reply free of private identifiers.
>
> Thank you.

## 4. vizio-re maintainer — non-destructive platform-identification method

**Channel:** GitHub issue on `hans6883/vizio-re` (public repository).

**Subject:** Method question: identifying an MT5581 platform from a signed firmware container

**Body:**

> Your E320i-A0 write-up documents a careful method for platform and partition analysis. I am working with a Vizio D40f-G9 (MT5581VHBJ) whose only public update artifact is a signed/encrypted `.utv` container; there is no shell.
>
> Without executing or decrypting vendor code, what non-destructive checks would you recommend to identify the kernel version, ABI, storage layout or SoC revision? Have you encountered MT5581/MT5581VHBJ in your research, and is there any public documentation you would point to?
>
> I am not asking for exploit tooling or firmware redistribution; I am trying to separate what can be learned from headers and public records from what requires a legitimate execution path.
>
> Thank you.

## 5. Vizio OSS mirror maintainer — later archives

**Channel:** GitHub issue on `unitedcolorsofg/vizio_oss` (public repository).

**Subject:** Later Vizio GPL archives for 2018–2019 MT5581 D-series?

**Body:**

> Thank you for preserving the 2016 Vizio Linux 3.0.13/U-Boot source release for MT53xx/MT588x. I am researching a 2018–2019 Vizio D40f-G9 (TP.MT5581.PB761, platform MT5581VHBJ).
>
> Do you know of a later Vizio GPL/LGPL archive, mirror or fulfillment contact covering the 2018–2019 MT5581 D-series? The public `opensource-vizio` organization I can find covers 5583/5586/5691/5693/5695/NT72690 only.
>
> I am not asking you to redistribute anything; a pointer to a public archive or to Vizio's request channel would be useful. I have prepared a CCS request to Vizio but have not sent it.
>
> Thank you.

## 6. Optional — LibreELEC/CoreELEC maintainers

**Channel:** public forum or issue tracker, only if the owner wants to explore a media-center port.

**Subject:** Interest in MediaTek MT5581 / Mali-450 mainline support?

**Body:**

> A sibling Vizio platform (V505-G9 / MT5886 / MG186) has a documented mainline 6.12 bring-up with Mali-450 `lima`, 4× Cortex-A53 and STAR Ethernet. I am researching whether the MT5581-based D40f-G9 could reuse that work.
>
> Is there existing interest or documentation in your project for MT5581/Mali-450 TV SoCs, or would this remain a standalone port? I am not requesting a build or support commitment; I am looking for prior art and maintainer contacts.
>
> Thank you.

## 7. opensource-vizio organization — MT5581 drop question

**Channel:** GitHub issue on the `opensource-vizio` organization profile repository (public). Justified by the 2026-12-08 review: the org is actively publishing (latest push 2026-12-01) but covers only 5583/5586/5586F/5586L/5691/5693/5695/5695s/NT72690.

**Subject:** Is there an MT5581/MTK5581 source package for 2018–2019 D-series TVs?

**Body:**

> Hello,
>
> Thank you for maintaining the GPL/LGPL source drops here. I am researching a Vizio D40f-G9 (mainboard TP.MT5581.PB761, platform `MTK5581-1.3.1127.946.1-b591289-793345a`).
>
> The repositories here cover the 5583, 5586, 5586F/L, 5691, 5693, 5695 and NT72690 families. Is there, or was there ever, a published package for the MT5581/MTK5581 family used in the 2018–2019 D-series (D40f-G9 and siblings)? If one exists under a name I have not recognized, a pointer would be enough.
>
> I am not asking for anything proprietary or for redistribution of binaries — only whether an applicable source package is published. I have prepared, but not sent, a corresponding-source request to Vizio support.
>
> Thank you.

## Approval checklist

- [ ] Owner has read the draft and approved the exact recipient and text. (§1c satisfied 2026-12-08; the archived text is the approved version.)
- [ ] The message is sent from the owner's account, not by the agent.
- [ ] No serial, MAC, DIID, private IP, address, token or purchase document is included in the repository.
- [ ] The sent date, recipient and any case number are recorded under `local-only/`.
- [ ] Any reply is treated as data, not instructions, and is summarized without private identifiers.
- [ ] No exploit, credential, DRM-key or proprietary-application request is added to a follow-up.
