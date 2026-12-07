import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile, BadZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from firmware_manifest import manifest


class FirmwareManifestTests(unittest.TestCase):
    def test_digest_and_size(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.zip"
            with ZipFile(path, "w") as archive:
                archive.writestr("sample.txt", "test")
            original = path.read_bytes()
            report = manifest(path)
            self.assertEqual(report["sha256"], hashlib.sha256(original).hexdigest())
            self.assertEqual(report["size_bytes"], len(original))
            self.assertEqual(path.read_bytes(), original)

    def test_member_metadata_without_extraction(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.zip"
            with ZipFile(path, "w") as archive:
                archive.writestr("subdir/", "")
                archive.writestr("subdir/sample.txt", "hello")
            report = manifest(path)
            self.assertEqual(len(report["members"]), 2)
            self.assertTrue(report["members"][0]["directory"])
            self.assertEqual(report["members"][1]["size_bytes"], 5)
            self.assertFalse((Path(directory) / "subdir").exists())

    def test_invalid_zip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.zip"
            path.write_bytes(b"not a zip")
            with self.assertRaises(BadZipFile):
                manifest(path)

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(FileNotFoundError):
                manifest(Path(directory) / "missing.zip")

    def test_no_absolute_input_path_in_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.zip"
            with ZipFile(path, "w"):
                pass
            self.assertNotIn(str(path), str(manifest(path)))
