#!/bin/bash

# Test script for Linux/macOS

echo "Running tests..."

# Run flake8 linting
python -m flake8 --select=E,W,N --exclude .venv .

# Check exit code
if [ $? -eq 0 ]; then
    echo "TEST PASSED"
else
    echo "TEST FAILED"
fi