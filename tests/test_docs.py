import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_docs


class DocumentationTests(unittest.TestCase):
    def test_required_files_exist(self):
        for path in check_docs.REQUIRED:
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())

    def test_local_links_resolve(self):
        self.assertEqual([], check_docs.link_errors())

    def test_public_docs_redact_common_identifiers(self):
        self.assertEqual([], check_docs.privacy_errors())

    def test_private_ip_ranges(self):
        for value in ("10.42.0.8", "172.20.1.3", "192.168.42.7"):
            with self.subTest(value=value):
                self.assertIn("private IPv4", check_docs.privacy_findings(value))

    def test_cited_firmware_not_mistaken_for_ip(self):
        self.assertEqual([], check_docs.privacy_findings("Firmware 10.0.31.4-2"))

    def test_mac_and_uuid(self):
        self.assertIn("MAC-like identifier", check_docs.privacy_findings("02:00:00:00:00:01"))
        self.assertIn("UUID-like identifier", check_docs.privacy_findings("00000000-0000-4000-8000-000000000000"))

    def test_local_paths(self):
        self.assertIn("absolute Windows path", check_docs.privacy_findings("D:/example/project"))
        self.assertIn("personal home path", check_docs.privacy_findings("/home/example/project"))

    def test_public_version_and_example(self):
        self.assertEqual([], check_docs.privacy_findings("Version 4.600.601.0-8; host 203.0.113.4"))

    def test_undecodable_file_is_reported_not_fatal(self):
        # One non-UTF-8 byte must be a finding, not an exception (#4).
        bad = ROOT / "docs" / "synthetic-undecodable.md"
        bad.write_bytes(b"# note\n\nMAC 02:00:00:00:00:01 \xff\n")
        tracked, markdown = check_docs.tracked_files, check_docs.markdown_files
        check_docs.tracked_files = lambda: [bad]
        check_docs.markdown_files = lambda: [bad]
        try:
            privacy = check_docs.privacy_errors()
            links = check_docs.link_errors()
        finally:
            check_docs.tracked_files, check_docs.markdown_files = tracked, markdown
            bad.unlink()
        self.assertTrue(any("synthetic-undecodable.md" in e and "not valid UTF-8" in e for e in privacy), privacy)
        self.assertTrue(any("synthetic-undecodable.md" in e and "not valid UTF-8" in e for e in links), links)

    def test_source_files_are_scanned_and_synthetic_fixtures_scoped(self):
        # R-7: .py is scanned
        self.assertIn(".py", check_docs.TEXT_SCAN_SUFFIXES)
        # synthetic fixture literals are allowed only in narrowly scoped test/data paths
        mac = "AA:BB:CC:DD:EE:FF"
        self.assertIn("MAC-like identifier", check_docs.privacy_findings(mac, path=check_docs.ROOT / "tools" / "x.py"))
        self.assertEqual([], check_docs.privacy_findings(mac, path=check_docs.ROOT / "tests" / "fixture.py"))
        # non-synthetic private IP is still flagged even in tests
        non_synth = "192.168." + "1.9"
        self.assertIn("private IPv4", check_docs.privacy_findings(non_synth, path=check_docs.ROOT / "tests" / "fixture.py"))


if __name__ == "__main__":
    unittest.main()
