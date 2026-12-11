#!/usr/bin/env python3
"""Offline checks of tracked public research files, not private working data."""
from pathlib import Path
import ipaddress
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md", "STATUS.md", "AGENTS.md", "SECURITY.md", "CONTRIBUTING.md",
    "docs/hardware-identification.md", "docs/compatibility-matrix.md",
    "docs/firmware-analysis.md", "docs/smartcast-network.md",
    "docs/usb-research.md", "docs/prior-art.md", "docs/evidence-log.md",
    "docs/research-plan.md", "docs/methodology.md", "docs/data-management.md",
    "docs/test-catalog.md", "experiments/TEMPLATE.md",
    "experiments/2026-12-07-baseline.md",
]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
MAC_RE = re.compile(r"(?i)\b(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}\b")
UUID_RE = re.compile(r"(?i)\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
IP_RE = re.compile(r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])")
WINDOWS_PATH = re.compile(r"(?i)\b[A-Z]:[\\/][^\s]")
HOME_PATH = re.compile(r"/(?:Users|home)/[^/\s]+/")
PRIVATE_NETWORKS = tuple(ipaddress.ip_network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16"))
PRIVATE_DIRS = {"local-only", "private", "notes-private", "raw", "firmware", "captures", "logs", "secrets", "vendor-blobs", "flash-dumps"}
FORBIDDEN_SUFFIXES = {".utv", ".bin", ".img", ".rom", ".dump", ".raw", ".flash", ".emmc", ".zip", ".7z", ".pcap", ".pcapng", ".pem", ".key", ".p12", ".pfx", ".jsonl", ".sqlite", ".db", ".log"}
TEXT_SCAN_SUFFIXES = {".md", ".txt", ".csv", ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".py", ".ps1", ".sh", ".js", ".ts"}
# A cited firmware version happens to start with a valid private IPv4.
VERSION_LITERAL = "10.0.31.4-2"
# Narrowly scoped synthetic fixtures used by offline tests (not real device identifiers).
SYNTHETIC_LITERALS = {
    "AA:BB:CC:DD:EE:FF",
    "02:00:00:00:00:01",
    "00000000-0000-4000-8000-000000000000",
    "SECRET_SERIAL",
    "secret-udn",
    "Living Room TV",
    "10.42.0.8",
    "172.20.1.3",
    "192.168.42.7",
    "D:/example/project",
    "/home/example/project",
}
# Scanner definition contains pattern literals; exempt only this file.
PRIVACY_SCAN_EXEMPT = {"tools/check_docs.py"}


def tracked_files():
    raw = subprocess.check_output(["git", "ls-files", "-z", "--cached"], cwd=ROOT)
    return sorted({ROOT / name for name in raw.decode("utf-8").split("\0") if name})


def markdown_files():
    return [p for p in tracked_files() if p.suffix.lower() == ".md" and p.is_file()]


def read_text(path: Path) -> str | None:
    """Decode a tracked file; return None when it is not valid UTF-8."""
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return None


def link_errors():
    errors = []
    for md in markdown_files():
        text = read_text(md)
        if text is None:
            errors.append(f"{md.relative_to(ROOT)}: not valid UTF-8; links not checked")
            continue
        for raw in LINK_RE.findall(text):
            target = raw.strip().split("#", 1)[0].strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "data:")):
                continue
            if not (md.parent / target).resolve().exists():
                errors.append(f"{md.relative_to(ROOT)}: missing local link {target}")
    return errors


def privacy_findings(text, *, path: Path | None = None):
    findings = []
    # Narrowly scoped synthetic fixture allowance: only for test fixtures/data fixtures.
    rel = path.relative_to(ROOT).as_posix() if path is not None else ""
    if rel in PRIVACY_SCAN_EXEMPT:
        return []
    allow_synthetic = rel.startswith("tests/") or rel.startswith("data/public/")
    checked = text.replace(VERSION_LITERAL, "[public firmware version]")
    if allow_synthetic:
        for lit in SYNTHETIC_LITERALS:
            checked = checked.replace(lit, "[synthetic-fixture]")
    for label, pattern in (("MAC-like identifier", MAC_RE), ("UUID-like identifier", UUID_RE),
                           ("absolute Windows path", WINDOWS_PATH), ("personal home path", HOME_PATH)):
        if pattern.search(checked):
            findings.append(label)
    for match in IP_RE.finditer(checked):
        try:
            address = ipaddress.ip_address(match.group())
        except ValueError:
            continue
        if any(address in network for network in PRIVATE_NETWORKS):
            findings.append("private IPv4")
            break
    return findings


def privacy_errors():
    errors = []
    for path in tracked_files():
        rel = path.relative_to(ROOT)
        if PRIVATE_DIRS.intersection(rel.parts[:-1]) or path.suffix.lower() in FORBIDDEN_SUFFIXES or path.name == ".env" or path.name.startswith(".env."):
            errors.append(f"{rel}: forbidden tracked path")
        if path.is_file() and (path.suffix.lower() in TEXT_SCAN_SUFFIXES):
            text = read_text(path)
            if text is None:
                errors.append(f"{rel}: not valid UTF-8; identifiers not scanned")
                continue
            for label in privacy_findings(text, path=path):
                errors.append(f"{rel}: possible {label}")
    return errors


def main():
    errors = [f"missing required file: {p}" for p in REQUIRED if not (ROOT / p).is_file()]
    errors += link_errors() + privacy_errors()
    if errors:
        print("FAILED:")
        print("\n".join(f"- {e}" for e in errors))
        return 1
    print(f"Passed: {len(markdown_files())} tracked Markdown files checked; no TV/network access performed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
