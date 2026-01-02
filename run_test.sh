#!/usr/bin/env bash
set -euo pipefail

echo "Running flake8..."
python -m flake8 .

echo "Running pytest..."
python -m pytest -q

echo "Tests completed successfully"