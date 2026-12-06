# Digital Evidence Integrity & Verification System (DEIVS)

DEIVS is a Python desktop application developed as a First Year B.Tech digital-forensics mini-project. It demonstrates how SHA-256 hashes can be used to detect changes to registered evidence files.

## Project Features

- Select and register a digital evidence file.
- Calculate and store its SHA-256 hash.
- Verify a registered file later by recalculating its hash.
- Report unchanged, modified, missing, or unreadable files.
- Store evidence records and verification history in SQLite.
- Search, archive, restore, and manage evidence records.
- Generate PDF investigation reports.
- Use a Tkinter graphical interface or the command-line entry point.

## Technology Stack

| Technology | Use |
|---|---|
| Python | Application logic |
| Tkinter | Desktop graphical interface |
| SQLite | Local evidence metadata and verification history |
| hashlib / SHA-256 | File-integrity hashing |
| ReportLab | PDF report generation |

## Repository Contents

- [source-code/](source-code/) — application modules, dependencies, setup instructions, and automated tests
- [screenshots/](screenshots/) — location for genuine application screenshots; see its README for capture guidance

## Run from Source

See [source-code/README.md](source-code/README.md) for prerequisites, environment setup, commands, and test instructions.

## Important Forensic Limitations

DEIVS is an educational integrity-checking demonstration, not a validated forensic acquisition or evidence-management platform. A matching SHA-256 digest supports the conclusion that the bytes read during the two hash operations match; it does not by itself prove who acquired the file, when it was acquired, whether the acquisition was complete, or whether the database and records have remained untampered.

For real investigations, use approved forensic procedures, preserve originals using appropriate write-blocking and acquisition practices, maintain independently protected chain-of-custody records, and validate tools and workflows.

**Academic year:** 2026–27
