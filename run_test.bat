@echo off
REM Run style checks and tests on Windows
python -m flake8 .
if %ERRORLEVEL% neq 0 exit /b %ERRORLEVEL%

python -m pytest -q
if %ERRORLEVEL% neq 0 exit /b %ERRORLEVEL%

echo All tests completed successfully.
exit /b 0
