"""Run every offline tool the way a user does: from the command line.

Each case builds its input in a temporary directory, so no firmware, capture
or TV is needed. Run everything with:
    python -m unittest discover -s tests -v
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
PY = sys.executable


def run_tool(name, *args):
    return subprocess.run(
        [PY, str(TOOLS / name), *map(str, args)], capture_output=True, text=True
    )


class ManifestCliTests(unittest.TestCase):
    def test_reports_a_zip(self):
        with tempfile.TemporaryDirectory() as td:
            archive = Path(td) / "pkg.zip"
            with ZipFile(archive, "w") as zf:
                zf.writestr("fw.utv", b"payload")
            result = run_tool("firmware_manifest.py", archive)
            self.assertEqual(0, result.returncode, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["members"][0]["name"], "fw.utv")
            self.assertNotIn(str(archive), result.stdout)

    def test_rejects_a_non_zip_without_a_traceback(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "bad.zip"
            path.write_bytes(b"not a zip")
            result = run_tool("firmware_manifest.py", path)
            self.assertEqual(1, result.returncode)
            self.assertIn("Cannot read archive", result.stderr)
            self.assertNotIn("Traceback", result.stderr)


class EntropyCliTests(unittest.TestCase):
    def test_reports_a_member(self):
        with tempfile.TemporaryDirectory() as td:
            archive = Path(td) / "pkg.zip"
            with ZipFile(archive, "w") as zf:
                zf.writestr("fw.utv", b"DATA" * 100)
            result = run_tool("firmware_entropy.py", archive, "--member", "fw.utv", "--sample-bytes", "400")
            self.assertEqual(0, result.returncode, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["sample_bytes"], 400)
            self.assertLessEqual(report["entropy_bits_per_byte"], 8.0)

    def test_unknown_member_exits_nonzero_without_a_traceback(self):
        with tempfile.TemporaryDirectory() as td:
            archive = Path(td) / "pkg.zip"
            with ZipFile(archive, "w") as zf:
                zf.writestr("a.txt", b"hi")
            result = run_tool("firmware_entropy.py", archive, "--member", "nope.utv")
            self.assertEqual(1, result.returncode)
            self.assertIn("Cannot read member", result.stderr)
            self.assertNotIn("Traceback", result.stderr)


class MonitorCliTests(unittest.TestCase):
    def test_offline_fixture_is_parsed(self):
        with tempfile.TemporaryDirectory() as td:
            fixture = Path(td) / "deviceinfo.json"
            fixture.write_text(
                json.dumps({"ITEMS": [{"NAME": "MODEL_NAME", "VALUE": "D40f-G9"}]}),
                encoding="utf-8",
            )
            result = run_tool("smartcast_monitor.py", "--deviceinfo-json", fixture)
            self.assertEqual(0, result.returncode, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["deviceinfo"]["fields"]["MODEL_NAME"], "D40f-G9")

    def test_no_mode_is_a_usage_error(self):
        result = run_tool("smartcast_monitor.py")
        self.assertEqual(2, result.returncode)
        self.assertIn("choose --fetch", result.stderr)


class DocsCliTests(unittest.TestCase):
    def test_check_docs_passes(self):
        result = run_tool("check_docs.py")
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("Passed:", result.stdout)


if __name__ == "__main__":
    unittest.main()
