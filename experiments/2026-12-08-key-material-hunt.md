# Experiment: F-016 — Search for the `00199D-0156` UTV modulus in legitimate public sources

- Record date / UTC time: 2026-12-08 (UTC date; exact time not recorded)
- Specimen label: D40F-G9-01 (reference only; no device contact)
- Model, board, firmware: Vizio D40f-G9 / TP.MT5581.PB761 / MT5581 family; package `4.600.601.0-10` (MG156)
- Test catalog ID: F-016
- Mode: offline (public-source review) plus local validation against the existing signature oracle
- Tool and version: repository HTTP client, local Python 3.11.9 `pow()` oracle against the package's first key header
- Prerequisites and safety conditions: no TV contact, no scan, no pairing, no message; no private key material used; no attempt to break or forge a signature
- Expected observation: establish whether the modulus for model group `00199D-0156` is obtainable from a source an owner may legitimately use

## Method

1. Enumerated the complete UTV collection of the public extractor's key set, rather than matching identifiers by pattern, and counted every entry.
2. Read the provenance statement attached to the entries that do exist, to establish how such keys enter the public record.
3. Reviewed Vizio's own update documentation across several model generations to establish whether any PC-side updater exists that would carry the client library.
4. Reviewed the extractor's other Vizio-related collection to see whether it covers this container family.
5. Validated each available UTV modulus against the package header with the existing oracle (`pow(header, 65537, n)` then test for the documented signature).

## Results

- **F-016 (OBSERVED; no legitimate public source for this group).**
  - The UTV collection contains exactly **two** entries, both for OUI `00199D`: `00199D-0274` and `00199D-3118`. There is no `00199D-0156` entry, no wildcard, and no second key file shipped with the tool. Enumeration was by collection membership, not by grep, so this count is complete for that set.
  - Both existing entries are annotated as Vizio model groups, and the contribution record for one of them states the key was obtained by loading it into a television's memory and dumping that memory. **The public record therefore contains no vendor-published key channel**: these moduli entered the public set through device-side extraction, not through documentation, a specification or a vendor tool.
  - Vizio's published update procedure for every generation reviewed is on-device: the set downloads and installs on its own, or the owner places `updatelogic.txt` and the `.utv` on a FAT-formatted USB drive and the television performs the update. No PC-side updater, companion application or desktop flasher is documented, so there is no vendor binary in which this modulus would ship.
  - The extractor's adjacent Vizio collection covers a **different** container family (JWT-claims based) and holds private keys for `MG3xx` groups. It does not apply to this UpdateLogic container, and private-key material was deliberately not used: recovering a payload with someone else's private key is circumvention, not the legitimate key this thread was asked to find.
  - Oracle run against the package: neither available modulus recovers the header (recorded previously as F-015, unchanged).
  - Conclusion: the modulus for `00199D-0156` is **not available from any public, owner-downloadable source identified**. The remaining routes are device-side (excluded by the project gates) or an unpublished leak.

## Outcome

OBSERVED (negative). No key was obtained, no private key was used, and no signature was attacked.

## Limitations

- A private key set, an unlisted fork or a later publication could cover this group; this is a point-in-time review of the public set and its documented sources.
- The provenance statement for one key is a contributor's own description and was not independently verified.
- The enumeration covers the public extractor's shipped key file only; other tools may carry different sets that were not located.

## Follow-up or stop reason

Stop. Chasing this further means either device-side extraction (excluded) or obtaining unpublished material (not legitimate). Resume only if a public source publishes a modulus for `00199D-0156`; the acceptance test is stated in the [study map](../docs/study-map.md).
