import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MON = ROOT / "tools" / "smartcast_monitor.py"
sys.path.insert(0, str(ROOT / "tools"))
import smartcast_monitor as sm  # noqa: E402


DEVICEINFO_SAMPLE = {
    "STATUS": {"RESULT": "SUCCESS", "DETAIL": "Success"},
    "URI": "/state/device/deviceinfo",
    "ITEMS": [
        {"NAME": "MODEL_NAME", "VALUE": "D40f-G9"},
        {"NAME": "SERIAL_NUMBER", "VALUE": "SECRET_SERIAL"},
        {"NAME": "MAC_ADDRESS_WIFI", "VALUE": "AA:BB:CC:DD:EE:FF"},
        {"NAME": "VERSION", "VALUE": {
            "CAST_NAME": "MTK5581-1.3.1127.946.1-b591289-793345a",
            "CHIPSET_MODEL": "mt5581",
            "SCPL_VERSION": "3.0.9-2450.0001",
            "SYSTEM_VERSION": "4.600.601.0-8",
            "CAST_BUILD": "243780",
            "CAST_VERSION": "1.50.243780",
        }},
    ],
}

EUREKA_SAMPLE = {
    "name": "Living Room TV",
    "build_version": "2.500.11.2-2",
    "cast_build_revision": "243780",
    "uptime": 1234,
    "mac_address": "AA:BB:CC:DD:EE:FF",
    "ssdp_udn": "uuid:secret-udn",
    "locale": "en_US",
    "time_zone": "America/Chicago",
    "current_app": "netflix",
    "detail": {"manufacturer": "VIZIO", "model_name": "D40f-G9"},
}


class _Handler(BaseHTTPRequestHandler):
    body = b"{}"
    status = 200
    headers = {"Content-Type": "application/json"}
    sleep_s = 0

    def do_GET(self):  # noqa: N802
        if self.sleep_s:
            time.sleep(self.sleep_s)
        body = self.body
        self.send_response(self.status)
        for k, v in self.headers.items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):  # noqa: ANN002
        pass


def start_server(handler_cls):
    srv = HTTPServer(("127.0.0.1", 0), handler_cls)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv


class MonitorUnitTests(unittest.TestCase):
    def test_normalize_host_accepts_valid(self):
        self.assertEqual(sm.normalize_host("127.0.0.1"), "127.0.0.1")
        self.assertEqual(sm.normalize_host("localhost"), "localhost")
        self.assertEqual(sm.normalize_host("tv.local"), "tv.local")

    def test_normalize_host_rejects_invalid(self):
        for bad in ["", "http://127.0.0.1", "127.0.0.1/evil", "127.0.0.1:8008", "user@host", "a b", "256.1.1.1", "example.com:80"]:
            with self.assertRaises(sm.MonitorError):
                sm.normalize_host(bad)

    def test_pick_deviceinfo_allowlist_and_nested(self):
        out = sm.pick_deviceinfo(DEVICEINFO_SAMPLE)
        self.assertEqual(out["MODEL_NAME"], "D40f-G9")
        self.assertEqual(out["CAST_NAME"], "MTK5581-1.3.1127.946.1-b591289-793345a")
        self.assertEqual(out["SYSTEM_VERSION"], "4.600.601.0-8")
        for forbidden in ["SERIAL_NUMBER", "MAC_ADDRESS_WIFI", "STATUS", "URI"]:
            self.assertNotIn(forbidden, out)
        self.assertNotIn("SECRET_SERIAL", json.dumps(out))
        self.assertNotIn("AA:BB:CC:DD:EE:FF", json.dumps(out))

    def test_pick_eureka_excludes_sensitive_and_personalized(self):
        out = sm.pick_eureka(EUREKA_SAMPLE)
        for forbidden in ["name", "mac_address", "ssdp_udn", "locale", "time_zone", "current_app", "detail"]:
            self.assertNotIn(forbidden, out)
        text = json.dumps(out)
        for forbidden in ["Living Room TV", "AA:BB:CC:DD:EE:FF", "secret-udn", "America/Chicago", "netflix"]:
            self.assertNotIn(forbidden, text)
        self.assertEqual(out["uptime"], 1234)

    def test_allowed_value_is_sanitized(self):
        data = {"ITEMS": [{"NAME": "MODEL_NAME", "VALUE": "D40f-G9\n\tBAD\x00X"}]}
        out = sm.pick_deviceinfo(data)
        self.assertNotIn("\n", out["MODEL_NAME"])
        self.assertNotIn("\x00", out["MODEL_NAME"])
        self.assertTrue(out["MODEL_NAME"].startswith("D40f-G9"))
        # length cap
        longv = {"ITEMS": [{"NAME": "MODEL_NAME", "VALUE": "A" * 500}]}
        out2 = sm.pick_deviceinfo(longv)
        self.assertEqual(len(out2["MODEL_NAME"]), 256)

    def test_build_report_missing_fields_distinguished(self):
        report = sm.build_report(deviceinfo={"ITEMS": []}, eureka={})
        self.assertEqual(report["deviceinfo"]["status"], "ok")
        self.assertEqual(report["deviceinfo"]["fields"], {})
        self.assertIn("MODEL_NAME", report["deviceinfo"]["missing_fields"])
        self.assertEqual(report["eureka"]["status"], "ok")

    def test_empty_responses(self):
        self.assertEqual(sm.pick_deviceinfo({}), {})
        self.assertEqual(sm.pick_eureka({}), {})

    def test_unexpected_nested_structure(self):
        weird = {"wrapper": [{"ITEMS": [{"NAME": "VERSION", "VALUE": {"SYSTEM_VERSION": "1.2.3", "EXTRA_SECRET": "x"}}]}]}
        out = sm.pick_deviceinfo(weird)
        self.assertEqual(out["SYSTEM_VERSION"], "1.2.3")
        self.assertNotIn("EXTRA_SECRET", json.dumps(out))

    def test_cast_name_validation_r6(self):
        # valid technical platform build identifier
        good = {"ITEMS": [{"NAME": "CAST_NAME", "VALUE": "MTK5581-1.3.1127.946.1-b591289-793345a"}]}
        self.assertEqual(sm.pick_deviceinfo(good)["CAST_NAME"], "MTK5581-1.3.1127.946.1-b591289-793345a")
        # personalized / unrecognized values are omitted
        for bad in ["Living Room TV", "My TV", "John's Chromecast", "mtk", "12345", "", "   ", "CAST NAME ONLY", "ABCDEF", "Bobs-TV-2", "VISIO_2020", "TV-2020"]:
            out = sm.pick_deviceinfo({"ITEMS": [{"NAME": "CAST_NAME", "VALUE": bad}]})
            self.assertNotIn("CAST_NAME", out, bad)
        # non-string
        out = sm.pick_deviceinfo({"ITEMS": [{"NAME": "CAST_NAME", "VALUE": 12345}]})
        self.assertNotIn("CAST_NAME", out)

    def test_compare_versions_baseline(self):
        diff = sm.compare_versions({"SYSTEM_VERSION": "4.600.601.0-8"}, {"SYSTEM_VERSION": "4.600.601.0-7"})
        self.assertEqual(diff["SYSTEM_VERSION"]["baseline"], "4.600.601.0-7")
        self.assertEqual(diff["SYSTEM_VERSION"]["observed"], "4.600.601.0-8")
        self.assertEqual(sm.compare_versions({"SYSTEM_VERSION": "x"}, {"SYSTEM_VERSION": "x"}), {})

    def test_fetch_json_rejects_non_object_and_malformed(self):
        for body in [b"[1,2,3]", b"{not json", b"\"hello\""]:
            class H(_Handler):
                pass
            H.body = body
            srv = start_server(H)
            try:
                with self.assertRaises(sm.MonitorError):
                    sm.fetch_json(f"http://127.0.0.1:{srv.server_port}/x", timeout=2)
            finally:
                srv.shutdown(); srv.server_close()

    def test_fetch_json_rejects_oversized(self):
        class H(_Handler):
            body = b"{" + b"a" * 5000 + b"}"
        srv = start_server(H)
        try:
            with self.assertRaises(sm.MonitorError) as ctx:
                sm.fetch_json(f"http://127.0.0.1:{srv.server_port}/x", timeout=2, max_bytes=1024)
            self.assertIn("too large", str(ctx.exception))
        finally:
            srv.shutdown(); srv.server_close()

    def test_redirect_rejected(self):
        class H(BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(302)
                self.send_header("Location", "http://127.0.0.1/other")
                self.end_headers()
            def log_message(self, *a): pass
        srv = HTTPServer(("127.0.0.1", 0), H)
        t = threading.Thread(target=srv.handle_request, daemon=True)
        t.start()
        try:
            with self.assertRaises(sm.MonitorError):
                sm.fetch_json(f"http://127.0.0.1:{srv.server_port}/x", timeout=2)
        finally:
            srv.server_close()

    def test_timeout(self):
        class H(_Handler):
            sleep_s = 2
        srv = start_server(H)
        try:
            with self.assertRaises(Exception):
                sm.fetch_json(f"http://127.0.0.1:{srv.server_port}/x", timeout=0.2)
        finally:
            srv.shutdown(); srv.server_close()

    def test_unavailable_endpoint(self):
        with self.assertRaises(Exception):
            sm.fetch_json("http://127.0.0.1:1/x", timeout=0.5)

    def test_tls_verification_failure(self):
        # Plain HTTP server contacted via HTTPS should fail TLS verification/handshake.
        class H(_Handler):
            body = b"{}"
        srv = start_server(H)
        try:
            with self.assertRaises(Exception):
                sm.fetch_json(f"https://127.0.0.1:{srv.server_port}/x", timeout=2, insecure_tls=False)
        finally:
            srv.shutdown(); srv.server_close()

    def test_proxy_is_not_used(self):
        class H(_Handler):
            body = b'{"ok": true}'
        srv = start_server(H)
        old = os.environ.copy()
        try:
            os.environ["HTTP_PROXY"] = "http://127.0.0.1:1"
            os.environ["HTTPS_PROXY"] = "http://127.0.0.1:1"
            data = sm.fetch_json(f"http://127.0.0.1:{srv.server_port}/x", timeout=2)
            self.assertEqual(data["ok"], True)
        finally:
            os.environ.clear(); os.environ.update(old)
            srv.shutdown(); srv.server_close()

    def test_partial_endpoint_availability_via_build_report_shape(self):
        # Simulate one endpoint ok, one missing by building report only for one.
        report = sm.build_report(deviceinfo=DEVICEINFO_SAMPLE, eureka=None)
        self.assertIn("deviceinfo", report)
        self.assertNotIn("eureka", report)

    def test_summarize_samples(self):
        samples = [
            {"deviceinfo": {"status": "ok", "latency_ms": 10}},
            {"deviceinfo": {"status": "error", "latency_ms": 30, "error": "TimeoutError"}},
            {"deviceinfo": {"status": "ok", "latency_ms": 20}},
        ]
        s = sm.summarize_samples(samples, "deviceinfo")
        self.assertEqual(s["samples"], 3)
        self.assertEqual(s["success_count"], 2)
        self.assertEqual(s["failure_count"], 1)
        self.assertEqual(s["errors"], {"TimeoutError": 1})
        # R-5: success latency stats are separate from failure durations
        self.assertEqual(s["success_latency_ms"], {"min": 10.0, "median": 15.0, "max": 20.0})
        self.assertEqual(s["failure_duration_ms"], {"min": 30.0, "median": 30.0, "max": 30.0})
        # compatibility alias reports successful requests only
        self.assertEqual(s["latency_ms"], {"min": 10.0, "median": 15.0, "max": 20.0})

    def test_offline_cli_parses_fixture_files(self):
        with tempfile.TemporaryDirectory() as td:
            di = Path(td) / "di.json"
            eu = Path(td) / "eu.json"
            di.write_text(json.dumps(DEVICEINFO_SAMPLE), encoding="utf-8")
            eu.write_text(json.dumps(EUREKA_SAMPLE), encoding="utf-8")
            r = subprocess.run([sys.executable, str(MON), "--deviceinfo-json", str(di), "--eureka-json", str(eu)], capture_output=True, text=True, check=True)
            report = json.loads(r.stdout)
            text = r.stdout
            for forbidden in ["SECRET_SERIAL", "AA:BB:CC:DD:EE:FF", "Living Room TV", "America/Chicago", "netflix", "secret-udn"]:
                self.assertNotIn(forbidden, text)
            self.assertEqual(report["schema"], "research.smartcast-monitor/v2")
            self.assertEqual(report["deviceinfo"]["fields"]["MODEL_NAME"], "D40f-G9")
            self.assertEqual(report["deviceinfo"]["status"], "ok")

    def test_offline_cli_accepts_utf8_bom_fixture(self):
        with tempfile.TemporaryDirectory() as td:
            di = Path(td) / "di.json"
            di.write_text(json.dumps(DEVICEINFO_SAMPLE), encoding="utf-8-sig")
            r = subprocess.run([sys.executable, str(MON), "--deviceinfo-json", str(di)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(json.loads(r.stdout)["deviceinfo"]["fields"]["MODEL_NAME"], "D40f-G9")

    def test_published_sample_report_is_readable(self):
        sample = ROOT / "data" / "public" / "smartcast-monitor.sample.json"
        r = subprocess.run([sys.executable, str(MON), "--deviceinfo-json", str(sample)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        fields = json.loads(r.stdout)["deviceinfo"]["fields"]
        self.assertEqual(fields["MODEL_NAME"], "D40f-G9")
        self.assertIn("SYSTEM_VERSION", fields)

    def test_cli_rejects_unreadable_input_file(self):
        # A missing or non-UTF-8 input file must exit 2, not raise (#5).
        with tempfile.TemporaryDirectory() as td:
            missing = str(Path(td) / "missing.json")
            bad = Path(td) / "bad.json"
            bad.write_bytes(b'{"a":"\xff"}')
            cases = (["--deviceinfo-json", missing], ["--deviceinfo-json", str(bad)],
                     ["--fetch", "--host", "127.0.0.1", "--baseline-json", missing])
            for args in cases:
                with self.subTest(args=args):
                    r = subprocess.run([sys.executable, str(MON), *args], capture_output=True, text=True)
                    self.assertEqual(r.returncode, 2, r.stderr)
                    self.assertNotIn("Traceback", r.stderr)

    def test_cli_rejects_bad_host(self):
        r = subprocess.run([sys.executable, str(MON), "--fetch", "--host", "http://127.0.0.1"], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)

    def test_sample_target_bounds_and_structure(self):
        with self.assertRaises(sm.MonitorError):
            sm.sample_target("127.0.0.1", count=0, interval_s=0, timeout=0.1)
        with self.assertRaises(sm.MonitorError):
            sm.sample_target("127.0.0.1", count=999, interval_s=0, timeout=0.1)
        # No TV contact: localhost only; closed ports produce fast errors.
        report = sm.sample_target("127.0.0.1", count=2, interval_s=0, timeout=0.2)
        self.assertEqual(report["schema"], "research.smartcast-monitor/v2")
        self.assertEqual(report["mode"], "live-sample")
        self.assertEqual(report["sample_count"], 2)
        self.assertEqual(len(report["samples"]), 2)
        self.assertEqual(report["deviceinfo_summary"]["samples"], 2)
        self.assertIn("failure_count", report["deviceinfo_summary"])
        self.assertIn("latency_ms", report["deviceinfo_summary"])

    def test_runtime_max_bytes_is_enforced(self):
        class H(_Handler):
            body = b'{"pad": "' + b"a" * 5000 + b'"}'
        srv = start_server(H)
        original = sm.MAX_BYTES
        try:
            sm.MAX_BYTES = 1024  # simulates --max-bytes 1024
            with self.assertRaises(sm.MonitorError) as ctx:
                sm.fetch_json(f"http://127.0.0.1:{srv.server_port}/x", timeout=2)
            self.assertIn("too large", str(ctx.exception))
        finally:
            sm.MAX_BYTES = original
            srv.shutdown(); srv.server_close()

    def test_dotted_non_ipv4_host_is_validated(self):
        self.assertEqual(sm.normalize_host("a.b.c.d"), "a.b.c.d")
        self.assertEqual(sm.normalize_host("1.2.3.a"), "1.2.3.a")
        for bad in ["1.2.3.256", "01.2.3.4", "1.2.3.a."]:
            with self.subTest(host=bad), self.assertRaises(sm.MonitorError):
                sm.normalize_host(bad)

    def test_timeout_bounds(self):
        for bad in [0, -1, 0.099, sm.MAX_TIMEOUT_S + 1, float("inf"), float("nan")]:
            with self.subTest(timeout=bad), self.assertRaises(sm.MonitorError):
                sm.fetch_target("127.0.0.1", timeout=bad)
        self.assertEqual(sm.validate_timeout(sm.MIN_TIMEOUT_S), sm.MIN_TIMEOUT_S)

    def test_cli_rejects_out_of_range_timeout_and_sample(self):
        cases = (["--fetch", "--host", "127.0.0.1", "--timeout", "100000"], ["--sample", "999", "--host", "127.0.0.1"])
        for args in cases:
            with self.subTest(args=args):
                r = subprocess.run([sys.executable, str(MON), *args], capture_output=True, text=True)
                self.assertEqual(r.returncode, 2, r.stderr)
                self.assertNotIn("Traceback", r.stderr)

    def test_fetch_target_rejects_bad_host(self):
        with self.assertRaises(sm.MonitorError):
            sm.fetch_target("127.0.0.1:7345", timeout=0.1)


if __name__ == "__main__":
    unittest.main()
