import tempfile
import unittest
from pathlib import Path

import database
from hashing import calculate_sha256
from report import generate_report


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        database.DATABASE_NAME = self.root / "report-test.db"
        database.initialize_database()
        evidence = self.root / "report-evidence.txt"
        evidence.write_text("report test evidence", encoding="utf-8")
        self.evidence_id = database.add_evidence(
            evidence.name, str(evidence), evidence.stat().st_size,
            calculate_sha256(evidence)
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_report_is_created_as_pdf(self):
        output = self.root / "reports" / "investigation.pdf"
        result = generate_report(self.evidence_id, output)
        report_path = Path(result)
        self.assertTrue(report_path.is_file())
        self.assertGreater(report_path.stat().st_size, 0)
        self.assertEqual(report_path.read_bytes()[:4], b"%PDF")

    def test_unknown_evidence_does_not_create_report(self):
        output = self.root / "missing.pdf"
        self.assertIsNone(generate_report(999999, output))
        self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
