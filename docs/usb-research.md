# USB research

## Current state (this specimen)

Owner reports a USB flash drive is physically connected to the motherboard. Physical insertion does not prove enumeration, mounting, media playback, boot, script execution, or application execution.

No USB enumeration, mount, media playback, boot, script execution, or custom application execution has been verified on this D40f-G9.

## Manufacturer-documented USB capabilities (D24h-G9/D40f-G9/D50x-G9/V505-G9 manual)

Source: Vizio user manual (D24h-G9/D40f-G9/D50x-G9/V505-G9 UM-ENG, 2019; https://cdn.vizio.com/user-manual/PDF/2019/TV/UM/D24h-G9_D40f-G9_D50x-G9_V505-G9_UM-ENG.pdf?language=en_US), pages 9, 42-45, 50.

- Rear panel (D40f-G9): USB port labeled "Connect a USB thumb drive to play photo, music, or video" (p.9).
- USB Media Player (p.42-45): plays music, video, or photos from a USB thumb drive. Drive must be formatted as FAT32; files must end in a supported file extension (examples given: `.mp3`, `.jpg`). Player is not designed to play media from external hard drives, MP3 players, cameras, or smartphones. On-screen browsers shown for music (track/album/artist/duration), video (file/date/duration), and photos (filename/resolution/size, slideshow/fullscreen).
- Specs (p.50, D40f-G9 column): 1 USB port; 1 Ethernet input; 2 HDMI inputs; 1 Component; 1 Composite; 1 RF antenna input; Audio outputs: HDMI ARC, RCA, Digital Optical. (D40f-G9 supports Wireless-N per p.25.)
- Limitation: the manual gives extension examples only (`.mp3`, `.jpg`, etc.) and does not publish a complete codec/container/bitrate matrix in the cited pages. Complete supported-format details remain not fully documented here.

These are manufacturer-documented capabilities for the model family/manual, not physically verified behavior on this specimen.

## Manufacturer-documented USB firmware update (exact model)

- Vizio Firmware Information 156 (D24h-G9/D32h-G9/D40f-G9) documents USB firmware update: extract ZIP, place the two files (`updatelogic.txt` + `.utv`) on a FAT USB drive (no other files/folder), TV on "No Signal" input, insert USB, follow on-screen prompts. This is an official proprietary firmware-update flow.
- The `.utv` package is a signed/encrypted-style vendor container (offline observation; see firmware analysis). It is not an app-execution or Linux-boot path.

## Public prior art (not this model)

Vizio-Root (MG186/V505-G9, different platform) reports Alpine USB live OS boot after root/warm-handoff on that device. This is **not evidence** of USB boot capability on D40f-G9/MT5581 and must not be treated as transferable.

## Safe handling

- Leave drive contents unchanged.
- Do not format, repartition, or write autorun/firmware/boot images.
- Do not install the official firmware package as an experiment.
- Record only exact-model documentation or direct observation.

## Limitation

No model-specific documentation found for USB boot into Linux, USB shell/ADB, autorun scripts, or arbitrary executable loading. Without a supported shell/execution mechanism or on-screen confirmation, USB enumeration status cannot be established by zero-cost software-only means from this repo. Record as unknown; do not invent a test.

## Public SmartCast API surface (offline review, U-004)

Source reviewed (2026-12-07): get-air/vizio (public SmartCast client library) README and source (`src/Protocol.ts`, `src/Client.ts`, `src/Schemas.ts`, `src/Remote.ts`; commit-reviewed via GitHub raw file fetch, no device contact).

- The library exposes documented control/metadata endpoints (power/input/volume/app/remote/key/text/pairing and related state). No USB, storage, drive, or media-file enumeration field/endpoint was observed in the reviewed source.
- A `MEDIA_STATE` string field (playback state) appears in the reviewed client schema. It is not a storage/enumeration field, and its live behavior on this firmware is unverified.
- This is a negative documentation observation only: absence from this client does not prove the firmware exposes no USB-state field. U-003 remains a live read-only test (blocked by safety/identity gate) to check already-documented metadata endpoints on the target for an explicit USB-state field; if unavailable, record BLOCKED/NOT OBSERVED.
