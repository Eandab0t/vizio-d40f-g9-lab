# Experiment: F-019/H-012 — Legal basis for the source request, and two exhausted identification routes

- Record date / UTC time: 2026-12-08 (UTC date; exact time not recorded)
- Specimen label: D40F-G9-01 (reference only; no device contact)
- Model, board, firmware: Vizio D40f-G9 / TP.MT5581.PB761; installed system `4.600.601.0-8`
- Test catalog IDs: F-019, H-012
- Mode: offline (public-source review)
- Tool and version: public web sources; no TV contact, no scan, no messages sent
- Prerequisites and safety conditions: no device contact, no purchase, no external message
- Expected observation: establish whether the pending source request rests on a still-valid legal basis, and whether public regulatory or repair material can identify the SoC, RAM or eMMC

## Question

Two questions that were being assumed rather than checked: (1) does the legal route to vendor source still promise what earlier records implied, and (2) is there any public regulatory or repair channel that yields component markings without opening the set?

## Method

1. Read SFC's own reporting on the December 2025 order, then an independent law-firm summary of the same order, to separate the holding from commentary.
2. Compared the resulting timeline against what this repository recorded previously.
3. Attempted grantee enumeration for a television filing, and reviewed what Part 15 requires of a television as opposed to a radio module.
4. Searched repair and parts material for this exact board for photographs or listings naming SoC, RAM or eMMC parts.

## Results

**F-019 (OBSERVED; the source obligation is narrower than assumed).**

- On **23 December 2025** the Superior Court of California, County of Orange (Judge Leal) granted Vizio's motion for summary adjudication. The court held that GPLv2 and LGPLv2.1 **do not require** a distributor to provide the information needed to reinstall modified software onto the device such that the device continues to function properly. The obligation is to provide complete corresponding source "in a manner that allows the source code to be obtained and revised ... for use in other applications".
- SFC disputes the significance of the order: it says the position Vizio moved against was one SFC never held, that SFC's own motion on third-party-beneficiary standing was still undecided at that date, and that SFC continues to seek the installation scripts. The third-party-beneficiary question is the case's central issue and remained undecided.
- **Consequence for this project, stated plainly:** vendor source would answer most of Goal A - kernel family and version, configuration, device tree, driver set, toolchain, ABIs - and would be the base for a port. It does **not** create a right or a mechanism to install modified software on this television. Even full compliance by Vizio would leave the boot-chain and secure-boot gate exactly where it is. Any roadmap entry that treats source as an execution path is wrong and is corrected in the study map.
- Timeline correction: an independent summary published 2026-01-05 recorded the trial as scheduled for **12 January 2026**, while secondary reporting used in earlier records put the start at **2026-08-10**, and the SFC case page (last updated 2026-02-27) says "late 2026". The consistent reading is that the trial date moved; the exact sequence is not established from these sources. No verdict was identified as of 2026-12-08.

**H-012 (OBSERVED, negative; two identification routes closed).**

- **FCC route closed.** Grantee code `2AAAO` was checked directly and belongs to an unrelated Shenzhen camera maker, so it is not Vizio's. More fundamentally, a television is a Part 15 Subpart B unintentional radiator: it is subject to verification or a supplier's declaration, not certification, so the set itself commonly carries **no FCC ID at all** - only the radio module is certified. That is why the module filing (`2AC23-W7LM1110`) exists and why a television filing search is unlikely to produce internal photographs of this board. Earlier records treated "read the FCC ID off the label" as a promising route; that expectation was overstated.
- **Repair-photograph route closed.** A search of parts vendors and repair listings for `TP.MT5581.PB761` returned only part cross-references and pricing. No listing or thread names an SoC, RAM or eMMC part, and no photograph with the heatsink removed was located. Vendor listings do add further part numbers for the same board (`6M03A0003E00J`, `6M03C0003K000`, `AWLM994CGRA`, `L18083782`, `A19051169`), which reinforces the revision-fragmentation problem without identifying silicon.
- Net effect: component identification (Goal A) still depends on the owner's label values, a technician manual, or a shell. No public route was found.

## Outcome

OBSERVED for both. No live test, no purchase, no message.

## Limitations

- The order was read through SFC's account and one law-firm summary, not the filed text. The primary minute order is public and was not retrieved.
- Legal effect is limited to GPLv2/LGPLv2.1 in a US state court; GPLv3 obligations differ and were not assessed as applying here.
- The trial-date discrepancy is unresolved; only the existence of a move is supported.
- The repair search covered English-language parts vendors and did not cover non-English repair forums in depth.

## Follow-up or stop reason

Stop both sub-threads. The legal question is settled enough to correct the roadmap, and the two identification routes produced nothing further to chase. Recorded as F-019 and H-012; the request draft is tightened to match the actual obligation.
