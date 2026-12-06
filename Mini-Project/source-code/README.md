# DEIVS — Digital Evidence Integrity & Verification System

A Python desktop application for registering digital evidence files, recording SHA-256 hashes, checking file integrity, maintaining local verification history, and generating PDF reports.

> **Academic project:** DEIVS is an educational demonstration. It is not a validated forensic acquisition tool or a replacement for formal chain-of-custody procedures.

## Features

- Tkinter graphical interface and a command-line entry point
- SHA-256 hashing with chunked file reads
- SQLite storage for evidence metadata and verification history
- Evidence search, archive, restore, and permanent deletion of archived records
- Verification results for unchanged, modified, missing, and unreadable files
- PDF investigation reports generated with ReportLab
- User-data directory handling for macOS, Windows, and Linux

## Project Modules

| File | Responsibility |
|---|---|
| `gui.py` | Tkinter desktop interface |
| `main.py` | Command-line interface |
| `database.py` | SQLite schema and persistence operations |
| `evidence_manager.py` | Evidence selection and registration |
| `hashing.py` | SHA-256 file hashing |
| `verification.py` | Recalculate hashes and record verification outcomes |
| `report.py` | PDF investigation report generation |
| `app_paths.py` | Persistent application-data and report paths |
| `reset_project.py` | Explicitly confirmed database reset utility |
| `requirements.txt` | Third-party Python dependencies |
| `tests/` | Automated regression tests |

## Requirements

- Python 3.10 or later
- pip
- Tkinter (included with many Python distributions; some Linux distributions package it separately)
- ReportLab (installed from `requirements.txt`)

## Run from This Coursework Repository

From the repository root:

```bash
cd Mini-Project/source-code
python -m venv .venv
```

Activate the environment:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the graphical application:

```bash
python gui.py
```

Launch the command-line application instead:

```bash
python main.py
```

## Run Automated Tests

From the `Mini-Project/source-code` directory, with the virtual environment active:

```bash
python -m unittest discover -s tests -v
```

The tests use temporary directories and temporary SQLite databases. They should not modify the application's real user database or evidence files.

## Data Locations

The application stores its SQLite database in the operating system's application-data location under the `DEIVS` directory. Generated reports are stored in the DEIVS reports directory when no custom output path is supplied.

- **macOS:** `~/Library/Application Support/DEIVS/`
- **Windows:** `%LOCALAPPDATA%\DEIVS\`
- **Linux:** `$XDG_DATA_HOME/DEIVS/`, or `~/.local/share/DEIVS/` when `XDG_DATA_HOME` is not set

Keep independent backups of the database and original evidence. The database stores paths and hashes; it does not preserve a forensic copy of each original file.

## Security and Forensic Limitations

See the [DEIVS static code and security review](SECURITY_REVIEW.md) for reviewed implementation notes, the database-path correction, and recommended follow-up checks.


- A matching digest indicates that the bytes read at verification time match the originally recorded digest. It does not establish provenance or acquisition authenticity.
- The database and its history are local application data, not tamper-proof or cryptographically signed records.
- The application does not implement hardware write-blocking, forensic disk imaging, trusted timestamps, signed audit logs, or a complete chain-of-custody workflow.
- Files may change while being read or between registration and verification. For critical work, use validated acquisition procedures and independently protected records.
- Use DEIVS for coursework and demonstrations, not as the sole basis for real-world forensic conclusions.

## Screenshots

The parent project contains a `screenshots/` folder for genuine screenshots of the running application. See [screenshots guidance](../screenshots/README.md).

## Team

| Name | Contribution |
|---|---|
| Pranav Mohan Agrawal | Software development and code implementation |
| Rujula Jadhav | Presentation (PPT) preparation |
| Swayam Dakare | Project poster design |
| Samruddhi Salunke | Project presentation |

PRNs and other personal details are intentionally not repeated in this technical README.

## Dependencies

The runtime dependency is listed in [requirements.txt](requirements.txt). The automated test suite uses Python's standard-library `unittest` framework.
