@echo off
chcp 65001 >nul
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" "ปล่อยอัพเดท.py"
) else (
    python "ปล่อยอัพเดท.py"
)
pause
