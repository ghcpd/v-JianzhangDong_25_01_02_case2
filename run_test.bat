@echo off

REM Test script for Windows

echo Running tests...

REM Run flake8 linting
python -m flake8 --select=E,W,N --exclude .venv .

REM Check exit code
if %errorlevel% equ 0 (
    echo TEST PASSED
) else (
    echo TEST FAILED
)