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

if __name__ == "__main__":
    unittest.main()
