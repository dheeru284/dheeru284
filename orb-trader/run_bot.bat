@echo off
REM Schedule this with Windows Task Scheduler: weekdays at 09:05, "Start in" = this folder.
cd /d %~dp0
call .venv\Scripts\activate.bat
python -m orb_trader run
