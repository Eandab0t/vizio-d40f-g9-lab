"""No experiment record or evidence entry may be orphaned.

An orphaned record is a finding nobody can find. Two rules:

1. Every experiment record must be linked from the catalog, which is the index.
2. Every evidence id must be cited by a public document or experiment the catalog
   reaches, and ids added recently must appear in the catalog itself so that the
   index, not a single document, is enough to find them.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "docs" / "test-catalog.md"
EVIDENCE = ROOT / "docs" / "evidence-log.md"
EXPERIMENTS = ROOT / "experiments"
DOCS = ROOT / "docs"

EVIDENCE_ROW = re.compile(r"^\|\s*(E-\d{3})\s*\|", re.MULTILINE)
EVIDENCE_ID = re.compile(r"\bE-\d{3}\b")

# Ids produced by the preparation cycles; these must be findable from the index.
RECENT = ("E-052", "E-053", "E-054", "E-055", "E-056", "E-057", "E-058")


def experiment_records():
    return sorted(
        p for p in EXPERIMENTS.glob("*.md") if p.name not in {"README.md", "TEMPLATE.md"}
    )


def catalog_text():
    return CATALOG.read_text(encoding="utf-8")


def reachable_corpus():
    """The catalog, every experiment it links, and the public documents."""
    parts = [catalog_text()]
    parts += [p.read_text(encoding="utf-8") for p in experiment_records()]
    parts += [
        p.read_text(encoding="utf-8")
        for p in DOCS.glob("*.md")
        if p.name != "evidence-log.md"
    ]
    return "\n".join(parts)


class CatalogCoverageTests(unittest.TestCase):
    def test_every_experiment_record_is_linked_from_catalog(self):
        catalog = catalog_text()
        missing = [p.name for p in experiment_records() if p.name not in catalog]
        self.assertEqual([], missing, "experiment records not linked from docs/test-catalog.md")

    def test_every_evidence_entry_is_reachable(self):
        ids = EVIDENCE_ROW.findall(EVIDENCE.read_text(encoding="utf-8"))
        self.assertTrue(ids, "no evidence rows parsed")
        cited = set(EVIDENCE_ID.findall(reachable_corpus()))
        missing = [i for i in ids if i not in cited]
        self.assertEqual([], missing, "evidence entries cited nowhere public")

    def test_recent_evidence_appears_in_the_catalog(self):
        catalog = catalog_text()
        missing = [i for i in RECENT if i not in catalog]
        self.assertEqual([], missing, "recent evidence ids missing from docs/test-catalog.md")


if __name__ == "__main__":
    unittest.main()
