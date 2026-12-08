# Owner checklist: five values that unblock the roadmap

One page, no tools, no disassembly, no power. Everything here is read off labels that are already visible. The point is to pin the exact board/panel variant, because at least twelve Vizio part numbers map to `TP.MT5581.PB761` and results from one revision do not transfer to another.

## What to read

| Where | What | Example shape | Why it matters |
| --- | --- | --- | --- |
| Rear label | Model number | `D40F-G9` | Ties the unit to the manual, firmware article and compatibility row |
| Rear label | **First 10 characters of the serial only** | digits then an 8-letter code, shape `12ABCDEFGH` | The 8-letter code is the **version prefix** that distinguishes board/panel variants; the rest of the serial is unit-unique and is not needed |
| Rear label | FCC ID, if one is printed | often absent on a TV | A television is a Part 15 unintentional radiator, so it usually carries no FCC ID of its own; when one is printed it is normally the radio module's, which identifies the module rather than the host board (H-012) |
| Main board, silkscreen | Board number | `TP.MT5581.PB761` | Confirms no substitution; already recorded, worth re-confirming |
| Main board, sticker | Vizio part number | `6M03M0004V00R` or `6M03A0002W00J` | **The** part-variant key; vendors distinguish 12+ numbers on this board |
| Panel edge or board sticker | Panel number | `V400HJ9-D03` | Pairs board revision with panel revision |
| Wi-Fi card | Module marking | `W7LM1110` or `W7LM1110A` | Separates the two module variants; the `A` part is listed for a different host family |

## What each value unlocks

- **Model** - the user manual and firmware article for the line, and the correct row in the compatibility matrix.
- **Serial version prefix** - which revision family this unit belongs to; this is what makes any later measurement comparable to another unit's.
- **Board sticker part number** - the exact replacement part and the revision family behind it; the single most useful value for cross-unit comparison.
- **Panel number** - board/panel pairing, and the correct backlight and panel part lookups.
- **FCC ID** - a filing lookup that names the module and its approvals; it does not usually open up the host board, which is why this line is optional (H-012).
- **Wi-Fi card marking** - confirms or falsifies the module identification recorded in [hardware identification](hardware-identification.md).

## What must never be published

- The full serial number, the MAC address, the device ID/UDN, or any UUID.
- Local IP addresses, router details, pairing tokens or credentials.
- Photographs of the rear label or board in which any of the above is legible.
- Purchase records, order numbers or proof of purchase.

Only the five values above are needed. The full serial is never needed for any question this project has.

## Copy-paste request

```text
Five values from the labels on the set, no photos needed:

1. Model (rear label):
2. Serial, first 10 characters only (shape 12ABCDEFGH):
3. Board sticker part number, starts 6M03... (on the main board):
4. Panel number, starts V400... :
5. Wi-Fi card marking (W7LM1110 or W7LM1110A):

Please leave out the rest of the serial, the MAC address, and any pictures of
the label.
```

## Status

**Received 2026-12-08.** The owner read the values off the set and its stickers:

| Value | Result |
| --- | --- |
| Model | D40F-G9 |
| Serial prefix (8 characters only) | LINIXTAU |
| Board sticker part number | Not read; the set label gives Vizio part `10231000233`, which matches no public listing |
| Panel | V400HJ9-D03 Rev C1 |
| Wi-Fi card marking | W7LM1110 (PCB marking W7L) |

The board-revision question narrowed to the version family (LINIXTAU) but is not closed: the exact `6M03...` sticker value is still unread. Every result remains tied to one D40f-G9 of that family. See the label table in [hardware identification](hardware-identification.md).

## Decisions

| Date | Question | Decision | Record |
| --- | --- | --- | --- |
| 2026-12-08 | Should the §1c source and platform-identity request to `open.source@tpv-tech.com` be sent? | **Decided: yes.** The owner approved the exact text, and it is being dispatched from the owner's own account. A reminder is considered if no reply arrives within 30 days | [Approved text](outreach/2026-12-08-tpv-source-request.md), [outreach log](outreach-log.md) |

The §1 and §1b requests to Vizio support, and drafts 2-7, remain unsent; their approval state is unchanged.
