@echo off
cd /d "%~dp0"
py -3 run_experiment.py --models-file selected_models.txt
if errorlevel 1 echo.
pause
