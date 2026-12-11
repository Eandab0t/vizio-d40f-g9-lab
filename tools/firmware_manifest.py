#!/usr/bin/env python3
"""Read-only ZIP inventory. No extraction, firmware execution or network access."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, BadZipFile


def manifest(path):
    path = Path(path)
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    with ZipFile(path, "r") as archive:
        members = [
            {"name": member.filename, "size_bytes": member.file_size,
             "compressed_bytes": member.compress_size, "directory": member.is_dir()}
            for member in archive.infolist()
        ]
    return {"size_bytes": path.stat().st_size, "sha256": digest.hexdigest(),
            "members": members}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(manifest(args.archive), indent=2, ensure_ascii=True))
    # NotImplementedError covers a damaged or unsupported "version needed to
    # extract" field, which zipfile raises instead of BadZipFile.
    except (OSError, BadZipFile, NotImplementedError) as exc:
        parser.exit(1, "Cannot read archive: " + type(exc).__name__ + "\n")


if __name__ == "__main__":
    main()
