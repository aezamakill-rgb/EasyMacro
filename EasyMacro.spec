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
