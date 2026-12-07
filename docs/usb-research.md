# USB research

## Current state

A USB flash drive was reported physically connected to the motherboard. Physical insertion does not prove enumeration, mounting, media playback, boot, script execution, or application execution.

No USB enumeration, mount, media playback, boot, script execution, or custom application execution has been verified on this D40f-G9.

## Known/documented behavior (exact-model)

- Vizio Firmware Information 156 (D24h-G9/D32h-G9/D40f-G9) documents the official USB firmware update procedure: extract ZIP, place the two files (`updatelogic.txt` + `.utv`) on a FAT USB drive (no other files/folder), TV on "No Signal" input, insert USB, follow on-screen prompts. This is an official proprietary firmware-update flow, not an app-execution or Linux-boot path.
- No model-specific documentation found for USB boot into Linux, USB shell/ADB, autorun scripts, or arbitrary executable loading.

## Public prior art (not this model)

Vizio-Root (MG186/V505-G9, different platform) reports Alpine USB live OS boot after root/warm-handoff on that device. This is **not evidence** of USB boot capability on D40f-G9/MT5581 and must not be treated as transferable.

## Safe handling

- Leave drive contents unchanged.
- Do not format, repartition, or write autorun/firmware/boot images.
- Do not install the official firmware package as an experiment.
- Record only exact-model documentation or direct read-only observations.

## Limitation

No supported read-only means to establish USB enumeration has been identified in this investigation; ordinary media support must be checked separately against the exact-model manual. Record as unknown; do not invent a test.
