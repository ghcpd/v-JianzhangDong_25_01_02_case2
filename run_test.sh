#!/usr/bin/env bash
set -euo pipefail

# Run linter then unit tests. Exit non-zero on failure.
echo "Running flake8..."
python -m flake8 .

echo "Running pytest..."
python -m pytest -q

echo "All tests completed."