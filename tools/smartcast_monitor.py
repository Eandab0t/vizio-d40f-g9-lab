#!/usr/bin/env python3
"""Read-only SmartCast monitor for a single explicitly configured target.

No scanning, no pairing, no settings writes, no exploit testing.
Only fetches known read-only metadata endpoints when --fetch is used.
"""
from __future__ import annotations

import argparse
import json
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

DEVICEINFO_PATH = "/state/device/deviceinfo"
EUREKA_PATH = "/setup/eureka_info"

DEVICEINFO_ALLOW = {
    "MODEL_NAME",
    "CAST_NAME",
    "YEAR",
    "CHIPSET_MODEL",
    "SCPL_VERSION",
    "SYSTEM_VERSION",
    "CAST_BUILD",
    "CAST_VERSION",
    "RELEASE_VERSION",
}
EUREKA_ALLOW = {
    "name",  # device display name can be personal; caller may redact via --redact-name
    "build_version",
    "cast_build_revision",
    "uptime",
    "locale",
    "time_zone",
    "current_app",
    "setup_state",
    "setup_state_detail",
    "is_enrolled_to_fdp",
}


class MonitorError(ValueError):
    pass


def _is_http_url(url: str) -> bool:
    return url.startswith("http://") or url.startswith("https://")


def _reject_redirect(url: str, timeout: float, context: ssl.SSLContext | None = None) -> bytes:
    req = urllib.request.Request(url, method="GET", headers={"Accept": "application/json"})

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
            raise MonitorError(f"redirect rejected: {code} -> {newurl}")

    handlers = [NoRedirect()]
    if context is not None:
        handlers.append(urllib.request.HTTPSHandler(context=context))
    opener = urllib.request.build_opener(*handlers)
    with opener.open(req, timeout=timeout) as resp:
        ctype = (resp.headers.get("Content-Type") or "").lower()
        # still read body; caller validates JSON
        return resp.read()


def fetch_json(url: str, *, timeout: float, insecure_tls: bool = False) -> dict[str, Any]:
    if not _is_http_url(url):
        raise MonitorError("unsupported URL scheme")
    ctx = None
    if url.startswith("https://"):
        ctx = ssl.create_default_context()
        if insecure_tls:
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
    raw = _reject_redirect(url, timeout=timeout, context=ctx)
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise MonitorError(f"invalid JSON: {exc.__class__.__name__}") from exc
    if not isinstance(data, dict):
        raise MonitorError("JSON root must be an object")
    return data


def pick_deviceinfo(data: dict[str, Any], *, redact_name: bool = True) -> dict[str, Any]:
    # Deviceinfo payload is nested (e.g. VALUE/ITEMS). Walk and pick allowlisted keys.
    out: dict[str, Any] = {}

    def walk(obj: Any) -> None:
        if isinstance(obj, dict):
            # Some deviceinfo shapes use NAME/VALUE pairs
            name = obj.get("NAME") or obj.get("name")
            value = obj.get("VALUE") if "VALUE" in obj else obj.get("value")
            if isinstance(name, str) and name in DEVICEINFO_ALLOW and name not in out:
                if isinstance(value, (str, int, float, bool)) or value is None:
                    out[name] = value
                elif isinstance(value, dict):
                    # flatten common nested value maps
                    for k, v in value.items():
                        if k in DEVICEINFO_ALLOW and isinstance(v, (str, int, float, bool, type(None))):
                            out.setdefault(k, v)
            for k, v in obj.items():
                if k in DEVICEINFO_ALLOW and isinstance(v, (str, int, float, bool, type(None))):
                    out.setdefault(k, v)
                walk(v)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)

    walk(data)
    # also handle flat shape
    for k, v in data.items():
        if k in DEVICEINFO_ALLOW and isinstance(v, (str, int, float, bool, type(None))):
            out.setdefault(k, v)
    return out


def pick_eureka(data: dict[str, Any], *, redact_name: bool = True) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k in EUREKA_ALLOW:
        if k not in data:
            continue
        v = data[k]
        if k == "name" and redact_name:
            out[k] = "<redacted>"
            continue
        if isinstance(v, (str, int, float, bool)) or v is None:
            out[k] = v
    detail = data.get("detail")
    if isinstance(detail, dict):
        # eureka_info sometimes nests fields under detail
        for k in EUREKA_ALLOW:
            if k in out or k not in detail:
                continue
            v = detail[k]
            if k == "name" and redact_name:
                out[k] = "<redacted>"
                continue
            if isinstance(v, (str, int, float, bool)) or v is None:
                out[k] = v
    return out


def compare_versions(observed: dict[str, Any], baseline: dict[str, Any]) -> dict[str, Any]:
    keys = ["SYSTEM_VERSION", "CAST_NAME", "SCPL_VERSION", "CAST_BUILD", "CAST_VERSION", "build_version", "cast_build_revision"]
    diff: dict[str, Any] = {}
    for k in keys:
        o = observed.get(k)
        b = baseline.get(k)
        if o is None and b is None:
            continue
        if o != b:
            diff[k] = {"baseline": b, "observed": o}
    return diff


def build_report(*, deviceinfo: dict[str, Any] | None, eureka: dict[str, Any] | None, baseline: dict[str, Any] | None = None, redact_name: bool = True) -> dict[str, Any]:
    report: dict[str, Any] = {"schema": "eanhost-tv.smartcast-monitor/v1"}
    if deviceinfo is not None:
        report["deviceinfo"] = pick_deviceinfo(deviceinfo, redact_name=redact_name)
    if eureka is not None:
        report["eureka"] = pick_eureka(eureka, redact_name=redact_name)
    observed_flat: dict[str, Any] = {}
    observed_flat.update(report.get("deviceinfo", {}))
    observed_flat.update(report.get("eureka", {}))
    if baseline:
        report["baseline_diff"] = compare_versions(observed_flat, baseline)
    return report


def fetch_target(host: str, *, timeout: float, insecure_tls: bool = False, redact_name: bool = True, baseline: dict[str, Any] | None = None) -> dict[str, Any]:
    # host must be explicit; no discovery.
    if not host or "/" in host or " " in host:
        raise MonitorError("host must be an explicit hostname/IP with no path")
    base_https = f"https://{host}:7345{DEVICEINFO_PATH}"
    base_http = f"http://{host}:8008{EUREKA_PATH}"
    result: dict[str, Any] = {"schema": "eanhost-tv.smartcast-monitor/v1", "target": {"host_redacted": True}}
    t0 = time.monotonic()
    try:
        di = fetch_json(base_https, timeout=timeout, insecure_tls=insecure_tls)
        result["deviceinfo_ms"] = round((time.monotonic() - t0) * 1000, 2)
        result["deviceinfo"] = pick_deviceinfo(di, redact_name=redact_name)
    except Exception as exc:  # noqa: BLE001
        result["deviceinfo_error"] = exc.__class__.__name__
        result["deviceinfo_ms"] = round((time.monotonic() - t0) * 1000, 2)
    t1 = time.monotonic()
    try:
        eu = fetch_json(base_http, timeout=timeout, insecure_tls=False)
        result["eureka_ms"] = round((time.monotonic() - t1) * 1000, 2)
        result["eureka"] = pick_eureka(eu, redact_name=redact_name)
    except Exception as exc:  # noqa: BLE001
        result["eureka_error"] = exc.__class__.__name__
        result["eureka_ms"] = round((time.monotonic() - t1) * 1000, 2)
    observed_flat = {}
    observed_flat.update(result.get("deviceinfo", {}))
    observed_flat.update(result.get("eureka", {}))
    if baseline:
        result["baseline_diff"] = compare_versions(observed_flat, baseline)
    return result


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--host", help="Explicit single target host/IP (no scan). Required with --fetch.")
    p.add_argument("--fetch", action="store_true", help="Perform read-only GETs to known endpoints.")
    p.add_argument("--timeout", type=float, default=5.0)
    p.add_argument("--insecure-tls", action="store_true", help="Disable TLS cert verification (for device self-signed cert).")
    p.add_argument("--redact-name", action="store_true", default=True)
    p.add_argument("--no-redact-name", dest="redact_name", action="store_false")
    p.add_argument("--baseline-json", type=Path, help="JSON file with baseline version fields.")
    p.add_argument("--deviceinfo-json", type=Path, help="Offline: parse a saved deviceinfo JSON file.")
    p.add_argument("--eureka-json", type=Path, help="Offline: parse a saved eureka JSON file.")
    args = p.parse_args()

    baseline = None
    if args.baseline_json:
        baseline = json.loads(args.baseline_json.read_text(encoding="utf-8"))
        if not isinstance(baseline, dict):
            p.exit(2, "baseline JSON must be an object\n")

    if args.fetch:
        if not args.host:
            p.exit(2, "--host is required with --fetch\n")
        print(json.dumps(fetch_target(args.host, timeout=args.timeout, insecure_tls=args.insecure_tls, redact_name=args.redact_name, baseline=baseline), indent=2, ensure_ascii=True))
        return

    if args.deviceinfo_json or args.eureka_json:
        di = json.loads(args.deviceinfo_json.read_text(encoding="utf-8")) if args.deviceinfo_json else None
        eu = json.loads(args.eureka_json.read_text(encoding="utf-8")) if args.eureka_json else None
        for name, obj in (("deviceinfo", di), ("eureka", eu)):
            if obj is not None and not isinstance(obj, dict):
                p.exit(2, f"{name} JSON must be an object\n")
        print(json.dumps(build_report(deviceinfo=di, eureka=eu, baseline=baseline, redact_name=args.redact_name), indent=2, ensure_ascii=True))
        return

    p.exit(2, "choose --fetch or --deviceinfo-json/--eureka-json\n")


if __name__ == "__main__":
    main()
