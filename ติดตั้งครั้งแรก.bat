@echo off
cd /d "%~dp0"
echo ============================================
echo   EasyMacro - First time setup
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
echo ============================================
echo   Setup complete!
echo   Now double-click the launcher .bat file
echo ============================================
pause
exit /b 0

:nopython
echo [ERROR] Python not found on this PC.
echo.
echo How to fix:
echo   1. Download Python from https://www.python.org/downloads/
echo   2. During install, tick "Add Python to PATH" before Install Now
echo   3. Then run this file again
echo.
pause
exit /b 1
