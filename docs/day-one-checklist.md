# Day-one checklist: the first ten minutes after execution access

The document to open first when any legitimate shell, console or execution path arrives. Every step is a read. The order is chosen so that nothing is written, mounted, loaded or reconfigured before the measurements are taken, and so that each answer is captured before the next command can change any state.

Test IDs F-020 (once performed). Nothing here has been run, because no execution path exists yet (H-004, H-011).

## Rules for this session

- Read-only. No `mount`, no `remount`, no `insmod`, no `dd`, no `flash_*`, no `setenv`, no `nandwrite`, no writing to `/dev/mem` or `/dev/mtd*`.
- If a step needs a write, it is not on this list. Stop and record why.
- Capture output **off the device**: pipe over the existing shell to the operator's machine (`ssh ... 'cmd' > local-file`), or read it on screen. Do not create files on the device to hold results, and do not fill a small rootfs with logs.
- Record the exact command and its raw output locally under `local-only/`. The repository gets the measurements, never the identifiers.
- If a command is missing, record that it was missing. A missing `lsblk` is itself a finding about the userspace.

## The steps, in order

| # | Unknown | The one command or file read | What a useful answer looks like | If it fails |
|---|---|---|---|---|
| 1 | Is this the right device, and what identity does the firmware claim? | `cat /proc/device-tree/model; echo; uname -a` | A model string and a kernel release line | No `/proc/device-tree` means an older or non-DT kernel; `uname` alone still answers the kernel question |
| 2 | Architecture and word size | `uname -m` then `getconf LONG_BIT 2>/dev/null || echo getconf-missing` | `aarch64` + `64`, or `armv7l` + `32` | If `getconf` is absent, `uname -m` is sufficient |
| 3 | C library and loader | `ldd --version 2>&1; ls -l /lib/ld-* 2>/dev/null` | musl prints `musl libc`, glibc prints `GNU C Library`; the loader path names the ABI (`ld-musl-aarch64.so.1` vs `ld-linux-aarch64.so.1`) | A missing `ldd` on a static-only userspace is a finding, not a problem |
| 4 | Full kernel identity and build | `cat /proc/version; cat /proc/cmdline` | Compiler and build date; the boot args name the console, root device and any `androidboot`/`mtk` switches | Either file unreadable is unusual and worth recording as such |
| 5 | CPU model, cores, clocks | `cat /proc/cpuinfo` then `ls /sys/devices/system/cpu/` and `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq 2>/dev/null` | `CPU implementer`/`CPU part` decode the core; the cpufreq file gives a real clock in kHz | No cpufreq directory means the clock is fixed or managed elsewhere |
| 6 | RAM, total and actually available | `cat /proc/meminfo` (or `free -k`) | `MemTotal` and `MemAvailable`, both in kB | — |
| 7 | Storage devices and sizes | `cat /proc/partitions` | Device names with block counts; 512-byte blocks unless stated | — |
| 8 | What is mounted, from where, read-only or not | `cat /proc/mounts` | Every live mount with its type and options | — |
| 9 | Free space per filesystem | `df -k` (or read `/proc/mounts` and `stat -f` if `df` is missing) | `1K-blocks`, `Used`, `Available` per mount | BusyBox `df -k` is fine |
| 10 | Kernel modules: built-in versus loaded | `sed -n '1,40p' /lib/modules/$(uname -r)/modules.builtin 2>/dev/null; sed -n '1,40p' /proc/modules 2>/dev/null` | A built-in list and a loaded list | Missing module tree means everything needed is built in, which is common on TV firmware |
| 11 | Kernel configuration, if it was shipped | `zcat /proc/config.gz 2>/dev/null` | `CONFIG_` lines, especially `CONFIG_ARM64`, `CONFIG_PREEMPT`, `CONFIG_MODULES` | Most vendor kernels do not ship it; absence is expected, not a defeat |
| 12 | Boot chain as the kernel saw it | `dmesg` (only if `dmesg` is permitted; read the first screenful) | Early lines naming the bootloader, memory layout and SoC revision | `dmesg: not permitted` is a finding about hardening, worth recording verbatim |
| 13 | Where the code is actually running from | `sed -n '/ \/ /p;/\/system/p;/\/vendor/p' /proc/self/mountinfo` | The root filesystem's backing device and whether it is read-only | — |
| 14 | Interrupts and timers, for later performance work | `sed -n '1,20p' /proc/interrupts; sed -n '1,5p' /proc/timer_list 2>/dev/null` | Peripheral names matching the drivers actually present | `timer_list` needs privileges on many kernels; skip it |
| 15 | Only now: the probe | Run `probe` (see [probe](../probe/README.md)) and compare its output with steps 1–14 | Agreement between the two, or a specific disagreement | If the probe cannot run, the architecture guess in step 2 was wrong; that is the answer |

## What this produces

Steps 1–14 answer every Goal A unknown that is currently listed as blocked: kernel release and build, architecture and word size, libc family, CPU identity and clock, RAM total and available, storage devices and sizes, mount layout, and the boot arguments. Step 12 additionally separates a bootloader that signs from one that does not, from the kernel's own point of view.

Nothing in this list modifies the device, so a session that stops after step 3 has still produced permanent value.

## Deliberately excluded

| Tempting step | Why it is not here |
|---|---|
| Reading NAND/eMMC directly (`dd`, `/dev/mtd*`) | A write-adjacent operation on a device that still has to boot; also forbidden by the project rules |
| `mount -o rw,remount /` | Modifies the running system and can fail into an unusable state |
| Loading a module, or `insmod` of anything built here | Changes the kernel; not a measurement |
| Writing a file to prove writability | Answers nothing Goal A asks, and risks filling the rootfs |
| Connecting the `DEBUG` header | Electrical properties unverified; still unauthorized (AGENTS.md) |
| Anything from the update container | No decryption, no flashing, no downgrade |
