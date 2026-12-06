import tempfile
import unittest
from pathlib import Path

import database
from verification import verify_evidence


class DatabaseVerificationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        database.DATABASE_NAME = self.root / "test-evidence.db"
        database.initialize_database()
        self.evidence_file = self.root / "sample.txt"
        self.evidence_file.write_text("original evidence", encoding="utf-8")
        from hashing import calculate_sha256
        self.evidence_id = database.add_evidence(
            self.evidence_file.name, str(self.evidence_file),
            self.evidence_file.stat().st_size, calculate_sha256(self.evidence_file)
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_registration_and_lookup(self):
        record = database.get_evidence_by_id(self.evidence_id)
        self.assertIsNotNone(record)
        self.assertEqual(record[1], "sample.txt")
        self.assertEqual(record[6], "ACTIVE")

    def test_verify_unchanged_file_records_history(self):
        verify_evidence(self.evidence_id)
        self.assertEqual(database.get_verification_history(self.evidence_id)[0][3], "UNCHANGED")

    def test_verify_modified_file_records_history(self):
        self.evidence_file.write_text("changed evidence", encoding="utf-8")
        verify_evidence(self.evidence_id)
        self.assertEqual(database.get_verification_history(self.evidence_id)[0][3], "MODIFIED")

    def test_verify_missing_file_records_history(self):
        self.evidence_file.unlink()
        verify_evidence(self.evidence_id)
        history = database.get_verification_history(self.evidence_id)
        self.assertEqual(history[0][3], "MISSING")
        self.assertIsNone(history[0][2])

    def test_archive_restore_and_permanent_delete(self):
        self.assertEqual(database.delete_evidence_record(self.evidence_id), "DELETED")
        self.assertEqual(database.restore_evidence_record(self.evidence_id), "RESTORED")
        self.assertEqual(database.delete_evidence_record(self.evidence_id), "DELETED")
        self.assertEqual(database.permanently_delete_evidence_record(self.evidence_id), "PERMANENTLY_DELETED")
        self.assertIsNone(database.get_evidence_by_id(self.evidence_id))


if __name__ == "__main__":
    unittest.main()
