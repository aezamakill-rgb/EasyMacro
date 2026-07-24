@echo off
chcp 65001 >nul
cd /d "%~dp0"
title EasyMacro Agent Edition
echo ==============================================
echo    EasyMacro Agent Edition (บอทตัวใหม่)
echo ==============================================
echo.
echo   [1] โหมดดูเฉยๆ (shadow) - อ่านจอ+คิด แต่ไม่แตะเม้าส์/คีย์  ปลอดภัย
echo   [2] เล่นจริง (live)     - บอทคุมตัวละครจริง  ใช้ไอดีเทสเท่านั้น!
echo   [3] เทสระบบ (selftest)  - จำลองทั้งหมด ไม่ต้องเปิดเกม
echo.
echo   หยุดได้ทุกเมื่อ: กดปุ่ม END (หยุดฉุกเฉิน) หรือ Ctrl+C ในหน้าต่างนี้
echo.
set /p mode=เลือกโหมด (1/2/3):
if "%mode%"=="1" ".venv\Scripts\python.exe" run_agents.py --shadow
if "%mode%"=="2" ".venv\Scripts\python.exe" run_agents.py --live
if "%mode%"=="3" ".venv\Scripts\python.exe" run_agents.py --selftest
echo.
pause
