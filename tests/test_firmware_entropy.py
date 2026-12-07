import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ENTROPY = ROOT / "tools" / "firmware_entropy.py"


def build_zip(path: Path, name: str, data: bytes) -> None:
    with ZipFile(path, "w") as zf:
        zf.writestr(name, data)


class FirmwareEntropyTests(unittest.TestCase):
    def test_header_and_entropy(self):
        with tempfile.TemporaryDirectory() as td:
            archive = Path(td) / "pkg.zip"
            payload = b"BDC\tCDB\t" + bytes(range(256)) * 16
            build_zip(archive, "fw.utv", payload)
            result = subprocess.run(
                [sys.executable, str(ENTROPY), str(archive), "--member", "fw.utv", "--sample-bytes", "4096"],
                capture_output=True, text=True, check=True,
            )
            report = json.loads(result.stdout)
            self.assertEqual(report["member"], "fw.utv")
            self.assertEqual(report["declared_size_bytes"], len(payload))
            self.assertEqual(report["sample_bytes"], 4096)
            self.assertTrue(report["header_hex"].startswith("42 44 43 09 43 44 42 09"))
            self.assertGreater(report["entropy_bits_per_byte"], 7.0)
            self.assertLessEqual(report["entropy_bits_per_byte"], 8.0)

    def test_missing_member(self):
        with tempfile.TemporaryDirectory() as td:
            archive = Path(td) / "pkg.zip"
            build_zip(archive, "a.txt", b"hi")
            result = subprocess.run(
                [sys.executable, str(ENTROPY), str(archive), "--member", "nope.utv"],
                capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)

    def test_no_file_extracted(self):
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            archive = td_path / "pkg.zip"
            build_zip(archive, "nested/fw.utv", b"DATA" * 100)
            before = {p.relative_to(td_path) for p in td_path.rglob("*") if p.is_file()}
            subprocess.run(
                [sys.executable, str(ENTROPY), str(archive), "--member", "nested/fw.utv"],
                capture_output=True, text=True, check=True,
            )
            after = {p.relative_to(td_path) for p in td_path.rglob("*") if p.is_file()}
            self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
