"""The privacy gate must scan C sources and headers, not only docs and scripts."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_docs  # noqa: E402


class SourceScanTests(unittest.TestCase):
    def test_c_sources_are_scanned(self):
        self.assertIn(".c", check_docs.TEXT_SCAN_SUFFIXES)
        self.assertIn(".h", check_docs.TEXT_SCAN_SUFFIXES)

    def test_a_literal_in_a_c_file_is_reported(self):
        # Synthetic literal: tests/ is the only place the repository allows it.
        path = check_docs.ROOT / "probe" / "probe.c"
        findings = check_docs.privacy_findings("MAC 02:00:00:00:00:01", path=path)
        self.assertIn("MAC-like identifier", findings)


if __name__ == "__main__":
    unittest.main()
