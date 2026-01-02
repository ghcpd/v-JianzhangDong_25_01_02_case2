# Project — linting & test automation

Overview
- This change set fixes PEP8 / linting issues across the codebase, adds automated tests and environment scripts, and provides an "auto_test.py" runner.

Files added/modified
- `report.json` — structured list of lint fixes made.
- `requirements.txt` — Python dependencies (pytest, flake8).
- `Dockerfile` — container image that runs the test suite.
- `setup.sh` — quick environment setup for Linux/macOS.
- `run_test.sh` — runs `flake8` and `pytest` (Linux/macOS).
- `run_test.bat` — runs `flake8` and `pytest` (Windows).
- `auto_test.py` — detects environment, runs appropriate test script, logs output to `logs/test_run.log` and writes TEST PASSED/TEST FAILED.
- `tests/` — unit tests for core services.
- Source files — multiple small style fixes (spacing, naming).

Setup
1. Linux / macOS
   - bash setup.sh
2. Windows (PowerShell)
   - python -m venv .venv
   - .\.venv\Scripts\Activate
   - pip install -r requirements.txt

Run tests
- Linux / macOS: `bash run_test.sh`
- Windows: `run_test.bat`

Auto test runner
- `python auto_test.py` — auto-detects OS/Docker, runs tests, writes logs to `logs/test_run.log`.

Logs
- `logs/test_run.log` contains timestamped test output and a final `TEST PASSED` or `TEST FAILED` line.

Notes
- The linting checks are enforced by `flake8` in `run_test` scripts. Fix any flake8 complaints and re-run the tests.
