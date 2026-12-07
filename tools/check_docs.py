#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "STATUS.md", "AGENTS.md", "SECURITY.md",
    "docs/hardware-identification.md", "docs/compatibility-matrix.md",
    "docs/firmware-analysis.md", "docs/smartcast-network.md",
    "docs/usb-research.md", "docs/prior-art.md",
    "docs/evidence-log.md", "docs/research-plan.md",
]
LINK_RE = re.compile(r"!??\[[^\]]*\]\(([^)]+)\)")
MAC_RE = re.compile(r"(?i)\b(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}\b")
UUID_RE = re.compile(r"(?i)\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
PRIVATE_IP_RE = re.compile(r"\b(?:192\.168\.(?:\d{1,3}\.)\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.(?:\d{1,3}\.)\d{1,3})\b")

def markdown_files():
    return sorted(ROOT.rglob("*.md"))

def link_errors():
    errors = []
    for md in markdown_files():
        for raw in LINK_RE.findall(md.read_text(encoding="utf-8")):
            target = raw.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "data:")):
                continue
            target = target.strip("<>")
            if not (md.parent / target).resolve().exists():
                errors.append(f"{md.relative_to(ROOT)}: missing local link {target}")
    return errors

def privacy_errors():
    errors = []
    for md in markdown_files():
        text = md.read_text(encoding="utf-8")
        for label, pattern in (("MAC-like identifier", MAC_RE), ("UUID-like identifier", UUID_RE), ("private IPv4", PRIVATE_IP_RE)):
            if pattern.search(text):
                errors.append(f"{md.relative_to(ROOT)}: possible {label}")
    return errors

def main():
    errors = [f"missing required file: {p}" for p in REQUIRED if not (ROOT / p).is_file()]
    errors += link_errors() + privacy_errors()
    if errors:
        print("FAILED:")
        print("\n".join(f"- {e}" for e in errors))
        return 1
    print(f"Passed: {len(markdown_files())} Markdown files checked; no TV/network access performed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
