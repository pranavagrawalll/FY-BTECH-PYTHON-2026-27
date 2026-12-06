# DEIVS Static Code and Security Review

**Review scope:** Source files in this directory as inspected for this repository improvement. This is a static review, not a formal security assessment or forensic-tool validation.

## Summary

The project has a useful modular structure. The reviewed implementation uses Python's `hashlib.sha256`, chunked binary file reads, SQLite parameter placeholders for the inspected evidence queries, and a local application-data directory.

No claim of forensic-grade security or chain-of-custody assurance should be made on the basis of this review.

## Findings and Actions

| Area | Observation | Assessment / action |
|---|---|---|
| Database path consistency | The CLI reset utility previously opened `evidence.db` relative to the current working directory, while the application uses `app_paths.get_database_path()`. | **Fixed in this change:** reset now targets the shared application database path. |
| SQL query construction | The inspected evidence lookups and writes use parameterized SQL values. | Good practice; continue using placeholders for all user-controlled values. |
| Foreign-key enforcement | The database connection enables SQLite foreign-key enforcement. | Good practice. Keep dependent verification rows deleted before permanent evidence deletion. |
| Hashing | Files are read in binary mode in chunks and hashed with SHA-256. | Appropriate for a basic integrity demonstration; the algorithm alone does not prove provenance or acquisition authenticity. |
| File changes during hashing | A file may be modified while it is being read, or between registration and later verification. | Residual risk. For real forensic work, acquire a controlled forensic copy and use validated procedures and independent records. |
| Record protection | Evidence metadata and verification history are stored in a local SQLite database. | The database is not tamper-evident or signed. A person able to alter the database may alter stored hashes or history. |
| Chain of custody | The application records file details, hashes, and local timestamps, but does not provide independently trusted timestamps, signed audit events, or a complete custody workflow. | Documented limitation; do not describe the application as a forensic chain-of-custody system. |
| Error handling | The hashing helper returns `None` on file I/O errors; the verification flow records an `ERROR` status when hashing fails. | Reasonable for the current scope. Ensure UI and CLI callers continue to distinguish errors from a valid digest. |
| Test coverage | There was no dedicated automated test directory in the inspected source tree. | Added standard-library `unittest` coverage for hashing, database lifecycle, verification outcomes, reset behavior, and PDF generation. |

## Recommended Follow-up

1. Run the new automated tests and review the GitHub Actions results on Linux, macOS, and Windows.
2. Add tests for permission-denied files, very large files, empty files, and files changed during a read.
3. Consider storing UTC timestamps in a documented, consistent format.
4. Consider recording the hash algorithm and application version with each evidence registration if the data model is extended.
5. For any higher-assurance use, protect database backups and audit records independently and use validated acquisition and write-blocking procedures.

## Validation Status

The test suite and CI workflow were added in the repository improvement branch. Their runtime results must be confirmed by the first GitHub Actions execution; this static review does not claim that tests have passed.
