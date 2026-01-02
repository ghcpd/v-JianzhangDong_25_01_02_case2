@echo off
REM Runs linters and tests (Windows)
flake8 .
IF %ERRORLEVEL% NEQ 0 EXIT /B %ERRORLEVEL%
pytest -q
EXIT /B %ERRORLEVEL%
