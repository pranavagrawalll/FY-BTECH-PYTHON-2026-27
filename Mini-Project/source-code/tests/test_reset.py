import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import database
import reset_project


class ResetTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.db_path = self.root / "reset-test.db"
        database.DATABASE_NAME = self.db_path
        database.initialize_database()
        evidence = self.root / "evidence.txt"
        evidence.write_text("reset test", encoding="utf-8")
        self.evidence_id = database.add_evidence(
            evidence.name, str(evidence), evidence.stat().st_size, "test-hash"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_reset_clears_application_database(self):
        with patch.object(reset_project, "get_database_path", return_value=self.db_path):
            with patch("builtins.input", return_value="RESET"):
                self.assertTrue(reset_project.reset_database())
        self.assertEqual(database.get_all_evidence(), [])
        self.assertEqual(database.get_verification_history(self.evidence_id), [])

    def test_reset_cancel_preserves_records(self):
        with patch("builtins.input", return_value="NO"):
            self.assertFalse(reset_project.reset_database())
        self.assertIsNotNone(database.get_evidence_by_id(self.evidence_id))


if __name__ == "__main__":
    unittest.main()
