# -*- coding: utf-8 -*-
"""ปล่อยอัพเดทอัตโนมัติ: คัดลอกไฟล์เข้าโฟลเดอร์ Google Drive (แอป Drive for Desktop)

Drive for Desktop จะอัปโหลดทับไฟล์เดิมแบบ "เวอร์ชันใหม่ของไฟล์เดิม" ให้เอง
ลิงก์/ID ไม่เปลี่ยน — แทนการคลิก "จัดการเวอร์ชัน" มือทุกครั้ง

ลำดับสำคัญ: อัปไฟล์โปรแกรมก่อน แล้วค่อยอัป update.json (ประกาศเวอร์ชัน) เป็นไฟล์สุดท้าย
"""
import json
import os
import re
import shutil
import string
import sys

APP_DIR = os.path.dirname(os.path.abspath(__file__))


def find_drive_folder():
    """หาโฟลเดอร์ EasyMacroUpdate ใน Google Drive for Desktop"""
    names = ("My Drive", "ไดรฟ์ของฉัน")
    cands = []
    for letter in string.ascii_uppercase:
        for name in names:
            cands.append(f"{letter}:\\{name}\\EasyMacroUpdate")
    home = os.path.expanduser("~")
    cands += [os.path.join(home, "Google Drive", "EasyMacroUpdate"),
              os.path.join(home, "GoogleDrive", "EasyMacroUpdate")]
    for p in cands:
        if os.path.isdir(p):
            return p
    return None


def main():
    dst = find_drive_folder()
    if not dst:
        print("❌ ไม่พบโฟลเดอร์ EasyMacroUpdate ของ Google Drive ในเครื่อง")
        print()
        print("ต้องติดตั้งแอป Google Drive for Desktop ก่อน (ครั้งเดียว):")
        print("  1. โหลดจาก https://www.google.com/drive/download/ แล้วติดตั้ง")
        print("  2. ล็อกอินบัญชี aezamakill@gmail.com")
        print("  3. รอซิงค์เสร็จ จะเห็นไดรฟ์ G: (หรือคล้ายกัน) มีโฟลเดอร์ My Drive\\EasyMacroUpdate")
        print("  4. รันไฟล์นี้ใหม่")
        print()
        print("ระหว่างนี้ยังปล่อยแบบมือได้: คลิกขวาไฟล์บน Drive > จัดการเวอร์ชัน > อัปโหลดเวอร์ชันใหม่")
        return 1

    # เช็คเลขเวอร์ชัน 2 ที่ต้องตรงกันก่อนปล่อย
    with open(os.path.join(APP_DIR, "main.py"), encoding="utf-8") as f:
        src = f.read()
    m = re.search(r'APP_VERSION\s*=\s*"([^"]+)"', src)
    app_ver = m.group(1) if m else "?"
    with open(os.path.join(APP_DIR, "update.json"), encoding="utf-8") as f:
        upd = json.load(f)
    if app_ver != upd.get("version"):
        print(f"❌ เลขเวอร์ชันไม่ตรงกัน: main.py = {app_ver} แต่ update.json = {upd.get('version')}")
        print("   แก้ให้ตรงกันก่อน (และอย่าลืมเขียน notes ใน update.json ว่ามีอะไรใหม่)")
        return 1
    # กันปล่อยโค้ดพัง
    compile(src, "main.py", "exec")

    print(f"📦 ปล่อยเวอร์ชัน {app_ver} ไปที่ {dst}")
    ship = ["requirements.txt", "main.py"]
    exe = os.path.join(APP_DIR, "dist", "EasyMacro.exe")
    if os.path.isfile(exe):
        if os.path.getmtime(exe) < os.path.getmtime(os.path.join(APP_DIR, "main.py")):
            print("⚠️ dist\\EasyMacro.exe เก่ากว่า main.py — ถ้าจะแจก exe ให้ build ใหม่ก่อน"
                  " (.venv\\Scripts\\pyinstaller EasyMacro.spec) — รอบนี้ข้าม exe ไป")
        else:
            shutil.copy2(exe, os.path.join(dst, "EasyMacro.exe"))
            print("  ✓ EasyMacro.exe")
    for name in ship:
        shutil.copy2(os.path.join(APP_DIR, name), os.path.join(dst, name))
        print(f"  ✓ {name}")
    # update.json ไปท้ายสุดเสมอ — ประกาศเวอร์ชันหลังไฟล์จริงพร้อมแล้ว
    shutil.copy2(os.path.join(APP_DIR, "update.json"), os.path.join(dst, "update.json"))
    print("  ✓ update.json (ประกาศเวอร์ชัน)")
    print()
    print("✅ เสร็จ! รอไอคอน Google Drive มุมจอซิงค์เสร็จ (เครื่องหมายถูก) แป๊บนึง")
    print("   เครื่องผู้ใช้จะเห็นอัพเดทเองตอนเปิดโปรแกรมครั้งถัดไป")
    return 0


if __name__ == "__main__":
    sys.exit(main())
