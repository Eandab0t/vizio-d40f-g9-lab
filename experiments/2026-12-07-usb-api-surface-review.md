# Experiment: U-004 - Offline review of public SmartCast client source for USB and media fields

- Record date / UTC time: 2026-12-07 (UTC date)
- Specimen label: N/A (no device contact)
- Model, board, firmware: D40f-G9 / TP.MT5581.PB761 reference only
- Test catalog ID: U-004 (offline preparation; live U-003 not run)
- Mode: offline (public source review)
- Tool and version: GitHub raw source fetch (curl), get-air/vizio `main` (fetched 2026-12-07)
- Prerequisites and safety conditions: No TV contact; no scan; no pairing; no settings writes.
- Expected observation: Determine whether public SmartCast client/docs expose a USB-state/media-storage field that could be checked read-only.
- Method: Reviewed get-air/vizio README and source files (`Protocol.ts`, `Client.ts`, `Schemas.ts`, `Remote.ts`) for USB/storage/drive/media enumeration fields.
- Outcome: OBSERVED (negative documentation observation)
- Measured results and units: No USB/storage/drive/media enumeration field or endpoint observed in the reviewed files. A `MEDIA_STATE` string field (playback state) is present in `Client.ts`/`Schemas.ts`; it is not a storage/enumeration field, and its live behavior was not tested.
- Evidence reference (redacted): https://github.com/get-air/vizio (source reviewed via raw GitHub content); local notes only.
- Confidence: Confirmed for reviewed source snapshot. Not proof that firmware lacks such a field.
- Limitations: Only one public client reviewed; no live endpoint response inspected in this run; U-003 remains blocked pending safe/isolated/identity-verified hardware gate.
- Follow-up or stop reason: If live gate opens, perform U-003 as read-only check against already-known endpoints only; record BLOCKED/NOT OBSERVED if no explicit field is present.
