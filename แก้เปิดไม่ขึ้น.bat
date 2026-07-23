@echo off
chcp 65001 >nul
title แก้ปัญหา EasyMacro เปิดไม่ขึ้น
echo.
echo  ================================================================
echo   แก้ปัญหาเปิดโปรแกรมไม่ขึ้น / ขึ้น "Failed to load Python DLL"
echo  ================================================================
echo.
echo  สาเหตุ: เครื่องยังไม่มีตัวช่วยของ Windows (Microsoft Visual C++ Runtime)
echo  กำลังดาวน์โหลดจากเว็บ Microsoft โดยตรง (~25 MB) แล้วติดตั้งให้อัตโนมัติ...
echo.
powershell -NoProfile -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; Invoke-WebRequest -Uri 'https://aka.ms/vs/17/release/vc_redist.x64.exe' -OutFile \"$env:TEMP\vc_redist.x64.exe\""
if not exist "%TEMP%\vc_redist.x64.exe" (
    echo  X ดาวน์โหลดไม่สำเร็จ — เช็คอินเทอร์เน็ตแล้วรันไฟล์นี้ใหม่
    pause
    exit /b 1
)
"%TEMP%\vc_redist.x64.exe" /install /quiet /norestart
echo.
echo  ✅ ติดตั้งเสร็จแล้ว! ลองเปิด EasyMacro.exe อีกครั้งได้เลย
echo.
echo  ถ้ายังเปิดไม่ขึ้นอีก ให้ทำเพิ่ม 2 อย่างนี้:
echo   1. แตกไฟล์ zip ออกมาไว้ในโฟลเดอร์จริงก่อน (อย่าดับเบิลคลิกจากในไฟล์ zip)
echo   2. โปรแกรมกันไวรัสอาจบล็อกอยู่ — เปิด Windows Security ^> Virus ^& threat
echo      protection ^> เพิ่มโฟลเดอร์ EasyMacro เป็นข้อยกเว้น (Exclusions)
echo      แล้วรีสตาร์ทเครื่อง 1 รอบ
echo.
pause
