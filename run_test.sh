#!/usr/bin/env bash
set -euo pipefail

# run style checks then unit tests
echo "Running flake8..."
flake8 .

echo "Running pytest..."
pytest -q

echo "All tests completed successfully."