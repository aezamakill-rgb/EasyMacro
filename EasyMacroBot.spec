# -*- mode: python ; coding: utf-8 -*-
# บอทตัวใหม่ (Agent Edition) — GUI จาก agent_gui.py มี PIN gate ในตัว
from PyInstaller.utils.hooks import collect_all, collect_submodules

datas = []
binaries = []
hiddenimports = []
tmp_ret = collect_all('customtkinter')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]

# agents ทุกตัว (perception/testing ถูก lazy import) + โมดูลระดับบนที่ import แบบ dynamic
hiddenimports += collect_submodules('agents')
hiddenimports += ['main', 'level_ocr', 'agent_auth', 'calibrate_level']
# ไลบรารีที่ execution/perception/main โหลด lazy ตอน live
hiddenimports += ['cv2', 'numpy', 'PIL', 'PIL.ImageGrab',
                  'pydirectinput', 'pynput', 'pynput.keyboard', 'pynput.mouse']


a = Analysis(
    ['agent_gui.py'],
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
    name='EasyMacroBot',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
