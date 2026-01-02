#!/usr/bin/env bash
# Runs linters and tests (Linux / macOS)
set -eo pipefail
flake8 .
pytest -q
