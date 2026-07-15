@echo off
echo Starting Dynamic Wallpaper Service in foreground...
cd /d "%~dp0"
call venv\Scripts\activate.bat
python main.py
pause
