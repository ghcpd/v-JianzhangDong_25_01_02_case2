@echo off
REM Run flake8 and pytest on Windows
python -m flake8 .
if ERRORLEVEL 1 (
  echo Flake8 failed
  exit /b 1
)
python -m pytest -q
if ERRORLEVEL 1 (
  echo Pytest failed
  exit /b 1
)
echo All tests completed.
exit /b 0