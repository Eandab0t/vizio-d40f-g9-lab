"""Regression tests for probe/smoke-test.sh that need no probe binary.

The harness must test the probe, not whichever server already owns the port.
These tests need only `sh` and `curl` and skip when either is missing.
"""
import shutil
import socket
import subprocess
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class _Stub(BaseHTTPRequestHandler):
    body = b'{"probe":"ok","uptime_s":1,"cpus":1,"mem_available_kb":1}'

    def do_GET(self):  # noqa: N802
        payload = self.body if self.path == "/health" else b'{"error":"not found"}'
        self.send_response(200 if self.path == "/health" else 404)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *a):  # noqa: ANN002
        pass


def free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


class ProbeHarnessTests(unittest.TestCase):
    """The harness must test the probe, not whichever server owns the port."""

    def setUp(self):
        if shutil.which("sh") is None or shutil.which("curl") is None:
            self.skipTest("sh or curl unavailable")
        self.script = str(ROOT / "probe" / "smoke-test.sh")

    def test_a_busy_port_is_refused(self):
        server = HTTPServer(("127.0.0.1", 0), _Stub)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            result = subprocess.run(
                ["sh", self.script, str(server.server_port), "/bin/sh"],
                capture_output=True, text=True, timeout=120,
            )
        finally:
            server.shutdown()
            server.server_close()
        self.assertNotEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("already in use", result.stdout)
        self.assertNotIn("PASS  GET /health", result.stdout)

    def test_a_probe_that_exits_is_not_reported_as_passing(self):
        # /bin/sh exits at once on --serve, on a port nothing else holds.
        result = subprocess.run(
            ["sh", self.script, str(free_port()), "/bin/sh"],
            capture_output=True, text=True, timeout=120,
        )
        self.assertNotEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("exited before answering", result.stdout)
        self.assertNotIn("PASS  GET /health", result.stdout)


if __name__ == "__main__":
    unittest.main()
