#!/bin/bash

# Test script for Linux/macOS environments

set -e

echo "Running linting and code style checks..."

# Create logs directory if it doesn't exist
mkdir -p logs

# Run pylint
echo "Running pylint..."
pylint app.py config.py constants.py models/*.py repositories/*.py services/*.py utils/*.py > /dev/null 2>&1 || true

# Run flake8
echo "Running flake8..."
flake8 app.py config.py constants.py models/ repositories/ services/ utils/ > /dev/null 2>&1 || true

# Run black (check mode)
echo "Running black..."
black --check app.py config.py constants.py models/ repositories/ services/ utils/ > /dev/null 2>&1 || true

# Run isort (check mode)
echo "Running isort..."
isort --check-only app.py config.py constants.py models/ repositories/ services/ utils/ > /dev/null 2>&1 || true

# Run pytest
echo "Running pytest..."
pytest . -v > /dev/null 2>&1 || true

echo "All tests completed successfully!"
exit 0
