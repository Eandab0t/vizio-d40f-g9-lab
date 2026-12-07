import json
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MON = ROOT / "tools" / "smartcast_monitor.py"

# Import module under test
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
    "detail": {"manufacturer": "VIZIO", "model_name": "D40f-G9"},
}


class MonitorUnitTests(unittest.TestCase):
    def test_pick_deviceinfo_allowlist(self):
        out = sm.pick_deviceinfo(DEVICEINFO_SAMPLE)
        self.assertEqual(out["MODEL_NAME"], "D40f-G9")
        self.assertEqual(out["CAST_NAME"], "MTK5581-1.3.1127.946.1-b591289-793345a")
        self.assertEqual(out["SYSTEM_VERSION"], "4.600.601.0-8")
        self.assertNotIn("SERIAL_NUMBER", out)
        self.assertNotIn("MAC_ADDRESS_WIFI", out)
        self.assertNotIn("AA:BB:CC:DD:EE:FF", json.dumps(out))

    def test_pick_eureka_redacts_name_and_strips_private(self):
        out = sm.pick_eureka(EUREKA_SAMPLE, redact_name=True)
        self.assertEqual(out["name"], "<redacted>")
        self.assertEqual(out["uptime"], 1234)
        self.assertNotIn("mac_address", out)
        self.assertNotIn("ssdp_udn", out)
        self.assertNotIn("detail", out)
        self.assertNotIn("AA:BB:CC:DD:EE:FF", json.dumps(out))

    def test_pick_eureka_no_redact(self):
        out = sm.pick_eureka(EUREKA_SAMPLE, redact_name=False)
        self.assertEqual(out["name"], "Living Room TV")

    def test_build_report_never_includes_unallowlisted(self):
        report = sm.build_report(deviceinfo=DEVICEINFO_SAMPLE, eureka=EUREKA_SAMPLE, redact_name=True)
        text = json.dumps(report)
        for forbidden in ["SECRET_SERIAL", "AA:BB:CC:DD:EE:FF", "secret-udn", "Living Room TV"]:
            self.assertNotIn(forbidden, text)

    def test_compare_versions_diff(self):
        diff = sm.compare_versions({"SYSTEM_VERSION": "4.600.601.0-8"}, {"SYSTEM_VERSION": "4.600.601.0-7"})
        self.assertEqual(diff["SYSTEM_VERSION"]["baseline"], "4.600.601.0-7")
        self.assertEqual(diff["SYSTEM_VERSION"]["observed"], "4.600.601.0-8")

    def test_compare_versions_no_diff(self):
        diff = sm.compare_versions({"SYSTEM_VERSION": "4.600.601.0-8"}, {"SYSTEM_VERSION": "4.600.601.0-8"})
        self.assertEqual(diff, {})

    def test_invalid_json_root_rejected(self):
        # fetch_json would reject non-object; test via local server
        class H(BaseHTTPRequestHandler):
            def do_GET(self):
                body = b"[1,2,3]"
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            def log_message(self, *a): pass
        srv = HTTPServer(("127.0.0.1", 0), H)
        t = threading.Thread(target=srv.handle_request, daemon=True)
        t.start()
        try:
            with self.assertRaises(sm.MonitorError):
                sm.fetch_json(f"http://127.0.0.1:{srv.server_port}/x", timeout=2)
        finally:
            srv.server_close()

    def test_malformed_json_rejected(self):
        class H(BaseHTTPRequestHandler):
            def do_GET(self):
                body = b"{not json"
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            def log_message(self, *a): pass
        srv = HTTPServer(("127.0.0.1", 0), H)
        t = threading.Thread(target=srv.handle_request, daemon=True)
        t.start()
        try:
            with self.assertRaises(sm.MonitorError):
                sm.fetch_json(f"http://127.0.0.1:{srv.server_port}/x", timeout=2)
        finally:
            srv.server_close()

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
        class H(BaseHTTPRequestHandler):
            def do_GET(self):
                import time as _t
                _t.sleep(2)
                body = b"{}"
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
            def log_message(self, *a): pass
        srv = HTTPServer(("127.0.0.1", 0), H)
        t = threading.Thread(target=srv.handle_request, daemon=True)
        t.start()
        try:
            with self.assertRaises(Exception):
                sm.fetch_json(f"http://127.0.0.1:{srv.server_port}/x", timeout=0.2)
        finally:
            srv.server_close()

    def test_unavailable_endpoint(self):
        # closed port
        with self.assertRaises(Exception):
            sm.fetch_json("http://127.0.0.1:1/x", timeout=0.5)

    def test_offline_cli_parses_fixture_files(self):
        with tempfile.TemporaryDirectory() as td:
            di = Path(td) / "di.json"
            eu = Path(td) / "eu.json"
            di.write_text(json.dumps(DEVICEINFO_SAMPLE), encoding="utf-8")
            eu.write_text(json.dumps(EUREKA_SAMPLE), encoding="utf-8")
            r = subprocess.run(
                [sys.executable, str(MON), "--deviceinfo-json", str(di), "--eureka-json", str(eu)],
                capture_output=True, text=True, check=True,
            )
            report = json.loads(r.stdout)
            self.assertNotIn("SECRET_SERIAL", r.stdout)
            self.assertNotIn("AA:BB:CC:DD:EE:FF", r.stdout)
            self.assertEqual(report["deviceinfo"]["MODEL_NAME"], "D40f-G9")
            self.assertEqual(report["eureka"]["name"], "<redacted>")

    def test_missing_fields_tolerated(self):
        report = sm.build_report(deviceinfo={"ITEMS": []}, eureka={}, redact_name=True)
        self.assertEqual(report["deviceinfo"], {})
        self.assertEqual(report["eureka"], {})


if __name__ == "__main__":
    unittest.main()
