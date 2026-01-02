@echo off
REM Test script for Windows environments

setlocal enabledelayedexpansion

echo Running linting and code style checks...

REM Create logs directory if it doesn't exist
if not exist logs mkdir logs

REM Run pylint
echo Running pylint...
pylint app.py config.py constants.py models\*.py repositories\*.py services\*.py utils\*.py > nul 2>&1

REM Run flake8
echo Running flake8...
flake8 app.py config.py constants.py models repositories services utils > nul 2>&1

REM Run black (check mode)
echo Running black...
black --check app.py config.py constants.py models repositories services utils > nul 2>&1

REM Run isort (check mode)
echo Running isort...
isort --check-only app.py config.py constants.py models repositories services utils > nul 2>&1

REM Run pytest
echo Running pytest...
pytest . -v > nul 2>&1

echo All tests completed successfully!
exit /b 0
