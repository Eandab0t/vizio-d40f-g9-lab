#!/usr/bin/env python3
"""Read-only SmartCast metadata monitor for a single explicitly configured target.

Offline mode parses saved JSON fixtures. Live mode fetches only known read-only
endpoints (deviceinfo/eureka) with bounded timeout/size, no redirects, no proxy,
no pairing, no settings writes, and no exploit testing.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

DEVICEINFO_PATH = "/state/device/deviceinfo"
EUREKA_PATH = "/setup/eureka_info"
MAX_BYTES = 256 * 1024
MIN_BYTES = 1024
MAX_BYTES_CEILING = 5 * 1024 * 1024
MAX_SAMPLES = 20
MAX_INTERVAL_S = 60.0
MIN_TIMEOUT_S = 0.1
MAX_TIMEOUT_S = 60.0
HOST_RE = re.compile(r"^(?:localhost|[A-Za-z0-9](?:[A-Za-z0-9.-]{0,253}[A-Za-z0-9])?|\d{1,3}(?:\.\d{1,3}){3})$")

# Allowlisted public fields (non-identifying technical metadata only).
DEVICEINFO_ALLOW = {
    "MODEL_NAME",
    "CAST_NAME",
    "CHIPSET_MODEL",
    "SCPL_VERSION",
    "SYSTEM_VERSION",
    "CAST_BUILD",
    "CAST_VERSION",
    "RELEASE_VERSION",
    "YEAR",
}

# CAST_NAME should be a technical platform/build identifier, not a personalized label.
CAST_NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._+-]{2,127}$")
EUREKA_ALLOW = {
    "build_version",
    "cast_build_revision",
    "uptime",
    "setup_state",
    "is_enrolled_to_fdp",
}


class MonitorError(ValueError):
    pass


def normalize_host(host: str) -> str:
    host = (host or "").strip()
    if not host or not HOST_RE.match(host):
        raise MonitorError("invalid host")
    labels = host.split(".")
    if len(labels) == 4 and all(label.isdigit() for label in labels):
        # Only all-numeric four-label names are treated as IPv4; other dotted
        # names validate as hostnames instead of raising a bare ValueError.
        if any(int(label) > 255 or str(int(label)) != label for label in labels):
            raise MonitorError("invalid host")
    return host


def sanitize_value(value: Any, *, max_len: int = 256) -> Any:
    if isinstance(value, bool) or value is None:
        return value
    if isinstance(value, int):
        if -2**63 <= value <= 2**63 - 1:
            return value
        return None
    if isinstance(value, float):
        if math.isfinite(value):
            return value
        return None
    if isinstance(value, str):
        cleaned = "".join(ch for ch in value if ch == "\t" or ch == " " or (ord(ch) >= 32 and ch != "\x7f"))
        cleaned = cleaned.strip()
        if len(cleaned) > max_len:
            cleaned = cleaned[:max_len]
        return cleaned
    return None


def is_valid_cast_name(value: Any) -> bool:
    if not isinstance(value, str) or not CAST_NAME_RE.match(value):
        return False
    separators = sum(1 for ch in value if ch in ".-_")
    digits = sum(1 for ch in value if ch.isdigit())
    return separators >= 2 and digits >= 4


def _is_http_url(url: str) -> bool:
    return url.startswith("http://") or url.startswith("https://")


def validate_timeout(timeout: float) -> float:
    if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or not (MIN_TIMEOUT_S <= timeout <= MAX_TIMEOUT_S):
        raise MonitorError(f"timeout must be {MIN_TIMEOUT_S}..{MAX_TIMEOUT_S} seconds")
    return float(timeout)


def fetch_json(url: str, *, timeout: float, insecure_tls: bool = False, max_bytes: int | None = None) -> dict[str, Any]:
    if not _is_http_url(url):
        raise MonitorError("unsupported URL scheme")
    timeout = validate_timeout(timeout)
    if max_bytes is None:
        # Resolve at call time so a caller/CLI update of MAX_BYTES takes effect.
        max_bytes = MAX_BYTES
    if max_bytes < MIN_BYTES or max_bytes > MAX_BYTES_CEILING:
        raise MonitorError("max_bytes out of range")
    ctx = None
    if url.startswith("https://"):
        ctx = ssl.create_default_context()
        if insecure_tls:
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(url, method="GET", headers={"Accept": "application/json"})

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
            raise MonitorError(f"redirect rejected: {code}")

    handlers: list[Any] = [NoRedirect(), urllib.request.ProxyHandler({})]
    if ctx is not None:
        handlers.append(urllib.request.HTTPSHandler(context=ctx))
    opener = urllib.request.build_opener(*handlers)
    with opener.open(req, timeout=timeout) as resp:
        raw = resp.read(max_bytes + 1)
    if len(raw) > max_bytes:
        raise MonitorError("response too large")
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise MonitorError(f"invalid JSON: {exc.__class__.__name__}") from exc
    if not isinstance(data, dict):
        raise MonitorError("JSON root must be an object")
    return data


def pick_deviceinfo(data: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}

    def set_allowed(name: Any, value: Any) -> None:
        if not isinstance(name, str) or name not in DEVICEINFO_ALLOW or name in out:
            return
        if isinstance(value, dict):
            for k, v in value.items():
                if k in DEVICEINFO_ALLOW and k not in out:
                    sv = sanitize_value(v)
                    if k == "CAST_NAME" and not is_valid_cast_name(sv):
                        continue
                    if sv is not None or isinstance(v, (bool, type(None))):
                        out[k] = sv
            return
        sv = sanitize_value(value)
        if name == "CAST_NAME" and not is_valid_cast_name(sv):
            return
        if sv is not None or isinstance(value, (bool, type(None))):
            out[name] = sv

    def walk(obj: Any) -> None:
        if isinstance(obj, dict):
            name = obj.get("NAME") or obj.get("name")
            value = obj.get("VALUE") if "VALUE" in obj else obj.get("value")
            if isinstance(name, str):
                set_allowed(name, value)
            for k, v in obj.items():
                set_allowed(k, v)
                walk(v)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)

    walk(data)
    return out


def pick_eureka(data: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {}

    def take(src: dict[str, Any]) -> None:
        for k in EUREKA_ALLOW:
            if k in out or k not in src:
                continue
            sv = sanitize_value(src[k])
            if sv is not None or isinstance(src[k], (bool, type(None))):
                out[k] = sv

    take(data)
    detail = data.get("detail")
    if isinstance(detail, dict):
        take(detail)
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
            diff[k] = {"baseline": sanitize_value(b), "observed": sanitize_value(o)}
    return diff


def _missing_fields(extracted: dict[str, Any], allow: set[str]) -> list[str]:
    return sorted(k for k in allow if k not in extracted)


def build_report(*, deviceinfo: dict[str, Any] | None, eureka: dict[str, Any] | None, baseline: dict[str, Any] | None = None) -> dict[str, Any]:
    report: dict[str, Any] = {"schema": "research.smartcast-monitor/v2", "mode": "offline"}
    if deviceinfo is not None:
        di = pick_deviceinfo(deviceinfo)
        report["deviceinfo"] = {"status": "ok", "fields": di, "missing_fields": _missing_fields(di, DEVICEINFO_ALLOW)}
    if eureka is not None:
        eu = pick_eureka(eureka)
        report["eureka"] = {"status": "ok", "fields": eu, "missing_fields": _missing_fields(eu, EUREKA_ALLOW)}
    observed_flat: dict[str, Any] = {}
    if "deviceinfo" in report:
        observed_flat.update(report["deviceinfo"]["fields"])
    if "eureka" in report:
        observed_flat.update(report["eureka"]["fields"])
    if baseline:
        report["baseline_diff"] = compare_versions(observed_flat, baseline)
    return report


def _fetch_one(url: str, *, timeout: float, insecure_tls: bool) -> tuple[dict[str, Any] | None, float, str | None]:
    t0 = time.monotonic()
    try:
        data = fetch_json(url, timeout=timeout, insecure_tls=insecure_tls)
        return data, round((time.monotonic() - t0) * 1000, 2), None
    except Exception as exc:  # noqa: BLE001
        return None, round((time.monotonic() - t0) * 1000, 2), exc.__class__.__name__


def _endpoint_result(*, name: str, url: str, timeout: float, insecure_tls: bool, picker, allow: set[str]) -> dict[str, Any]:
    data, ms, err = _fetch_one(url, timeout=timeout, insecure_tls=insecure_tls)
    if err is not None:
        return {"status": "error", "error": err, "latency_ms": ms, "fields": {}, "missing_fields": sorted(allow)}
    fields = picker(data or {})
    return {"status": "ok", "error": None, "latency_ms": ms, "fields": fields, "missing_fields": _missing_fields(fields, allow)}


def _latency_stats(values: list[float]) -> dict[str, float] | None:
    if not values:
        return None
    ordered = sorted(values)
    mid = len(ordered) // 2
    median = ordered[mid] if len(ordered) % 2 == 1 else round((ordered[mid - 1] + ordered[mid]) / 2, 2)
    return {"min": ordered[0], "median": median, "max": ordered[-1]}


def summarize_samples(samples: list[dict[str, Any]], endpoint: str) -> dict[str, Any]:
    success_latencies: list[float] = []
    failure_durations: list[float] = []
    errors: dict[str, int] = {}
    for s in samples:
        ep = s.get(endpoint, {})
        ms = ep.get("latency_ms")
        if ep.get("status") == "ok":
            if isinstance(ms, (int, float)):
                success_latencies.append(float(ms))
        else:
            if isinstance(ms, (int, float)):
                failure_durations.append(float(ms))
            err = ep.get("error")
            if err:
                errors[err] = errors.get(err, 0) + 1
    ok = len(success_latencies)
    failed = sum(1 for s in samples if s.get(endpoint, {}).get("status") != "ok")
    return {
        "samples": len(samples),
        "success_count": ok,
        "failure_count": failed,
        "errors": errors,
        "success_latency_ms": _latency_stats(success_latencies),
        "failure_duration_ms": _latency_stats(failure_durations),
        "latency_ms": _latency_stats(success_latencies),  # compatibility alias (successful requests only)
    }


def fetch_target(host: str, *, timeout: float, insecure_tls: bool = False, baseline: dict[str, Any] | None = None) -> dict[str, Any]:
    host = normalize_host(host)
    timeout = validate_timeout(timeout)
    report: dict[str, Any] = {"schema": "research.smartcast-monitor/v2", "mode": "live-single", "target": {"host_configured": True}}
    report["deviceinfo"] = _endpoint_result(name="deviceinfo", url=f"https://{host}:7345{DEVICEINFO_PATH}", timeout=timeout, insecure_tls=insecure_tls, picker=pick_deviceinfo, allow=DEVICEINFO_ALLOW)
    report["eureka"] = _endpoint_result(name="eureka", url=f"http://{host}:8008{EUREKA_PATH}", timeout=timeout, insecure_tls=False, picker=pick_eureka, allow=EUREKA_ALLOW)
    observed_flat: dict[str, Any] = {}
    observed_flat.update(report["deviceinfo"].get("fields", {}))
    observed_flat.update(report["eureka"].get("fields", {}))
    if baseline:
        report["baseline_diff"] = compare_versions(observed_flat, baseline)
    return report


def sample_target(host: str, *, count: int, interval_s: float, timeout: float, insecure_tls: bool = False, baseline: dict[str, Any] | None = None) -> dict[str, Any]:
    host = normalize_host(host)
    if count < 1 or count > MAX_SAMPLES:
        raise MonitorError(f"sample count must be 1..{MAX_SAMPLES}")
    if interval_s < 0 or interval_s > MAX_INTERVAL_S:
        raise MonitorError(f"interval must be 0..{MAX_INTERVAL_S}")
    timeout = validate_timeout(timeout)
    samples: list[dict[str, Any]] = []
    for i in range(count):
        sample = fetch_target(host, timeout=timeout, insecure_tls=insecure_tls, baseline=None)
        sample["sample_index"] = i + 1
        samples.append(sample)
        if i < count - 1 and interval_s > 0:
            time.sleep(interval_s)
    summary: dict[str, Any] = {
        "schema": "research.smartcast-monitor/v2",
        "mode": "live-sample",
        "target": {"host_configured": True},
        "sample_count": count,
        "interval_s": interval_s,
        "deviceinfo_summary": summarize_samples(samples, "deviceinfo"),
        "eureka_summary": summarize_samples(samples, "eureka"),
        "samples": samples,
    }
    # baseline diff from last successful observed fields (if any)
    if baseline:
        observed_flat: dict[str, Any] = {}
        for s in samples:
            for ep in ("deviceinfo", "eureka"):
                if s.get(ep, {}).get("status") == "ok":
                    observed_flat.update(s[ep].get("fields", {}))
        summary["baseline_diff"] = compare_versions(observed_flat, baseline)
    return summary


def main() -> None:
    global MAX_BYTES
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--host", help="Explicit single target host/IP (no scan). Required with --fetch/--sample.")
    p.add_argument("--fetch", action="store_true", help="Perform one read-only fetch per known endpoint.")
    p.add_argument("--sample", type=int, help=f"Repeat fetch N times (1..{MAX_SAMPLES}) for latency/availability summary.")
    p.add_argument("--interval", type=float, default=1.0, help=f"Seconds between samples (0..{MAX_INTERVAL_S}).")
    p.add_argument("--timeout", type=float, default=5.0)
    p.add_argument("--max-bytes", type=int, default=MAX_BYTES, help="Max bytes per response (bounded).")
    p.add_argument("--insecure-tls", action="store_true", help="Disable TLS cert verification for device self-signed cert.")
    p.add_argument("--baseline-json", type=Path, help="JSON file with baseline version fields.")
    p.add_argument("--deviceinfo-json", type=Path, help="Offline: parse a saved deviceinfo JSON file.")
    p.add_argument("--eureka-json", type=Path, help="Offline: parse a saved eureka JSON file.")
    args = p.parse_args()

    if args.max_bytes < MIN_BYTES or args.max_bytes > MAX_BYTES_CEILING:
        p.exit(2, "--max-bytes out of range\n")
    MAX_BYTES = args.max_bytes

    try:
        baseline = None
        if args.baseline_json:
            baseline = json.loads(args.baseline_json.read_text(encoding="utf-8-sig"))
            if not isinstance(baseline, dict):
                p.exit(2, "baseline JSON must be an object\n")

        if args.sample is not None:
            if not args.host:
                p.exit(2, "--host is required with --sample\n")
            report = sample_target(args.host, count=args.sample, interval_s=args.interval, timeout=args.timeout, insecure_tls=args.insecure_tls, baseline=baseline)
            print(json.dumps(report, indent=2, ensure_ascii=True))
            return

        if args.fetch:
            if not args.host:
                p.exit(2, "--host is required with --fetch\n")
            report = fetch_target(args.host, timeout=args.timeout, insecure_tls=args.insecure_tls, baseline=baseline)
            print(json.dumps(report, indent=2, ensure_ascii=True))
            return

        if args.deviceinfo_json or args.eureka_json:
            di = json.loads(args.deviceinfo_json.read_text(encoding="utf-8-sig")) if args.deviceinfo_json else None
            eu = json.loads(args.eureka_json.read_text(encoding="utf-8-sig")) if args.eureka_json else None
            for name, obj in (("deviceinfo", di), ("eureka", eu)):
                if obj is not None and not isinstance(obj, dict):
                    p.exit(2, f"{name} JSON must be an object\n")
            print(json.dumps(build_report(deviceinfo=di, eureka=eu, baseline=baseline), indent=2, ensure_ascii=True))
            return
    except MonitorError as exc:
        p.exit(2, f"{exc}\n")
    except json.JSONDecodeError as exc:
        p.exit(2, f"invalid JSON input: {exc.__class__.__name__}\n")
    except UnicodeDecodeError:
        p.exit(2, "input file is not valid UTF-8\n")
    except OSError as exc:
        p.exit(2, f"cannot read input file: {exc.__class__.__name__}\n")

    p.exit(2, "choose --fetch, --sample, or --deviceinfo-json/--eureka-json\n")


if __name__ == "__main__":
    main()
