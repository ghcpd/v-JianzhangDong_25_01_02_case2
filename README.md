# Project — linting & test automation

Overview
- This repository contains a small Python service example.
- I fixed code style / linting issues, added type hints, and added automated tests + environment scripts.

Generated files
- `requirements.txt` — Python dependencies (`pytest`, `flake8`).
- `run_test.sh` / `run_test.bat` — run linter and unit tests (Linux/macOS and Windows).
- `setup.sh` — create virtualenv and install dependencies (Linux/macOS).
- `Dockerfile` — containerized test runner.
- `auto_test.py` — detect environment, run corresponding test script, write `logs/test_run.log` with timestamp and final status.
- `tests/` — pytest unit tests that validate functionality.
- `report.json` — structured report of linting issues found & fixes.

Setup

1) Linux / macOS
- ./setup.sh
- source .venv/bin/activate

2) Windows
- python -m venv .venv
- .\.venv\Scripts\Activate.ps1  (PowerShell)
- pip install -r requirements.txt

Run tests

- Linux / macOS: `./run_test.sh`
- Windows: `run_test.bat`
- Docker: `docker build -t project-test . && docker run --rm project-test`

Auto test

- `python auto_test.py` — detects OS/docker, runs tests, writes `logs/test_run.log`.
- The log includes timestamps and a final status line: `TEST PASSED` or `TEST FAILED`.

Logs

- `logs/test_run.log` — test output + timestamps. Check the final status line to determine success.
