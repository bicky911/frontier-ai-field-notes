@echo off
cd /d "%~dp0"
py -3 run_experiment.py --list-models
if errorlevel 1 echo.
pause
