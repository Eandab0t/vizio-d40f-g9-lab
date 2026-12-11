#!/usr/bin/env python3
"""Bounded header/entropy probe for a ZIP member. No extraction to disk, no network."""
from collections import Counter

import argparse
import hashlib
import json
import math
from pathlib import Path
from zipfile import ZipFile, BadZipFile

MAX_SAMPLE_BYTES = 64 * 1024 * 1024


def sample_entropy(data: bytes) -> float:
    total = len(data)
    if not total:
        return 0.0
    counts = Counter(data)
    ent = 0.0
    for b in range(256):
        c = counts.get(b, 0)
        if c:
            p = c / total
            ent -= p * math.log2(p)
    return ent


def probe(archive: Path, member_name: str, sample_bytes: int) -> dict:
    if sample_bytes <= 0 or sample_bytes > MAX_SAMPLE_BYTES:
        raise ValueError(f"sample_bytes must be 1..{MAX_SAMPLE_BYTES}")
    with ZipFile(archive, "r") as zf:
        info = zf.getinfo(member_name)
        with zf.open(info, "r") as fh:
            sample = fh.read(sample_bytes)
    return {
        "member": member_name,
        "declared_size_bytes": info.file_size,
        "sample_bytes": len(sample),
        "sha256_sample": hashlib.sha256(sample).hexdigest(),
        "header_hex": sample[:64].hex(" "),
        "header_ascii": "".join(chr(b) if 32 <= b <= 126 else "." for b in sample[:64]),
        "entropy_bits_per_byte": round(sample_entropy(sample), 6),
        "max_entropy_bits_per_byte": 8.0,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive", type=Path)
    p.add_argument("--member", required=True)
    p.add_argument("--sample-bytes", type=int, default=1024 * 1024)
    args = p.parse_args()
    if args.sample_bytes <= 0:
        p.exit(2, "--sample-bytes must be positive\n")
    try:
        print(json.dumps(probe(args.archive, args.member, args.sample_bytes), indent=2, ensure_ascii=True))
    except ValueError as exc:
        p.exit(2, "Invalid sample size: " + str(exc) + "\n")
    except (OSError, BadZipFile, KeyError) as exc:
        p.exit(1, "Cannot read member: " + type(exc).__name__ + "\n")


if __name__ == "__main__":
    main()
