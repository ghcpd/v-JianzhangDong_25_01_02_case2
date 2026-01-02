# Project — lint & environment automation

Overview
- This repository contains a small in-memory example service and a set of scripts to verify code style and run tests automatically. ✅

Files generated/modified
- `report.json` — structured list of lint/style issues found and fixes applied.
- `tests/` — `test_style.py` (runs `flake8`) and `test_smoke.py` (basic unit tests).
- `requirements.txt` — dependencies for running lint/tests.
- `run_test.sh`, `run_test.bat` — cross-platform test runners.
- `auto_test.py` — detects environment (Windows/Linux/Docker), runs the appropriate test script, and writes `logs/test_run.log` with results.
- `setup.sh` — quick environment setup for Unix-like systems.
- `Dockerfile` — container image that can run the tests.

Quickstart — Linux / macOS
1. ./setup.sh
2. source .venv/bin/activate
3. ./run_test.sh

Quickstart — Windows (PowerShell)
1. python -m venv .venv
2. .\.venv\Scripts\Activate.ps1
3. .\run_test.bat

Automatic test runner
- `python auto_test.py` — auto-detects environment and runs the appropriate test script.
- Logs are appended to `logs/test_run.log`. Look for a final line containing `TEST PASSED` or `TEST FAILED`.

Interpreting results
- `TEST PASSED` — no lint/style issues and all unit tests passed.
- `TEST FAILED` — inspect `logs/test_run.log` for flake8 output or pytest failures.

Notes & tips
- To run only style checks: `flake8 .`
- To run only unit tests: `pytest -q`
