# Execution probe

A single static binary that answers the Goal A questions the moment any legitimate execution or shell access exists, then proves a listening socket works. It is the day-one instrument; the [day-one checklist](../docs/day-one-checklist.md) is the day-one procedure.

## Status: source complete, **not built**

No C compiler is installed on the research workstation (no `gcc`, `clang` or `zig`; only Python and Git), so this has never been compiled, let alone run. That is stated here rather than implied by a directory of source files:

| Artefact | State |
|---|---|
| `probe.c` | Written, reviewed by reading, **never compiled** |
| `build.sh` | Written, **never executed to completion** (exits with SKIP for every target on this host) |
| Binaries | **None exist.** Nothing to run on the TV, and nothing would be run anyway |
| Hardware behaviour | **Unverified.** No claim is made that any of this works on the D40f-G9 |

The first cycle with a compiler available must build it, record the provenance block, and — only under a live-test approval — run it.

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
