#!/bin/sh
# Build the execution probe for each target that matters.
# Run from the repository root: sh probe/build.sh
#
# Why several targets: the platform's architecture, word size and C library are
# all still unknown (H-004, H-012). Only the musl builds are genuinely static
# and therefore shippable; see the note on glibc below, which an independent
# build established the hard way (E-058).
#
# Nothing here is executed against the TV. This script only compiles.
set -eu

SRC="probe/probe.c"
OUT_DIR="probe/out"
# -s is required: without it the ARM binaries carry debug info and are ~1.2 MB
# instead of ~70 KB (E-058, E-060).
CFLAGS="-O2 -s -std=c99 -D_POSIX_C_SOURCE=200809L -Wall -Wextra"
mkdir -p "$OUT_DIR"

# A binary that names an interpreter cannot run without that libc on the device.
# Detect it rather than trusting the -static flag, which zig cc ignores for glibc.
inspect_output() {
    out="$1"; target="$2"; ccname="$3"
    static_verdict="unknown"
    interp="none"
    if command -v readelf >/dev/null 2>&1; then
        if readelf -l "$out" 2>/dev/null | grep -q 'INTERP'; then
            static_verdict="no"
            interp="$(readelf -l "$out" 2>/dev/null | grep 'INTERP' | sed -n 's/.*\[\(.*\)\]/\1/p')"
            mv "$out" "$out.dynamic"
            out="$out.dynamic"
            printf '  WARNING: not static (interpreter %s) -> %s\n' "$interp" "$out"
        else
            static_verdict="yes"
        fi
    fi
    {
        printf 'target=%s\n' "$target"
        printf 'compiler=%s\n' "$ccname"
        printf 'compiler_version=%s\n' "$("$ccname" --version 2>&1 | head -n 1)"
        printf 'built_utc=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
        printf 'source_sha256=%s\n' "$(sha256sum "$SRC" | cut -d' ' -f1)"
        printf 'binary_sha256=%s\n' "$(sha256sum "$out" | cut -d' ' -f1)"
        printf 'static=%s\n' "$static_verdict"
        printf 'interpreter=%s\n' "$interp"
        printf 'file=%s\n' "$(file -b "$out")"
    } > "$out.txt"
}

build_with() {
    ccname="$1"; target="$2"; out="$3"; shift 3
    if ! command -v "$ccname" >/dev/null 2>&1; then
        printf 'SKIP %-26s compiler not installed (%s)\n' "$target" "$ccname"
        return 0
    fi
    printf 'BUILD %-25s %s\n' "$target" "$ccname"
    # shellcheck disable=SC2086
    "$ccname" "$@" $CFLAGS -o "$out" "$SRC"
    command -v strip >/dev/null 2>&1 && strip "$out" 2>/dev/null || true
    inspect_output "$out" "$target" "$ccname"
}

# zig needs no cross toolchain installed and is the route with a recorded build.
if command -v zig >/dev/null 2>&1; then
    build_with zig aarch64-musl-static "$OUT_DIR/probe-aarch64-musl" \
        cc -target aarch64-linux-musl -static
    build_with zig armv7-musl-static "$OUT_DIR/probe-armv7-musl" \
        cc -target arm-linux-musleabihf -static
else
    printf 'SKIP %-26s zig not installed\n' aarch64-musl-static
fi

# Cross toolchains, if the host has them. musl targets can be static.
build_with aarch64-linux-musl-gcc aarch64-musl-static "$OUT_DIR/probe-aarch64-musl-gcc" -static
build_with arm-linux-musleabihf-gcc armv7-musl-static "$OUT_DIR/probe-armv7-musl-gcc" -static

# glibc targets: cross gcc honours -static here, but zig cc does not (E-058), so
# every output is inspected and any dynamic result is renamed and flagged.
build_with aarch64-linux-gnu-gcc aarch64-glibc "$OUT_DIR/probe-aarch64-glibc" -static
build_with arm-linux-gnueabihf-gcc armv7-glibc "$OUT_DIR/probe-armv7-glibc" -static

printf '\nOutputs and provenance records:\n'
ls -1 "$OUT_DIR" 2>/dev/null || true
printf '\nShip only files whose provenance says static=yes. A .dynamic file needs a\n'
printf 'loader that this television is not known to have.\n'
printf '\nIf every target reported SKIP, no compiler is installed on this host.\n'
printf 'Toolchain options, in order of preference, all zero-cost:\n'
printf '  1. zig from https://ziglang.org/download - single archive, no install, proven here\n'
printf '  2. Debian/Ubuntu: apt install gcc-aarch64-linux-gnu musl-tools\n'
printf '  3. https://musl.cc (aarch64-linux-musl-cross.tgz) - extract, add bin/ to PATH\n'
