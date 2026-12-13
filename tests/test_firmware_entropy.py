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
sys.path.insert(0, str(ROOT / "tools"))
import firmware_entropy as fe  # noqa: E402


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


    def test_probe_rejects_nonpositive_and_oversized(self):
        with tempfile.TemporaryDirectory() as td:
            archive = Path(td) / "pkg.zip"
            build_zip(archive, "fw.utv", b"x" * 10)
            for value in (0, -1, fe.MAX_SAMPLE_BYTES + 1):
                with self.subTest(value=value), self.assertRaises(ValueError):
                    fe.probe(archive, "fw.utv", value)

    def test_sample_entropy_exact_values(self):
        # Grounds the reported figure against hand-checkable inputs: empty and
        # single-symbol samples are 0.0, all 256 byte values once is 8.0, and an
        # equal two-symbol split is 1.0.
        self.assertEqual(0.0, fe.sample_entropy(b""))
        self.assertEqual(0.0, fe.sample_entropy(b"AAAA"))
        self.assertAlmostEqual(8.0, fe.sample_entropy(bytes(range(256))), places=9)
        self.assertAlmostEqual(1.0, fe.sample_entropy(b"AB" * 8), places=9)

    def test_cli_rejects_oversized_sample(self):
        with tempfile.TemporaryDirectory() as td:
            archive = Path(td) / "pkg.zip"
            build_zip(archive, "fw.utv", b"x" * 100)
            result = subprocess.run(
                [sys.executable, str(ENTROPY), str(archive), "--member", "fw.utv", "--sample-bytes", str(fe.MAX_SAMPLE_BYTES + 1)],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("sample", result.stderr.lower())


if __name__ == "__main__":
    unittest.main()
