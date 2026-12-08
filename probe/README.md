# Execution probe

A single static binary that answers the Goal A questions the moment any legitimate execution or shell access exists, then proves a listening socket works. It is the day-one instrument; the [day-one checklist](../docs/day-one-checklist.md) is the day-one procedure.

## Status: compiles cleanly, **never run on the device**

The research workstation has no C compiler (no `gcc`, `clang` or `zig`; only Python and Git), so the build recorded here was performed **outside this workstation** by an independent build on 2026-12-08 using zig 0.14.1 as `zig cc` (E-058).

| Artefact | State |
|---|---|
| `probe.c` | Compiles warning-free for all four targets under `-Wall -Wextra` with the two fixes from that build applied |
| `build.sh` | Rewritten after that build to inspect every output and flag any dynamic result; not re-run against a full toolchain here |
| Binaries in this repository | **None.** Build outputs are ignored, and no binary is committed |
| Execution on x86_64 | **Observed:** the host build ran and printed every report section (E-058) |
| Execution on the D40f-G9 | **Never.** No ARM emulator was available and no such test is authorized |

### The shippable pair, with hashes

Only the musl builds are genuinely static; `zig cc` ignores `-static` for glibc, so the glibc variants link dynamically and would need a loader this television is not known to have. Ship these two, or neither:

| Target | Result | SHA-256 |
|---|---|---|
| `aarch64-linux-musl` | static, stripped, 64-bit ARM | `4c8be9e9af73c895db02f3c25d685b8733c82fdd6fd5c97c09825fbd9f262d5d` |
| `arm-linux-musleabihf` | static, stripped, 32-bit ARM EABI5 | `d8147563a66ea43bc57b016f9c7bed4cdba18a9ba4d259a1510f94c92d47ed57` |

Reproduce with the command that produced them:

```sh
zig cc -target aarch64-linux-musl -static -O2 -std=c99 \
  -D_POSIX_C_SOURCE=200809L -Wall -Wextra -o probe-aarch64-musl probe/probe.c
strip probe-aarch64-musl
```

Two source fixes were required by that build and are now in the tree: `IFF_UP` is hidden by strict POSIX feature macros in glibc (guarded with `#ifndef IFF_UP`), and the header comment `No <linux/*.h>` tripped `-Wcomment`.

## What it answers

| Goal A unknown | Where the probe answers it |
|---|---|
| CPU model, cores, features | `cpu.model_name`, `cpu.implementer`, `cpu.architecture`, `cpu.features`, `probe.ncpu_online`, `probe.ncpu_sysfs` |
| Word size and ABI actually in use | `probe.pointer_bits`, `probe.built_for`, `probe.compiled_abi` |
| Kernel and build string | `sys.release`, `sys.version`, `sys.machine` |
| Device-tree identity | `fdt.model`, `fdt.compatible` |
| RAM, including what is actually available | `mem.MemTotal`, `mem.MemAvailable`, `mem.SwapTotal` |
| Storage and filesystem layout | One `mount=` line per mount, pipe-separated as device, mountpoint, fstype |
| Network interfaces and state | One `iface=` line per address, with name, family, flags, up/down and address (address only with `--addrs`) |
| Whether a listening socket is permitted | `--serve` returns `{"probe":"ok",...}` on `GET /health` |

## Why one source can serve either libc

The source is C99 with POSIX.1-2008 calls only: no `<linux/*.h>`, no glibc extensions such as `gnu_get_libc_version`, no threads, no `strdup`. Every symbol it uses exists in both musl and glibc, so the same file compiles against either. Whether it *runs* depends on the architecture, which is why `build.sh` produces AArch64 and 32-bit ARM variants separately — an AArch64 binary cannot run on a 32-bit kernel, and that is a fact about the CPU, not about the libc.

Static linking is required for the intended use: a static binary needs neither the device's loader nor its libc, so a musl-static build runs on a glibc system and vice versa. That removes the ABI question from the binary entirely and leaves only the architecture question.

## Build

```sh
sh probe/build.sh
```

Targets, in preference order: `aarch64-musl-static`, `aarch64-glibc-static`, `armv7-musl-static`, `armv7-glibc-static`, plus a `zig cc` fallback if zig is installed. The script prints `SKIP` for any target whose compiler is absent, so a host with no toolchain produces a truthful "nothing was built" rather than a silent gap. Toolchain options, all zero-cost, are printed at the end.

Outputs and their provenance records go to `probe/out/`, which is ignored by Git. Binaries and provenance records are never committed; a completed build's provenance block is quoted into the evidence ledger instead.

## Run

```sh
./probe                 # report to stdout
./probe --json          # one-line summary
./probe --serve 8080    # GET /health and GET / on 127.0.0.1:8080
./probe --serve 8080 --bind 0.0.0.0   # only if the operator explicitly wants it reachable
```

Default binding is loopback on purpose: a health endpoint that appears on the LAN by accident is an exposure, and this project's rules forbid public exposure of management services.

## Safety properties

- Opens nothing for writing, anywhere. No `open(..., O_WRONLY)`, no `mkstemp`, no log file.
- Reads only `/proc`, `/sys` and the kernel's own interfaces.
- No `fork`, `exec`, `system`, `popen` or `dlopen`.
- No `/dev/mem`, no `/dev/mtd`, no block device access, no ioctl beyond `setsockopt` on its own socket.
- No network activity except accepting connections on its own listening socket.
- Single-threaded, so it cannot mask a resource limit by spawning.

## Limitations

- Unbuilt and unrun, as above; correctness of the C is asserted by reading, not by a compiler.
- The JSON mode is a summary only; the text report is canonical.
- `/proc/device-tree/model` is NUL-terminated on some kernels and not others; the text path prints the first line and may include a stray terminator, which is visible rather than fatal.
- A 32-bit kernel running a 64-bit-capable SoC would be reported correctly by `armv7` builds and would make the AArch64 builds unusable — this is why both exist.
- The probe cannot tell you whether the device *permits* execution; it only measures the device once something else has permitted it.
