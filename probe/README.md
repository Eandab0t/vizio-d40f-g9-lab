# Execution probe

A single static binary that answers the Goal A questions the moment any legitimate execution or shell access exists, then proves a listening socket works. It is the day-one instrument; the [day-one checklist](../docs/day-one-checklist.md) is the day-one procedure.

## Status: compiles and serves, **never run on the device**

The research workstation has no C compiler, so every build recorded here was performed **outside this workstation** with zig 0.14.1 as `zig cc` (E-058, E-060).

| Artefact | State |
|---|---|
| `probe.c` | Compiles warning-free from commit `43c5aaf`, which includes both parser fixes (E-060) |
| `--serve` mode | **Executed** on x86_64: `probe/smoke-test.sh` passes 7 of 7 checks (E-060) |
| Reporting mode | **Executed** on x86_64: every section prints |
| Binaries in this repository | **None.** Build outputs are ignored and never committed |
| Execution on the D40f-G9 | **Never.** No ARM emulator was available and no such test is authorized |

## The shippable pair, with hashes and sizes

Only the musl builds are genuinely static; `zig cc` ignores `-static` for glibc. Ship these two, or neither:

| Target | Result | Size | SHA-256 |
|---|---|---|---|
| `aarch64-linux-musl` | static, stripped, 64-bit ARM | 69,864 B | `b372e5470a2e9f99147e6b6efd32aa2eaf055e26dd01cbc13927b9711f860d56` |
| `arm-linux-musleabihf` | static, stripped, 32-bit ARM EABI5 | 61,792 B | `4d9265b3351304858df9d9da5cd91da98a2cf670a55d9ebe81d19aa0a17ecbee` |

Both were built from commit `43c5aaf` with zig 0.14.1, so the artefact and the tree are tied together: that commit is the source these hashes describe. They supersede the earlier 69,736 B / 61,672 B pair, which was built before the parser fixes.

`-s` is required, not cosmetic: without it the same source produces ~1.2 MB binaries carrying debug info. Reproduce the 64-bit one with:

```sh
zig cc -target aarch64-linux-musl -static -O2 -s -std=c99 \
  -D_POSIX_C_SOURCE=200809L -Wall -Wextra -o probe-aarch64-musl probe/probe.c
```

Two source fixes were required by the first build and are in the tree: `IFF_UP` is hidden by strict POSIX feature macros in glibc (guarded with `#ifndef IFF_UP`), and the header comment `No <linux/*.h>` tripped `-Wcomment`.

## Serve mode

```sh
./probe --serve 8080                  # GET /health, GET /, HEAD /health
./probe --serve 8080 --bind 0.0.0.0   # only if the operator wants it reachable
```

`GET /health` returns `{"probe":"ok","uptime_s":N,"cpus":N,"mem_available_kb":N}`. `HEAD` returns the same headers with no body and the correct `Content-Length`, because health checkers use it. Anything else, including `POST`, is a 404. Default binding is loopback: a health endpoint that appears on the LAN by accident is an exposure.

`sh probe/smoke-test.sh [PORT] [BINARY]` re-runs those checks against a local binary and exits non-zero on failure. It is wired into the test suite as `tests/test_probe_smoke.py`, which **skips cleanly** when no binary has been built rather than failing on a host without a compiler.

### Known limitation: one slow client delays everyone

The server is single-threaded by design, so a client that connects and sends nothing is released by a 5-second receive deadline (SO_RCVTIMEO) instead of hanging the loop forever — but for those five seconds, every other client waits behind it. That is a property of a single-threaded probe, not a defect to fix with threads: the probe's job is to prove a socket works, not to be a service. A real health endpoint on the device should be a separate, supervised process.

## What is unverified on ARM

Every `/proc` and `/sys` parser in this file has only ever seen x86_64 kernel output. Audited against what a 3.x-era MediaTek vendor kernel is likely to provide:

| Parser | Risk on this platform | Behaviour now |
|---|---|---|
| `MemAvailable` from `/proc/meminfo` | Added in Linux **3.14**; a 3.x vendor kernel may not have it | Prints `mem.MemAvailable=(absent)` in the report and `"mem_available_kb":null` in `/health` — never a fake number |
| `/sys/devices/system/cpu/cpuN` | Present on 3.x, but counts **present** CPUs, not online ones | Printed next to `probe.ncpu_online` from `sysconf`, so a mismatch is visible rather than hidden |
| `/proc/device-tree/model` | Needs `CONFIG_PROC_DEVICETREE`; not guaranteed on vendor builds | `(unavailable)` when absent |
| `/sys/firmware/devicetree/base/*` | Newer kernels only | `(unavailable)` when absent |
| `/proc/cpuinfo` fields | ARMv7 reports `Processor`, aarch64 reports `CPU implementer`; x86 reports `model name` | Each field printed only when the kernel provides it; a missing one prints nothing rather than a guess |
| `/proc/self/mounts` | Field format is stable, but a malformed line used to end the loop | Now read line by line; an unparsable line prints `mount.unparsed=1` and the table continues |
| `/proc/uptime`, `/proc/loadavg` | Stable since 2.6 | Unchanged |

What remains genuinely unknown until the binary runs on the device: whether the kernel exposes the device tree at either path, whether `MemAvailable` exists, and whether `cpuinfo` carries implementer and part fields. Those are measurements, not opinions, and the day-one checklist reads the same files directly so the two can be compared.

## Build

```sh
sh probe/build.sh
```

Targets: `aarch64` and `armv7` against musl (the shippable pair), then glibc variants, then a `zig cc` route if zig is present. The script inspects every output with `readelf`; anything with an `INTERP` segment is renamed `*.dynamic` and recorded as `static=no`, so the static claim is verified rather than assumed. Outputs and provenance records go to `probe/out/`, which is ignored by Git.

## Safety properties

- Opens nothing for writing, anywhere. No `open(..., O_WRONLY)`, no temporary files, no logs.
- Reads only `/proc`, `/sys` and the kernel's own interfaces.
- No `fork`, `exec`, `system`, `popen` or `dlopen`.
- No `/dev/mem`, no `/dev/mtd`, no block devices, no ioctl beyond `setsockopt` on its own socket.
- No network activity except accepting connections on its own listening socket.

## Limitations

- Never executed on ARM: behaviour on the device is unknown, and the unverified list above is the honest scope of that.
- The absent-`MemAvailable` branch (kernel older than 3.14) is unexercised. Exercise it against a fake `/proc` before trusting it on a 3.x vendor kernel; the code path exists but no test has entered it.
- `build.sh` has not been run end to end against a full toolchain by this workstation; its static-detection path is reasoned, not exercised here.
- The `--json` mode is a summary; the text report is canonical.
- The probe cannot tell you whether the device *permits* execution; it measures the device once something else has permitted it.
