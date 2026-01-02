@echo off
python -m flake8 .
IF %ERRORLEVEL% NEQ 0 EXIT /B %ERRORLEVEL%
python -m pytest -q
EXIT /B %ERRORLEVEL%