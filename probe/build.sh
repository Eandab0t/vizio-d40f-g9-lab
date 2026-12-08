#!/bin/sh
# Build the execution probe as a static binary for each target that matters.
# Run from the repository root: sh probe/build.sh
#
# Why several targets: the platform's architecture, word size and C library are
# all still unknown (H-004, H-012). A static musl binary is the safest single
# artefact because it needs no dynamic loader and no libc on the device, but if
# the kernel is 32-bit ARM then no AArch64 binary can run at all, so both word
# sizes are produced and every output is labelled by what it was built for.
#
# Nothing here is executed against the TV. This script only compiles.
set -eu

SRC="probe/probe.c"
OUT_DIR="probe/out"
mkdir -p "$OUT_DIR"

build_one() {
    cc="$1"; target="$2"; out="$3"
    if ! command -v "$cc" >/dev/null 2>&1; then
        printf 'SKIP %-26s compiler not installed (%s)\n' "$target" "$cc"
        return 0
    fi
    printf 'BUILD %-25s %s\n' "$target" "$cc"
    "$cc" -O2 -std=c99 -static -s -o "$out" "$SRC"
    # Provenance: recorded next to the binary, quoted into the evidence ledger
    # when a build actually happens. Never committed with the binary itself.
    {
        printf 'target=%s\n' "$target"
        printf 'compiler=%s\n' "$cc"
        printf 'compiler_version=%s\n' "$("$cc" --version 2>&1 | head -n 1)"
        printf 'built_utc=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
        printf 'source_sha256=%s\n' "$(sha256sum "$SRC" | cut -d' ' -f1)"
        printf 'binary_sha256=%s\n' "$(sha256sum "$out" | cut -d' ' -f1)"
        printf 'file=%s\n' "$(file -b "$out")"
        if command -v readelf >/dev/null 2>&1; then
            printf 'elf_header=%s\n' "$(readelf -h "$out" | grep -E 'Class|Machine|Type' | tr -s ' ' | tr '\n' ';')"
            printf 'needed=%s\n' "$(readelf -d "$out" 2>/dev/null | grep -c NEEDED || true)"
        fi
    } > "$out.txt"
}

# Static musl AArch64: no dynamic loader, no libc on the device. Preferred.
build_one aarch64-linux-musl-gcc aarch64-musl-static "$OUT_DIR/probe-aarch64-musl"
# Static glibc AArch64: same source, different libc, for the case where a
# static musl binary is rejected for a reason we have not seen yet.
build_one aarch64-linux-gnu-gcc  aarch64-glibc-static "$OUT_DIR/probe-aarch64-glibc"
# 32-bit ARM, in case the kernel is armv7: an aarch64 binary cannot run there.
build_one arm-linux-musleabihf-gcc armv7-musl-static "$OUT_DIR/probe-armv7-musl"
build_one arm-linux-gnueabihf-gcc  armv7-glibc-static "$OUT_DIR/probe-armv7-glibc"

# zig is a single-binary fallback that needs no cross toolchain installed.
if command -v zig >/dev/null 2>&1; then
    printf 'BUILD %-25s zig cc\n' "aarch64-musl-static(zig)"
    zig cc -target aarch64-linux-musl -O2 -static -s -o "$OUT_DIR/probe-aarch64-zig" "$SRC"
    file -b "$OUT_DIR/probe-aarch64-zig" > "$OUT_DIR/probe-aarch64-zig.txt"
else
    printf 'SKIP %-26s zig not installed\n' "aarch64-musl-static(zig)"
fi

printf '\nBuild outputs and provenance records:\n'
ls -1 "$OUT_DIR" 2>/dev/null || true
printf '\nIf every target reported SKIP, no compiler is installed on this host.\n'
printf 'Toolchain options, in order of preference, all zero-cost:\n'
printf '  1. Debian/Ubuntu: apt install gcc-aarch64-linux-gnu musl-tools\n'
printf '  2. Alpine: apk add musl-dev aarch64-linux-gnu-gcc\n'
printf '  3. https://musl.cc (aarch64-linux-musl-cross.tgz) - extract, add bin/ to PATH\n'
printf '  4. zig from https://ziglang.org/download (single archive, no install)\n'
