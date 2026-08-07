# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all

datas = [('ViGEmBusSetup.exe', '.')]   # ไฟล์ติดตั้งไดรเวอร์จอย — แถมไปกับ .exe ผู้ใช้ไม่ต้องไปหาโหลดเอง
binaries = []
hiddenimports = []
tmp_ret = collect_all('customtkinter')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
# vgamepad มี DLL ของไดรเวอร์จอยเสมือน (ViGEmClient) ต้องรวมเข้า exe ด้วย
tmp_ret = collect_all('vgamepad')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]
hiddenimports += ['cv2', 'numpy', 'PIL', 'PIL.ImageGrab']

# ---- ฝัง Universal C Runtime ของ Windows เข้าไปด้วย ----
# python313.dll ต้องพึ่ง ucrtbase.dll + api-ms-win-crt-*.dll ซึ่ง PyInstaller ไม่ฝังให้
# (ถือว่าเป็นของที่ Windows มีอยู่แล้ว) — เครื่องที่ Windows ไม่มี/เก่า จะเปิดไม่ขึ้นพร้อม
# ข้อความ "Failed to load Python DLL ... The specified module could not be found"
# ทั้งที่ python313.dll อยู่ครบ (error 126 = ของที่มันต้องพึ่งหาย ไม่ใช่ตัวมันหาย)
# เจอจริง 2026-08-07: ทุกเครื่องของผู้ใช้+เพื่อนเป็นหมด ยกเว้นเครื่องที่ใช้ build เอง
import glob as _glob
import os as _os
_sys32 = _os.path.join(_os.environ.get('SystemRoot', r'C:\Windows'), 'System32')
for _p in (_glob.glob(_os.path.join(_sys32, 'api-ms-win-crt-*.dll'))
           + [_os.path.join(_sys32, 'ucrtbase.dll')]):
    if _os.path.isfile(_p):
        binaries.append((_p, '.'))


a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='EasyMacro',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    # ห้ามเปิด UPX: บีบอัดแล้วแอนตี้ไวรัสมองเป็นของน่าสงสัย + ต้องคลายไฟล์ตอนเปิด
    # ทำให้ตอนแตกไฟล์ลง TEMP ล้มบ่อย (อาการ "Failed to load Python DLL")
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
