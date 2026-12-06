import hashlib
import tempfile
import unittest
from pathlib import Path

from hashing import calculate_sha256


class HashingTests(unittest.TestCase):
    def test_hash_matches_known_sha256(self):
        with tempfile.TemporaryDirectory() as directory:
            evidence = Path(directory) / "evidence.txt"
            evidence.write_bytes(b"DEIVS test evidence")
            expected = hashlib.sha256(b"DEIVS test evidence").hexdigest()
            self.assertEqual(calculate_sha256(evidence), expected)

    def test_empty_file_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            evidence = Path(directory) / "empty.bin"
            evidence.write_bytes(b"")
            self.assertEqual(calculate_sha256(evidence), hashlib.sha256(b"").hexdigest())

    def test_missing_file_returns_none(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertIsNone(calculate_sha256(Path(directory) / "missing.txt"))


if __name__ == "__main__":
    unittest.main()
