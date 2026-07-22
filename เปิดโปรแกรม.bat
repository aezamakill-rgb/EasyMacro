@echo off
cd /d "%~dp0"

rem Already installed? Launch right away.
if exist ".venv\Scripts\pythonw.exe" goto :run

echo ============================================
echo   EasyMacro - First time setup
echo   Installing automatically, please wait...
echo ============================================
echo.

where python >nul 2>nul
if errorlevel 1 goto :nopython
python -c "import sys" >nul 2>nul
if errorlevel 1 goto :nopython

echo [1/2] Creating Python environment...
python -m venv .venv
if not exist ".venv\Scripts\python.exe" (
    echo.
    echo [ERROR] Could not create environment.
    echo Delete the .venv folder and run this file again.
    pause
    exit /b 1
)

echo [2/2] Installing libraries, about 1-2 minutes...
.venv\Scripts\python.exe -m pip install --quiet -r requirements.txt
if errorlevel 1 (
    echo.
    echo [ERROR] Library install failed.
    echo Check your internet connection and run this file again.
    pause
    exit /b 1
)

echo.
echo Setup complete! Starting EasyMacro...

:run
start "" ".venv\Scripts\pythonw.exe" main.py
exit /b 0

:nopython
echo [ERROR] Python not found on this PC.
echo.
echo How to fix:
echo   1. Download Python from https://www.python.org/downloads/
echo   2. During install, tick "Add Python to PATH" before Install Now
echo   3. Then double-click this file again
echo.
pause
exit /b 1
