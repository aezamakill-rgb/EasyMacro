# -*- coding: utf-8 -*-
"""
EasyMacro — โปรแกรมมาโครช่วยเล่นเกม
ควบคุมคีย์บอร์ดและเม้าส์อัตโนมัติ UI ภาษาไทย ตั้งค่าง่าย

ปุ่มลัด (ใช้ได้ทุกที่ แม้อยู่ในเกม) — ตั้งเองได้ที่แท็บ ⚙️ ปุ่มลัด:
  ค่าเริ่มต้น  F6 = ออโต้คลิก, F7 = กดปุ่มรัว, F8 = บันทึกมาโคร,
              F9 = เล่นมาโคร, F10 = กดบัพ, F11 = เดินออโต้ (WASD),
              F12 = เฝ้าจุดยืน (มาร์คจุดจากแผนที่ในเกม เดินกลับจุดเดิมอัตโนมัติ)
  🌾 ฟาร์มมอน = อ่านจุดแดงบนแผนที่ เดินเข้าหามอน + ตีอัตโนมัติ
              เลี่ยงจุดสีฟ้า (วาร์ปไปแมพอื่น) อัตโนมัติ — ไม่เดินเข้า เข้าใกล้แล้วถอยเอง
              สกิลเลือกได้ 2 แบบ: AOE กดเลย / เล็งตัว (เม้าส์ชี้มอนก่อนกด ไม่คลิก)
              มีโหมด 👁 ทดสอบการมองเห็น ดูภาพสดว่าบอทจับจุดมอน/วาร์ปติดไหม + ปรับความไวจับสีได้
              กันจับไอคอน UI บนแผนที่เป็นมอนปลอม + แผนที่ว่างจะเดินลาดตระเวนหามอนเอง
              ตามวงฟ้าตัวผู้เล่นบนแผนที่ (แมพแผนที่นิ่ง/หนีบขอบ ตัวเราไม่อยู่กลางกรอบก็ฟาร์มถูก)
              รู้ตัวเมื่อมองไม่เห็นแผนที่ (หลุดจากเกม/แผนที่ถูกปิด) — หยุดกดปุ่มรอจนกว่าจะเห็น
  ☠️ ตายเกิดใหม่ = แท็บแยก: เฝ้าตาย กดเกิดใหม่ในเมือง แล้วกลับจุดฟาร์ม
              เกิดใหม่คนละแมพ = อัดมาโครวาร์ปไว้ (เปิดแผนที่→คลิกโซน→วาร์ป) ระบบเล่นซ้ำให้
              เกิดใหม่จุดเดิม = เดินกลับจุดฟาร์มที่มาร์คไว้ (เทียบวงฟ้าบนแผนที่)
              ทำงานคู่กับฟาร์มได้ (คนละระบบ) — มีกันลูปตายซ้ำถี่เกิน 5 ครั้ง/นาที
  🎯 เล็งมอน = แท็บแยก: เม้าส์เล็งชี้มอนอย่างเดียว (เรากดสกิลเอง) เล็ง 2 ชั้นแม่นและไว
  📍 เฝ้าจุดยืน = จำตำแหน่งวงฟ้าตัวเราบนแผนที่ขวาบน (ซูมแผนที่ใกล้สุดยิ่งแม่น)
              หลุดจุดเดินกลับอัตโนมัติ — แมพแผนที่นิ่ง/เลื่อนตามตัว รองรับทั้งคู่
  💚 ฮีลเลือด = แท็บแยก: เฝ้าแถบเลือดเขียวมุมซ้ายบนตลอดเวลา (เล่นเอง/ฟาร์มก็ได้)
              ตั้งได้ 3 ชุด (เกณฑ์% + ปุ่ม + คูลดาวน์ ต่อชุด) เลือดต่ำกว่าเกณฑ์ชุดไหนกดปุ่มชุดนั้น
              ตอนฟาร์ม: เลือดต่ำ = หยุดเดิน/ตี ไปกดฮีลก่อนเสมอ (ใช้ค่าชุดเดียวกัน)
              เริ่มฟาร์ม/เฝ้าจุดยืนแล้วโปรแกรมดึงหน้าต่างเกมขึ้นมาโฟกัสให้เอง
  🎛 ปุ่มรวม = ตั้งปุ่มเองได้ 1 ปุ่ม เริ่ม/หยุดหลายฟังก์ชันที่เลือกไว้พร้อมกัน
  รองรับปุ่มคีย์บอร์ดทุกปุ่ม (รวมปุ่มพิเศษ เช่น Numpad, ปุ่ม Media)
  และปุ่มเม้าส์ (ปุ่มกลาง / ปุ่มข้าง X1, X2)

ปุ่มหยุดเล่นมาโคร (ค่าเริ่มต้น F9) เป็นปุ่มหยุดฉุกเฉิน — กดแล้วหยุดทุกการทำงานทันที

ระบบอัพเดทออนไลน์: เช็คเวอร์ชันใหม่จากอินเทอร์เน็ตอัตโนมัติตอนเปิดโปรแกรม
และกดตรวจสอบเองได้ที่แท็บ ⚙️ ปุ่มลัด (ดูวิธีปล่อยอัพเดทใน วิธีปล่อยอัพเดท.md)
"""

import ctypes
import ctypes.wintypes
import json
import os
import random
import subprocess
import sys
import tempfile
import threading
import time
import tkinter as tk
import urllib.parse
import urllib.request

import customtkinter as ctk
import pydirectinput
from pynput import keyboard, mouse
from pynput.keyboard import Key, KeyCode
from pynput.mouse import Button, Controller as MouseController

pydirectinput.PAUSE = 0
pydirectinput.FAILSAFE = False

# ตอนแพ็คเป็น .exe ให้เก็บไฟล์ config ไว้ข้างๆ ตัว .exe ไม่ใช่โฟลเดอร์ชั่วคราว
if getattr(sys, "frozen", False):
    APP_DIR = os.path.dirname(sys.executable)
else:
    APP_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(APP_DIR, "config.json")
MACRO_FILE = os.path.join(APP_DIR, "macro.json")
WARP_MACRO_FILE = os.path.join(APP_DIR, "warp_macro.json")   # มาโครวาร์ปกลับจุดฟาร์ม
CHANNEL_MACRO_FILE = os.path.join(APP_DIR, "channel_macro.json")   # มาโครเปลี่ยนห้อง/แชนแนล

# ================================ ระบบอัพเดทออนไลน์ ================================
APP_VERSION = "1.20.2"
# เครดิตผู้พัฒนา (นามปากกา)
DEV_CREDIT = "พัฒนาโดย AheZaMaKill · ศิษย์อาจารย์ Pegasusz"
# ที่อยู่ไฟล์ข้อมูลเวอร์ชันล่าสุด — อยู่บน Google Drive (โฟลเดอร์ EasyMacroUpdate)
# ปล่อยอัพเดทโดยอัปโหลดไฟล์ทับผ่าน "จัดการเวอร์ชัน" เท่านั้น ลิงก์จะได้ไม่เปลี่ยน
UPDATE_URL = "https://drive.google.com/uc?export=download&id=1ufTtQRDRFqSmWl7GjsebN01gcwCQSCDn"


def _version_tuple(v):
    """แปลงข้อความเวอร์ชัน เช่น "1.2.3" เป็น (1, 2, 3) ไว้เทียบว่าอันไหนใหม่กว่า"""
    parts = []
    for p in str(v).strip().lstrip("vV").split("."):
        try:
            parts.append(int(p))
        except ValueError:
            parts.append(0)
    return tuple(parts) if parts else (0,)


def _http_get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": "EasyMacro-Updater"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read()
    # Google Drive: ไฟล์ใหญ่ (เช่น .exe) จะเจอหน้า HTML ยืนยันสแกนไวรัสก่อน —
    # แกะฟอร์มในหน้านั้นแล้วตามลิงก์ดาวน์โหลดจริงต่อให้เอง
    if "drive.google" in url and data[:200].lstrip()[:1] == b"<":
        import re
        html = data.decode("utf-8", "replace")
        m = re.search(r'<form[^>]+action="([^"]+)"', html)
        action = m.group(1).replace("&amp;", "&") if m else ""
        if not action.startswith("http") or "signin" in action or "accounts.google" in action:
            # เจอหน้าให้ล็อกอิน = ไฟล์ไม่ได้เปิดสาธารณะ (ไม่ใช่หน้ายืนยันสแกนไวรัส)
            raise RuntimeError("Google Drive ไม่ให้โหลดไฟล์ — เช็คว่าแชร์แบบ 'ทุกคนที่มีลิงก์' แล้ว")
        params = dict(re.findall(r'name="([^"]+)"\s+value="([^"]*)"', html))
        real = action + ("&" if "?" in action else "?") + urllib.parse.urlencode(params)
        req = urllib.request.Request(real, headers={"User-Agent": "EasyMacro-Updater"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read()
        if data[:200].lstrip()[:1] == b"<":
            # ยังได้หน้าเว็บกลับมาอีก = ไฟล์ไม่เปิดสาธารณะ (เจอหน้า login)
            raise RuntimeError("Google Drive ไม่ให้โหลดไฟล์ — เช็คว่าแชร์แบบ 'ทุกคนที่มีลิงก์' แล้ว")
    return data


def fetch_update_info():
    """อ่าน update.json จากเน็ต — ถ้ามีเวอร์ชันใหม่กว่าคืนข้อมูลมา ไม่มีคืน None"""
    info = json.loads(_http_get(UPDATE_URL, timeout=15).decode("utf-8"))
    if _version_tuple(info.get("version", "0")) > _version_tuple(APP_VERSION):
        return info
    return None


# ======================= ข้อมูลเกม SpiritVale (แท็บ Data) =======================
# ดึงสดจากเว็บ spiritvale.info แล้วแสดงในโปรแกรม (ไม่ต้องเปิดหน้าเว็บ)
# วิธีดึงที่ทนสุด: อ่านค่า data-page ที่ฝังใน HTML (Inertia SSR) แล้วแกะ JSON
# — ไม่ต้องพึ่ง X-Inertia-Version ที่เปลี่ยนทุกครั้งที่เว็บรีดีพลอย
SHOW_DATA_TAB = False   # ซ่อนแท็บ Data ไว้ก่อน (หน่วง+ข้อมูลยังไม่ดีพอ) เปิดกลับ = True
SPIRITVALE_BASE = "https://spiritvale.info"

# (คีย์, ป้ายไทย, path, prop key ใน JSON, ชนิดรูป)
# ชนิดรูป: "item"=item-{icon}, "skill"=skill-{icon}, "asis"={icon}, None=ไม่มีรูป
GAME_CATEGORIES = [
    ("monsters",    "👹 มอนสเตอร์",   "/monsters",    "monsters",      None),
    ("equipment",   "⚔️ อุปกรณ์",     "/equipment",   "equipmentList", "item"),
    ("skills",      "✨ สกิล",         "/skills",      "skills",        "skill"),
    ("cards",       "🃏 การ์ด",        "/cards",       "cards",         "asis"),
    ("gems",        "💎 เจ็ม",         "/gems",        "gems",          "asis"),
    ("materials",   "🧪 วัตถุดิบ",     "/materials",   "materials",     "item"),
    ("consumables", "🍔 ของใช้",       "/consumables", "consumables",   "item"),
    ("artifacts",   "🏺 อาร์ติแฟกต์",  "/artifacts",   "artifacts",     None),
]

# แปลศัพท์ที่พบบ่อยเป็นไทย (ชื่อ/คำอธิบายไอเทมคงเป็นอังกฤษตามในเกม)
ELEMENT_TH = {
    "Fire": "ไฟ", "Water": "น้ำ", "Wind": "ลม", "Earth": "ดิน", "Light": "แสง",
    "Dark": "มืด", "Undead": "อันเดด", "Poison": "พิษ", "Ice": "น้ำแข็ง",
    "Thunder": "สายฟ้า", "Neutral": "ไร้ธาตุ", "Holy": "ศักดิ์สิทธิ์",
    "None": "-", "Nature": "ธรรมชาติ",
}


def _spiritvale_data_page(path, timeout=30):
    """ดึงหน้า SpiritVale แล้วแกะ JSON ที่ฝังใน data-page (Inertia SSR)"""
    import re
    import html as _html
    req = urllib.request.Request(SPIRITVALE_BASE + path,
                                 headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8", "replace")
    m = re.search(r'data-page="([^"]*)"', raw)
    if not m:
        raise RuntimeError("อ่านข้อมูลจากเว็บไม่ได้ (โครงสร้างเว็บอาจเปลี่ยน)")
    return json.loads(_html.unescape(m.group(1)))


def _game_cache_dir():
    d = os.path.join(APP_DIR, "gamedata_cache")
    try:
        os.makedirs(d, exist_ok=True)
    except OSError:
        pass
    return d


def fetch_game_category(cat, path, propkey, max_age=86400):
    """คืน list ข้อมูลของหมวด — แคชลงไฟล์ ใช้ต่อได้แม้ออฟไลน์หลังโหลดครั้งแรก
    max_age=0 = บังคับโหลดสด"""
    cache = os.path.join(_game_cache_dir(), f"{cat}.json")
    if max_age > 0 and os.path.exists(cache):
        try:
            if time.time() - os.path.getmtime(cache) < max_age:
                with open(cache, encoding="utf-8") as f:
                    rows = json.load(f)
                if rows:
                    return rows
        except Exception:
            pass
    try:
        d = _spiritvale_data_page(path)
        rows = d.get("props", {}).get(propkey, [])
        if rows:
            try:
                with open(cache, "w", encoding="utf-8") as f:
                    json.dump(rows, f, ensure_ascii=False)
            except OSError:
                pass
            return rows
        return []
    except Exception:
        # โหลดสดไม่ได้ (เน็ตล่ม/เว็บล่ม) — ใช้แคชเก่าถ้ามี
        if os.path.exists(cache):
            try:
                with open(cache, encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        raise


def game_icon_url(icon, kind):
    """สร้าง URL รูปไอคอนตามชนิดหมวด"""
    if not icon or not kind:
        return None
    if kind == "skill":
        name = "skill-" + icon
    elif kind == "item":
        name = icon if str(icon).startswith("item-") else "item-" + icon
    elif kind == "asis":
        name = icon
    else:
        return None
    return f"{SPIRITVALE_BASE}/content/game/icons/{name}.webp"


def fetch_game_icon(icon, kind, timeout=15):
    """ดาวน์โหลด+แคชรูป webp คืน path ไฟล์ในเครื่อง (หรือ None ถ้าไม่มี)"""
    url = game_icon_url(icon, kind)
    if not url:
        return None
    safe = "".join(c for c in f"{kind}-{icon}" if c.isalnum() or c in "-_")[:90]
    fp = os.path.join(_game_cache_dir(), safe + ".webp")
    try:
        if os.path.exists(fp) and os.path.getsize(fp) > 0:
            return fp
    except OSError:
        pass
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            b = resp.read()
        # ยืนยันว่าเป็นไฟล์ webp จริง (ขึ้นต้น RIFF....WEBP) ไม่ใช่หน้า 404
        if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
            with open(fp, "wb") as f:
                f.write(b)
            return fp
    except Exception:
        pass
    return None


# สีหลักของธีม
GREEN = "#2fa572"
RED = "#e05555"
ORANGE = "#e8a33d"
GRAY = "#8a8a8a"

# แปลงปุ่มพิเศษของ pynput -> ชื่อปุ่มของ pydirectinput
SPECIAL_KEYS = {
    Key.space: "space", Key.enter: "enter", Key.tab: "tab", Key.esc: "esc",
    Key.shift: "shift", Key.shift_r: "shiftright", Key.ctrl_l: "ctrl",
    Key.ctrl_r: "ctrlright", Key.alt_l: "alt", Key.alt_r: "altright",
    Key.backspace: "backspace", Key.delete: "delete", Key.insert: "insert",
    Key.home: "home", Key.end: "end", Key.page_up: "pageup",
    Key.page_down: "pagedown", Key.up: "up", Key.down: "down",
    Key.left: "left", Key.right: "right", Key.caps_lock: "capslock",
    **{getattr(Key, f"f{i}"): f"f{i}" for i in range(1, 13)},
}


def pynput_to_name(key):
    """แปลง key ของ pynput เป็นชื่อปุ่มที่ pydirectinput เข้าใจ"""
    if isinstance(key, KeyCode):
        if key.char:
            return key.char.lower()
        # ปุ่มตัวเลข numpad หรือปุ่มที่อ่าน char ไม่ได้
        if key.vk and 96 <= key.vk <= 105:
            return f"num{key.vk - 96}"
        return None
    return SPECIAL_KEYS.get(key)


# ================================ ระบบปุ่มลัดตั้งเองได้ ================================
# รหัสปุ่มลัดเก็บเป็นข้อความ:  "key:<ชื่อปุ่มพิเศษ>"  /  "vk:<รหัสปุ่ม>"  /  "mouse:<ปุ่มเม้าส์>"
# ปุ่มตัวอักษร/ตัวเลขเก็บเป็น vk (รหัสปุ่มจริงบนคีย์บอร์ด) จะได้ไม่เพี้ยนตอนสลับภาษาไทย/อังกฤษ

HOTKEY_ACTIONS = [
    ("clicker", "🖱️ ออโต้คลิก"),
    ("spammer", "⌨️ กดปุ่มรัว"),
    ("record", "⏺ บันทึกมาโคร"),
    ("play", "▶ เล่นมาโคร"),
    ("buff", "⏰ กดบัพ"),
    ("walk", "🚶 เดินออโต้"),
    ("anchor", "📍 เฝ้าจุดยืน"),
    ("aim", "🌾 ฟาร์มมอน"),
    ("point", "🎯 เล็งมอน"),
    ("revive", "☠️ ตายเกิดใหม่"),
    ("heal", "💚 ฮีลเลือด"),
    ("combo", "🎛 ปุ่มรวม"),
]
DEFAULT_HOTKEYS = {"clicker": "key:f6", "spammer": "key:f7", "record": "key:f8",
                   "play": "key:f9", "buff": "key:f10", "walk": "key:f11",
                   "anchor": "key:f12", "aim": None, "point": None, "revive": None,
                   "heal": None, "combo": None}

# ฟังก์ชันที่ปุ่มรวมเลือกควบคุมได้ (action -> ชื่อสั้นบนช่องติ๊ก)
COMBO_CHOICES = [("clicker", "คลิก"), ("spammer", "กดรัว"), ("buff", "บัพ"),
                 ("play", "มาโคร"), ("walk", "เดิน"), ("anchor", "จุดยืน"),
                 ("aim", "ฟาร์ม"), ("point", "เล็ง"), ("revive", "เกิดใหม่"),
                 ("heal", "ฮีล")]

MONSTER_FILE_PREFIX = "monster_"   # ชื่อไฟล์ภาพมอนที่บันทึกไว้ข้างๆ โปรแกรม


class _AimStop(Exception):
    """หน้าต่างเกมหายไประหว่างเล็งมอน — ใช้จบลูปเล็งอย่างสะอาด"""

# รูปแบบการเดินด้วย WASD — ทุกแบบออกแบบให้สมมาตร เดินครบรอบแล้วกลับมาจุดกึ่งกลางเสมอ
# แต่ละช่วง = (ปุ่มที่กดค้างพร้อมกัน)  กดทีละช่วงนานเท่ากัน
WALK_PATTERNS = {
    # วงกลม: เดิน 8 ทิศรอบตัว (แปดเหลี่ยม) ทิศละเท่ากัน ผลรวมการเดิน = ศูนย์ กลับจุดเดิม
    "⭕ วงกลม": [("w",), ("w", "d"), ("d",), ("s", "d"),
                ("s",), ("s", "a"), ("a",), ("w", "a")],
    # เส้นตรง: เดินขึ้น-กลับ แล้วเดินลง-กลับ ผ่านจุดกึ่งกลางทั้งสองฝั่ง
    "➖ เส้นตรง": [("w",), ("s",), ("s",), ("w",)],
    # บวก: เดินออกทีละแขน (บน ขวา ล่าง ซ้าย) แล้วเดินกลับจุดกึ่งกลางทุกแขน
    "➕ บวก": [("w",), ("s",), ("d",), ("a",),
              ("s",), ("w",), ("a",), ("d",)],
    # กรอบสี่เหลี่ยม: เดินตามขอบสี่เหลี่ยมรอบจุดตั้งต้น (จุดที่ยืน = มุมซ้ายล่าง) ครบรอบกลับจุดเดิม
    "⬛ สี่เหลี่ยม": [("w",), ("d",), ("s",), ("a",)],
    # ตัวแอล: เดินขึ้นแล้วเลี้ยวขวาเป็นรูป L จากนั้นเดินย้อนเส้นทางเดิมกลับจุดตั้งต้น
    "📐 ตัวแอล": [("w",), ("d",), ("a",), ("s",)],
    # สุ่มเดิน: ไม่มีเส้นทางตายตัว — สุ่มทิศใหม่ทุกรอบใน _random_walk_cycle
    # แต่ทุกรอบเดินย้อนเส้นทางเดิมกลับมาจุดตั้งต้นก่อนเริ่มรอบใหม่เสมอ
    "🎲 สุ่มเดิน": None,
}


def _random_walk_cycle():
    """สุ่มเส้นทางเดิน 1 รอบ: ออกเดินแบบไม่มีทิศทาง 3-5 ช่วง (8 ทิศ) แล้วเดินย้อน
    เส้นทางเดิมทีละช่วงกลับถึงจุดตั้งต้น — ผลรวมการเดิน = ศูนย์ กลับจุดเดิมเสมอ"""
    dirs = [("w",), ("w", "d"), ("d",), ("s", "d"),
            ("s",), ("s", "a"), ("a",), ("w", "a")]
    out = [random.choice(dirs) for _ in range(random.randint(3, 5))]
    opp = {"w": "s", "s": "w", "a": "d", "d": "a"}
    back = [tuple(opp[k] for k in keys) for keys in reversed(out)]
    return out + back


def _minimap_shift(ref, cur):
    """เทียบภาพแผนที่ 2 ภาพ (ขาวดำขนาดเท่ากัน) ว่าภาพใหม่เลื่อนจากภาพอ้างอิงกี่พิกเซล

    ใช้เทคนิค phase correlation: แผนที่ในเกมหมุนตามตัวละคร (ตัวเราอยู่กลางเสมอ)
    พอเราเดิน พื้นหลังแผนที่จะเลื่อน ทิศที่พื้นหลังเลื่อน = ทิศที่ต้องเดินกลับพอดี
    คืนค่า (dx, dy) เป็นพิกเซล: บวก = ขวา/ลง, ลบ = ซ้าย/ขึ้น
    """
    import numpy as np
    a = np.asarray(ref, dtype=float).copy()
    b = np.asarray(cur, dtype=float).copy()
    h, w = a.shape
    # ปิดไอคอนตัวเราตรงกลางแผนที่ — มันอยู่กลางเหมือนกันทุกภาพ ถ้าไม่ปิดจะลวงผลว่าไม่ขยับ
    m = max(6, min(h, w) // 8)
    cy, cx = h // 2, w // 2
    a[cy - m:cy + m, cx - m:cx + m] = a.mean()
    b[cy - m:cy + m, cx - m:cx + m] = b.mean()
    # ขอบภาพจางลงด้วย Hanning window กันกรอบแผนที่ (ซึ่งอยู่นิ่งตลอด) มากวนผล
    win = np.outer(np.hanning(h), np.hanning(w))
    fa = np.fft.fft2((a - a.mean()) * win)
    fb = np.fft.fft2((b - b.mean()) * win)
    r = fb * np.conj(fa)
    corr = np.abs(np.fft.ifft2(r / (np.abs(r) + 1e-9)))
    dy, dx = np.unravel_index(int(np.argmax(corr)), corr.shape)
    if dy > h // 2:
        dy -= h
    if dx > w // 2:
        dx -= w
    return int(dx), int(dy)


# ==================== ส่งปุ่มเข้าเกมโดยตรง (ไม่กวนหน้าต่างอื่น) ====================
# ยิงข้อความ WM_KEYDOWN/WM_KEYUP เข้า "หน้าต่างเกมโดยเฉพาะ" ผ่าน Win32 PostMessage
# ทำให้เกมได้รับปุ่มโดยที่เราไปพิมพ์/เล่นอย่างอื่นได้ — ใช้ได้กับหลายเกมแต่ไม่ทุกเกม
# (เกมที่อ่านปุ่มแบบ raw input / GetAsyncKeyState จะไม่รับข้อความแบบนี้)

_user32 = ctypes.windll.user32
# ประกาศชนิดตัวแปรให้ครบ — ไม่งั้น ctypes จะตัดค่า HWND/LPARAM แบบ 64-bit จนส่งผิดหน้าต่าง
_user32.PostMessageW.argtypes = [ctypes.wintypes.HWND, ctypes.c_uint,
                                 ctypes.wintypes.WPARAM, ctypes.wintypes.LPARAM]
_user32.PostMessageW.restype = ctypes.wintypes.BOOL
_user32.IsWindow.argtypes = [ctypes.wintypes.HWND]
_user32.ScreenToClient.argtypes = [ctypes.wintypes.HWND,
                                   ctypes.POINTER(ctypes.wintypes.POINT)]
_user32.MapVirtualKeyW.argtypes = [ctypes.c_uint, ctypes.c_uint]
_user32.MapVirtualKeyW.restype = ctypes.c_uint
_user32.SetForegroundWindow.argtypes = [ctypes.wintypes.HWND]
_user32.ShowWindow.argtypes = [ctypes.wintypes.HWND, ctypes.c_int]
_user32.IsIconic.argtypes = [ctypes.wintypes.HWND]


def focus_window(hwnd):
    """ดึงหน้าต่างขึ้นมาโฟกัส (เผื่อถูกย่ออยู่ก็เด้งกลับมา) — คืน True ถ้าสั่งได้"""
    if not _user32.IsWindow(hwnd):
        return False
    if _user32.IsIconic(hwnd):
        _user32.ShowWindow(hwnd, 9)          # SW_RESTORE
    # แตะปุ่ม ALT หลอก 1 ที — ปลดล็อกกฎของ Windows ที่ห้ามโปรแกรมเบื้องหลังแย่ง foreground
    _user32.keybd_event(0x12, 0, 0, 0)
    ok = bool(_user32.SetForegroundWindow(hwnd))
    _user32.keybd_event(0x12, 0, 2, 0)       # KEYEVENTF_KEYUP
    return ok


def window_center(hwnd):
    """พิกัดหน้าจอของจุดกลางพื้นที่หน้าต่าง (= ตำแหน่งตัวละครในเกมส่วนใหญ่) หรือ None"""
    if not _user32.IsWindow(hwnd):
        return None
    rect = ctypes.wintypes.RECT()
    if not _user32.GetClientRect(hwnd, ctypes.byref(rect)):
        return None
    pt = ctypes.wintypes.POINT((rect.right - rect.left) // 2,
                               (rect.bottom - rect.top) // 2)
    _user32.ClientToScreen(hwnd, ctypes.byref(pt))
    return int(pt.x), int(pt.y)


def window_origin(hwnd):
    """พิกัดจอของมุมซ้ายบนพื้นที่หน้าต่าง (client area) หรือ (0, 0) ถ้าไม่มีหน้าต่าง"""
    if not (hwnd and _user32.IsWindow(hwnd)):
        return (0, 0)
    pt = ctypes.wintypes.POINT(0, 0)
    _user32.ClientToScreen(hwnd, ctypes.byref(pt))
    return int(pt.x), int(pt.y)


def _axis_of(d):
    """แกนของทิศเดิน: ซ้าย/ขวา = x, บน/ล่าง = y"""
    return "x" if d in ("left", "right") else "y"


def calibrate_aim_scale(region, center, status=lambda s: None, hwnd=None, stop=None):
    """จูนการเล็งอัตโนมัติ: สั่งตัวละครเดินสั้นๆ (ขวา-กลับ, ลง-กลับ) แล้ววัด 2 อย่าง

    1) ทิศ: กด d/s แล้วพื้นหลังแผนที่เลื่อนไปทางไหน -> ได้แกนของจอบนแผนที่
       (วัดจากเกมจริง: แผนที่หมุนเอียงเทียบทิศเดินได้ ไม่ใช่แค่สลับซ้ายขวา
       ต้องใช้เมทริกซ์หมุนเต็มรูป) — วัดจากแผนที่ล้วนๆ ผลนิ่งเชื่อถือได้
    2) ซูม: ฉากพื้นข้างตัว (เลี่ยงตัวละคร+เงา+UI ที่อยู่นิ่งกลางจอ) เลื่อนกี่ px
       ต่อแผนที่ 1px — เกมมุมกล้อง 3D ค่านี้แกว่งตามตำแหน่งจอ (parallax)
       เก็บหลายจุดหลายขาแล้วใช้ค่ากลาง วัดไม่ได้เลยก็ใช้ค่าประมาณ 6

    คืนเมทริกซ์แปลงแผนที่🡒จอ {"m00","m01","m10","m11","k"}:
      จอx = กลางจอx + m00*แผนที่x + m01*แผนที่y   (แผนที่ x,y = offset จากกลางแผนที่)
      จอy = กลางจอy + m10*แผนที่x + m11*แผนที่y
    หรือ None ถ้าวัดทิศไม่ได้ (ตัวละครติดกำแพง/ไม่ขยับ)
    """
    import numpy as np
    from PIL import ImageGrab
    P = 170
    offs = ((-520, 0), (520, 0), (0, -380))   # แพทช์พื้นซ้าย/ขวา/เหนือตัวละคร
    boxes = [(center[0] + dx - P, center[1] + dy - P,
              center[0] + dx + P, center[1] + dy + P) for dx, dy in offs]
    ks = []

    def snap():
        c = grab_bgr(tuple(region))
        m = np.asarray(c, dtype=float).mean(axis=2)
        ss = [np.asarray(ImageGrab.grab(bbox=b).convert("L"), dtype=float) for b in boxes]
        return m, ss, find_player_dot(c)

    def leg(key, dur=0.6):
        """เดิน 1 ขา คืน (เวกเตอร์การขยับของตัวเราบนแผนที่, ระยะ)

        วัดจากเกมจริง แผนที่มี 2 แบบ: เลื่อนตามตัวเรา (พื้นหลังเลื่อนสวนทาง)
        กับแผนที่นิ่ง/หนีบขอบ (วงผู้เล่นเลื่อนตรงๆ พื้นหลังไม่ขยับ) — เอาวงผู้เล่น
        เป็นหลักเพราะตรงกว่า พื้นหลังเป็นตัวสำรอง"""
        if hwnd:
            focus_window(hwnd)   # กันโฟกัสหลุดระหว่างจูน — ปุ่มต้องลงเกมทุกขา
            time.sleep(0.15)
        m0, s0, p0 = snap()
        pydirectinput.keyDown(key)
        time.sleep(dur)
        pydirectinput.keyUp(key)
        time.sleep(0.5)   # รอตัวละคร/กล้องหยุดนิ่งก่อนแคปวัด
        m1, s1, p1 = snap()
        mv, mvlen = (0.0, 0.0), 0.0
        if p0 and p1:
            dd = (p1[0] - p0[0], p1[1] - p0[1])
            dlen = (dd[0] ** 2 + dd[1] ** 2) ** 0.5
            if dlen >= 4:
                mv, mvlen = dd, dlen
        if mvlen < 4:
            md = _minimap_shift(m0, m1)
            mlen = (md[0] ** 2 + md[1] ** 2) ** 0.5
            if mlen >= 4:
                mv, mvlen = (-md[0], -md[1]), mlen
        if mvlen >= 4:
            for a, b in zip(s0, s1):
                sd = _minimap_shift(a, b)
                slen = (sd[0] ** 2 + sd[1] ** 2) ** 0.5
                # ฉากต้องขยับจริง (ไม่โดนของนิ่งครอบงำ) และไม่เกินครึ่งแพทช์ (วัดเพี้ยน)
                if 6 <= slen <= 260 and 1.5 <= slen / mvlen <= 40:
                    ks.append(slen / mvlen)
        return mv, mvlen

    def axis_from(fwd, back, name):
        """เดินไป-กลับวัดแกนหนึ่ง (ลองซ้ำได้ 1 รอบถ้าตัวละครติดกำแพง)"""
        for _attempt in range(2):
            if stop is not None and not stop():
                return None   # ผู้ใช้สั่งหยุดระหว่างจูน
            status(f"เดิน{name}...")
            da, la = leg(fwd)
            status("เดินกลับ...")
            db, lb = leg(back)
            # leg คืนทิศการขยับจริงแล้ว: ทิศกด fwd = เฉลี่ย(+ขาไป, -ขากลับ)
            if la >= 4 and lb >= 4:
                v = (da[0] - db[0], da[1] - db[1])
            elif la >= 4:
                v = (da[0], da[1])
            elif lb >= 4:
                v = (-db[0], -db[1])
            else:
                continue
            n = (v[0] ** 2 + v[1] ** 2) ** 0.5
            if n >= 4:
                return (v[0] / n, v[1] / n)
        return None

    ex = axis_from("d", "a", "ขวา วัดแกนนอน")   # ทิศบนแผนที่ของ "ขวาจอ"
    ey = axis_from("s", "w", "ลง วัดแกนตั้ง")    # ทิศบนแผนที่ของ "ล่างจอ"
    if ex is None or ey is None:
        return None
    if abs(ex[0] * ey[0] + ex[1] * ey[1]) > 0.5:
        return None   # สองแกนที่วัดได้ไม่ตั้งฉากกัน = การวัดเพี้ยน อย่าเอาไปใช้
    k = float(np.median(ks)) if ks else 6.0   # วัดซูมไม่ได้ก็ใช้ค่าประมาณ — ทิศสำคัญกว่า
    return {"m00": round(k * ex[0], 3), "m01": round(k * ex[1], 3),
            "m10": round(k * ey[0], 3), "m11": round(k * ey[1], 3),
            "k": round(k, 2)}

_BG_SPECIAL_VK = {
    "space": 0x20, "enter": 0x0D, "tab": 0x09, "esc": 0x1B, "backspace": 0x08,
    "shift": 0x10, "ctrl": 0x11, "alt": 0x12, "capslock": 0x14,
    "insert": 0x2D, "delete": 0x2E, "home": 0x24, "end": 0x23,
    "pageup": 0x21, "pagedown": 0x22,
    "up": 0x26, "down": 0x28, "left": 0x25, "right": 0x27,
}


def _name_to_vk(name):
    """แปลงชื่อปุ่ม (แบบเดียวกับที่พิมพ์ในช่องกดรัว/บัพ) เป็นรหัส Virtual-Key"""
    name = name.strip().lower()
    if not name:
        return None
    if name.startswith("f") and name[1:].isdigit():
        n = int(name[1:])
        return 0x6F + n if 1 <= n <= 24 else None
    if name.startswith("num") and name[3:].isdigit():
        return 0x60 + int(name[3:])
    if len(name) == 1:
        ch = name.upper()
        # ตัวเลข/ตัวอักษรอังกฤษ แปลงตรงเป็นรหัส VK เลย — ไม่ผ่าน layout คีย์บอร์ด
        # (ถ้าเครื่องตั้งภาษาไทยอยู่ VkKeyScanW จะแปลงพวกนี้เพี้ยน)
        if ch.isascii() and (ch.isdigit() or "A" <= ch <= "Z"):
            return ord(ch)
        r = _user32.VkKeyScanW(ctypes.c_wchar(name))
        return (r & 0xFF) if r != -1 else None
    return _BG_SPECIAL_VK.get(name)


def find_game_windows(title_part):
    """หาหน้าต่างที่ชื่อมีคำที่กำหนด (ไม่นับหน้าต่างของโปรแกรมเราเอง) -> [(hwnd, ชื่อ)]"""
    result = []
    my_pid = os.getpid()

    @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.wintypes.HWND, ctypes.wintypes.LPARAM)
    def cb(hwnd, _):
        if _user32.IsWindowVisible(hwnd):
            n = _user32.GetWindowTextLengthW(hwnd)
            if n:
                buf = ctypes.create_unicode_buffer(n + 1)
                _user32.GetWindowTextW(hwnd, buf, n + 1)
                if title_part.lower() in buf.value.lower():
                    pid = ctypes.wintypes.DWORD()
                    _user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
                    if pid.value != my_pid:
                        result.append((hwnd, buf.value))
        return True

    _user32.EnumWindows(cb, 0)
    return result


def bg_key_press(hwnd, name):
    """กดปุ่ม 1 ครั้งลงหน้าต่างเป้าหมายโดยตรง (ไม่แตะหน้าต่างที่โฟกัสอยู่)"""
    vk = _name_to_vk(name)
    if vk is None:
        return
    sc = _user32.MapVirtualKeyW(vk, 0)
    lp = 1 | (sc << 16)
    _user32.PostMessageW(hwnd, 0x0100, vk, lp)                      # WM_KEYDOWN
    time.sleep(0.02)
    _user32.PostMessageW(hwnd, 0x0101, vk, lp | (1 << 30) | (1 << 31))  # WM_KEYUP


def bg_click(hwnd, screen_x, screen_y, button="left"):
    """คลิกลงหน้าต่างเป้าหมายที่พิกัดหน้าจอนี้โดยตรง โดยไม่ขยับเม้าส์จริง"""
    pt = ctypes.wintypes.POINT(int(screen_x), int(screen_y))
    _user32.ScreenToClient(hwnd, ctypes.byref(pt))
    lp = ((pt.y & 0xFFFF) << 16) | (pt.x & 0xFFFF)
    if button == "left":
        _user32.PostMessageW(hwnd, 0x0201, 1, lp)   # WM_LBUTTONDOWN (MK_LBUTTON)
        _user32.PostMessageW(hwnd, 0x0202, 0, lp)   # WM_LBUTTONUP
    else:
        _user32.PostMessageW(hwnd, 0x0204, 2, lp)   # WM_RBUTTONDOWN (MK_RBUTTON)
        _user32.PostMessageW(hwnd, 0x0205, 0, lp)   # WM_RBUTTONUP


def bg_mouse_move(hwnd, screen_x, screen_y):
    """ขยับ 'เม้าส์จำลอง' ในหน้าต่างเกมไปที่พิกัดหน้าจอนี้ โดยเม้าส์จริงไม่ขยับ"""
    pt = ctypes.wintypes.POINT(int(screen_x), int(screen_y))
    _user32.ScreenToClient(hwnd, ctypes.byref(pt))
    lp = ((pt.y & 0xFFFF) << 16) | (pt.x & 0xFFFF)
    _user32.PostMessageW(hwnd, 0x0200, 0, lp)   # WM_MOUSEMOVE


# ==================== มองภาพหามอนสเตอร์ (OpenCV template matching) ====================
# เก็บรูปมอน (crop จากหน้าจอ) ไว้เป็นภาพต้นแบบ แล้วเทียบหาในภาพหน้าจอปัจจุบัน
# แนวทางเดียวกับโปรเจกต์ fARMER — ใช้ทำ auto-aim เอาเม้าส์ไปชี้มอนที่ใกล้กลางจอสุด

def grab_bgr(bbox):
    """แคปหน้าจอในกรอบที่กำหนด คืนเป็นภาพ BGR (numpy) สำหรับ OpenCV"""
    from PIL import ImageGrab
    import numpy as np
    img = ImageGrab.grab(bbox=tuple(bbox))
    return np.array(img)[:, :, ::-1].copy()   # RGB -> BGR


def find_monsters(frame_bgr, templates, threshold):
    """หามอนทุกตัวในภาพที่ตรงกับรูปต้นแบบเกินเกณฑ์ -> [(x, y, score), ...] (พิกัดในกรอบ)"""
    import cv2
    import numpy as np
    hits = []
    for tpl in templates:
        th, tw = tpl.shape[:2]
        if frame_bgr.shape[0] < th or frame_bgr.shape[1] < tw:
            continue
        res = cv2.matchTemplate(frame_bgr, tpl, cv2.TM_CCOEFF_NORMED)
        ys, xs = np.where(res >= threshold)
        for y, x in zip(ys, xs):
            hits.append((int(x + tw / 2), int(y + th / 2), float(res[y, x])))
        if len(hits) > 300:   # กันภาพรกจนช้า — เอาเฉพาะที่คะแนนสูง
            hits.sort(key=lambda h: h[2], reverse=True)
            hits = hits[:300]
    return hits


def find_red_dots(minimap_bgr, min_area=2, center_ignore=10, sensitivity=3):
    """หาจุดสีแดง-ส้ม (มอน) บนภาพแผนที่ย่อ -> [(x, y, area), ...] (พิกัดในภาพแผนที่)

    จุดมอนบน minimap เป็น**แดงบริสุทธิ์** (วัดจริง BGR [0,0,180] — R เด่น, เขียว/น้ำเงิน
    เกือบ 0 สนิท) ต่างจากฉากป้อม/ซากในเกมที่เป็นน้ำตาล-แดง (เขียว/น้ำเงินสูง) — เกณฑ์
    ต้องเช็คเขียว/น้ำเงิน**ต่ำสัมบูรณ์**ด้วย ไม่งั้นจับฉากปนมอนเพียบ (เจอจริง 2026-07-24)
    กลางแผนที่อาจเป็นตัวเรา (เว้นวงกลางกันจับไอคอนเอง)
    sensitivity 1-5: ยิ่งมากยิ่งยอมให้แดงไม่บริสุทธิ์/จางลงผ่าน (เผื่อแต่ละแมพสีต่างกัน)
    3 = ค่ากลางที่วัดจากเกมจริง
    """
    import cv2
    import numpy as np
    s = max(1, min(5, int(sensitivity)))
    r_min = 165 - 15 * s        # sens สูง = จับแดงจางลง
    gb_max = 30 + 12 * s        # sens สูง = ยอมให้เขียว/น้ำเงินสูงขึ้น (แดงไม่บริสุทธิ์)
    b = minimap_bgr[:, :, 0].astype(int)
    g = minimap_bgr[:, :, 1].astype(int)
    r = minimap_bgr[:, :, 2].astype(int)
    mask = ((r > r_min) & (g < gb_max) & (b < gb_max)
            & (r - g > 55) & (r - b > 55)).astype(np.uint8) * 255
    h, w = mask.shape
    cy, cx = h // 2, w // 2
    if center_ignore > 0:
        mask[max(0, cy - center_ignore):cy + center_ignore,
             max(0, cx - center_ignore):cx + center_ignore] = 0
    num, _, stats, centroids = cv2.connectedComponentsWithStats(mask, connectivity=8)
    dots = []
    for i in range(1, num):
        if stats[i, cv2.CC_STAT_AREA] >= min_area:
            mx, my = centroids[i]
            dots.append((float(mx), float(my), int(stats[i, cv2.CC_STAT_AREA])))
    return dots


def find_boss(minimap_bgr, center, min_area=60, max_area=800):
    """หาบอสแมพ (สัญลักษณ์กะโหลกสีขาว) บนแผนที่เรดาร์ -> (x, y, area) ตัวใกล้ตัวเราสุด หรือ None

    วัดจากเกมจริง 2026-07-24: บอสแมพเป็นกะโหลกขาว — ผู้ใช้ต้องการให้บอทเดินหนีออกห่าง
    (บอสอันตราย ไม่สู้). กะโหลกขาวเป็นก้อนขาวใหญ่กว่าธงตัวเรา และไม่อยู่กลางเป๊ะ
    (ตัวเรา=ธงกลาง) — เว้นก้อนใกล้กลาง (ตัวเรา) แล้วเอาก้อนขาวที่เหลือใกล้ตัวสุด
    """
    import cv2
    import numpy as np
    b = minimap_bgr[:, :, 0].astype(int)
    g = minimap_bgr[:, :, 1].astype(int)
    r = minimap_bgr[:, :, 2].astype(int)
    mn = np.minimum(np.minimum(b, g), r)
    mx = np.maximum(np.maximum(b, g), r)
    white = ((mn > 175) & (mx - mn < 35)).astype(np.uint8) * 255   # ขาวสว่างจัด (กะโหลก)
    num, _, stats, cents = cv2.connectedComponentsWithStats(white, connectivity=8)
    cx, cy = center
    best, bestd = None, None
    for i in range(1, num):
        a = int(stats[i, cv2.CC_STAT_AREA])
        if not (min_area <= a <= max_area):
            continue
        x, y = float(cents[i][0]), float(cents[i][1])
        if (x - cx) ** 2 + (y - cy) ** 2 < 18 ** 2:   # ใกล้กลาง = ธงตัวเรา ข้าม
            continue
        d = (x - cx) ** 2 + (y - cy) ** 2
        if bestd is None or d < bestd:
            best, bestd = (x, y, a), d
    return best


class BossTracker:
    """ยืนยัน 'บอสจริง' ด้วยความนิ่งของตำแหน่ง — กันควัน/เอฟเฟกต์สกิลขาวที่ find_boss จับผิด

    เจอจากเกมจริง (nightgarden 2026-07-25): แผนที่ควันเยอะ + สาย Wizard ร่ายสกิลขาว
    ทำให้ find_boss เจอ 'กะโหลก' ทุกเฟรมแต่ตำแหน่งกระโดดมั่ว/ขนาดแกว่ง (ควัน ไม่ใช่บอส)
    กะโหลกบอสจริงเป็นมาร์คบนแผนที่ อยู่ตำแหน่งเดิม (ขยับช้า) — ยืนยันเมื่อเห็นใกล้เดิม
    ต่อเนื่อง need เฟรม จึงเชื่อว่าเป็นบอสจริง
    """

    def __init__(self, need=6, tol=16.0, ttl=1.5):
        self.need = need     # เห็นตำแหน่งใกล้เดิมกี่เฟรมติดกันถึงยืนยัน
        self.tol = tol       # รัศมีถือว่า "ตำแหน่งเดิม" (px)
        self.ttl = ttl       # ไม่เห็นบอสเกินกี่วิ = รีเซ็ตการสะสม
        self._ref = None
        self._area = 0.0     # ขนาดเฉลี่ยของก้อนที่กำลังสะสม
        self._n = 0
        self._last = 0.0

    def update(self, boss, now):
        """boss = (x, y, area)|None -> คืน (x, y)|None เฉพาะบอสที่ยืนยันแล้ว"""
        if boss is None:
            if now - self._last > self.ttl:
                self._ref, self._n = None, 0
            return self._ref if self._n >= self.need else None
        x, y = float(boss[0]), float(boss[1])
        area = float(boss[2]) if len(boss) > 2 else self._area or 100.0
        self._last = now
        near = (self._ref and (x - self._ref[0]) ** 2 + (y - self._ref[1]) ** 2 <= self.tol ** 2)
        # ขนาดต้องคงที่ด้วย (บอสจริงขนาดนิ่ง; ควันขนาดแกว่งหนัก) — ต่างเกิน 1.7 เท่า = คนละก้อน
        size_ok = self._area and (0.6 <= area / self._area <= 1.7)
        if near and size_ok:
            self._n += 1
            self._ref = ((self._ref[0] * 3 + x) / 4, (self._ref[1] * 3 + y) / 4)  # เฉลี่ยให้นิ่ง
            self._area = self._area * 0.7 + area * 0.3
        else:
            self._ref, self._area, self._n = (x, y), area, 1   # เริ่มนับใหม่ (ควันรีเซ็ตตลอด)
        return self._ref if self._n >= self.need else None


class PortalTracker:
    """ยืนยัน 'จุดวาร์ปจริง' ด้วยความต่อเนื่อง — กันเอฟเฟกต์สกิลสีฟ้าบนมินิแมพที่โผล่ๆ หายๆ

    เจอจากเกมจริง (nightgarden 2026-07-25): สกิลสาย Wizard ทำจุดฟ้าบนมินิแมพ
    find_blue_dots จับผิดเป็นจุดวาร์ป -> บอทถอยหนีรัวๆ ('ใกล้จุดวาร์ป')
    จุดวาร์ปจริงเป็นมาร์คถาวรอยู่ทุกเฟรม (เลื่อนตามตอนเดิน) ส่วนเอฟเฟกต์สกิลกระพริบ/โผล่แวบ
    ยืนยันจุดที่เห็นต่อเนื่องครบ need เฟรมว่าเป็นวาร์ปจริง — เอฟเฟกต์แวบเดียวจะถูกกรองทิ้ง
    """

    def __init__(self, need=4, tol=18.0, ttl=0.8):
        self.need = need     # เห็นต่อเนื่องกี่เฟรมถึงยืนยันว่าเป็นวาร์ป
        self.tol = tol       # จับคู่จุดข้ามเฟรม (px) — เผื่อวาร์ปเลื่อนตอนเดิน
        self.ttl = ttl       # หายเกินกี่วิ = ลบ track
        self._tracks = []    # [{"pos","area","n","last"}]

    def update(self, dots, now):
        """dots = [(x,y,area),...] (พิกัดในกรอบ) -> [(x,y,area),...] เฉพาะที่ยืนยันแล้ว"""
        for tr in self._tracks:
            tr["m"] = False
        for x, y, a in dots:
            best, bd = None, None
            for tr in self._tracks:
                if tr["m"]:
                    continue
                d = (x - tr["pos"][0]) ** 2 + (y - tr["pos"][1]) ** 2
                if d <= self.tol * self.tol and (bd is None or d < bd):
                    best, bd = tr, d
            if best is not None:
                best.update(pos=(x, y), area=a, n=best["n"] + 1, last=now, m=True)
            else:
                self._tracks.append({"pos": (x, y), "area": a, "n": 1, "last": now, "m": True})
        self._tracks = [t for t in self._tracks if now - t["last"] <= self.ttl]
        return [(t["pos"][0], t["pos"][1], t["area"])
                for t in self._tracks if t["n"] >= self.need]


def find_blue_dots(minimap_bgr, min_area=2, max_area=100, center_ignore=0):
    """หาจุดสีฟ้า-น้ำเงิน (วาร์ปไปแมพอื่น) บนแผนที่ย่อ -> [(x, y, area), ...]

    บอทห้ามเดินเข้าจุดพวกนี้เด็ดขาด ไม่งั้นหลุดไปแมพอื่นทั้งที่กำลังฟาร์ม
    max_area กรองไอคอน UI สีฟ้าก้อนใหญ่ (เช่น ปุ่มแผนที่มุมกรอบ ~440px) ออก
    เกณฑ์ครอบทั้งน้ำเงินเข้มและฟ้าสว่าง แต่ไม่ติดสีเขียวอมฟ้าของพื้นน้ำ (B ต้องนำ G)
    """
    import cv2
    b = minimap_bgr[:, :, 0].astype(int)
    g = minimap_bgr[:, :, 1].astype(int)
    r = minimap_bgr[:, :, 2].astype(int)
    mask = ((b > 120) & (b - r > 50) & (b - g >= 10)).astype("uint8") * 255
    h, w = mask.shape
    cy, cx = h // 2, w // 2
    if center_ignore > 0:
        mask[max(0, cy - center_ignore):cy + center_ignore,
             max(0, cx - center_ignore):cx + center_ignore] = 0
    num, _, stats, centroids = cv2.connectedComponentsWithStats(mask, connectivity=8)
    dots = []
    for i in range(1, num):
        area = int(stats[i, cv2.CC_STAT_AREA])
        if min_area <= area <= max_area:
            mx, my = centroids[i]
            dots.append((float(mx), float(my), area))
    return dots


def find_respawn_button(screen_bgr, min_area=10000):
    """หาปุ่ม 'เกิดใหม่ในเมือง' สีฟ้าสว่างกลางจอตอนตาย -> (x, y) กลางปุ่ม หรือ None

    วัดจากเกมจริง: ตอนตายมีป๊อปอัพ 'คุณตายแล้ว' + ปุ่มฟ้าสว่าง (BGR ~255,198,118)
    เป็นแท่งนอนกว้าง อยู่กลางจอแนวนอนเป๊ะ ค่อนล่างของจอ (y ~0.73 ของจอ)
    เกณฑ์ตำแหน่งเข้มมาก เพราะเอฟเฟกต์สกิล/มอนสีฟ้าหลอกได้ (เจอจากจอจริง: สกิล
    Wizard สีฟ้ากลางจอค่อนบนเคยถูกจับผิด) — ปุ่มจริงต้องกลางจอสุดและอยู่ครึ่งล่าง
    """
    import cv2
    h, w = screen_bgr.shape[:2]
    b = screen_bgr[:, :, 0].astype(int)
    g = screen_bgr[:, :, 1].astype(int)
    r = screen_bgr[:, :, 2].astype(int)
    mask = ((b > 185) & (b - r > 55) & (g > 150) & (g - r > 30)).astype("uint8") * 255
    num, _, stats, cents = cv2.connectedComponentsWithStats(mask, connectivity=8)
    for i in range(1, num):
        bw, bh, a = (int(stats[i, cv2.CC_STAT_WIDTH]),
                     int(stats[i, cv2.CC_STAT_HEIGHT]), int(stats[i, cv2.CC_STAT_AREA]))
        if (a >= min_area and bw > bh * 3.5             # แท่งนอนยาว (ปุ่มจริง ~6.8:1)
                and a / (bw * bh) >= 0.7                # ตัน (ปุ่มทึบ ไม่ใช่เอฟเฟกต์โปร่ง)
                and abs(cents[i][0] - w / 2) < w * 0.05   # กลางจอแนวนอนเป๊ะ (ปุ่ม popup)
                and 0.6 * h < cents[i][1] < 0.9 * h):     # ครึ่งล่างของจอ
            return (float(cents[i][0]), float(cents[i][1]))
    return None


def _map_icon_color_mask(bgr):
    """หน้ากากสีฟ้าอมเขียวสดของไอคอน UI บนแผนที่ (วัดจากเกมจริง B~192 G~140 R~11)"""
    b = bgr[:, :, 0].astype(int)
    g = bgr[:, :, 1].astype(int)
    r = bgr[:, :, 2].astype(int)
    return ((b > 150) & (b - g > 25) & (g - r > 70)).astype("uint8") * 255


def minimap_visible(minimap_bgr, min_area=100):
    """เช็คว่าภาพที่แคปมายังเป็นแผนที่ย่อจริงไหม — ดูจากไอคอนปุ่มแผนที่ที่ต้องติดมุมกรอบ

    เจอจากการรันจริง: เกมตัดการเชื่อมต่อ (idle นาน) เด้งไปหน้าเมนู แผนที่หายจากจอ
    แต่บอทยังเดิน/กดปุ่มมั่วใส่หน้าเมนูต่อไปเรื่อยๆ — ต้องรู้ตัวว่ามองไม่เห็นแผนที่แล้ว
    """
    import cv2
    mask = _map_icon_color_mask(minimap_bgr)
    num, _, stats, _c = cv2.connectedComponentsWithStats(mask, connectivity=8)
    return any(int(stats[i, cv2.CC_STAT_AREA]) >= min_area for i in range(1, num))


def _blob_is_player(area, w, h):
    """ก้อนสีฟ้าที่เป็น 'วงกลมตัน' = วงตัวผู้เล่น (ก้อนสีบนไอคอน UI รูปร่างเบี้ยว/มีลายแทรก)"""
    if not (60 <= area <= 2500) or w <= 0 or h <= 0:
        return False
    return 0.6 <= w / h <= 1.65 and area / (w * h) >= 0.65


def find_player_dot(minimap_bgr):
    """หาตำแหน่งตัวเราบนแผนที่เรดาร์ (มุมกล้อง top-down) -> (x, y)

    วัดจากเกมจริง 2026-07-24: มุม top-down เรดาร์ centered ที่ตัวละคร ตัวเราจึงอยู่
    'ใกล้กลางกรอบเสมอ' — สัญลักษณ์ธง**สีขาว-เทา** (ปกติ) หรือ**สีฟ้า** (เมื่อเข้าปาร์ตี้).
    หาก้อนขาว/ฟ้าที่ใกล้กลางสุดในรัศมีใกล้ๆ (กันจับกะโหลกบอส/ผู้เล่นอื่นที่อยู่ห่างกลาง)
    เจอ=คืนตำแหน่งธง ไม่เจอ=คืนกลางกรอบ (ตัวเรากลางเสมอในมุมนี้ ใช้กลางแทนได้)
    """
    import cv2
    import numpy as np
    h, w = minimap_bgr.shape[:2]
    cx0, cy0 = w / 2.0, h / 2.0
    b = minimap_bgr[:, :, 0].astype(int)
    g = minimap_bgr[:, :, 1].astype(int)
    r = minimap_bgr[:, :, 2].astype(int)
    mn = np.minimum(np.minimum(b, g), r)
    mx = np.maximum(np.maximum(b, g), r)
    white = (mn > 150) & (mx - mn < 55)                       # ธงขาว-เทา (ปกติ)
    blue = (b > 140) & (b - r > 45) & (b - g > 12)            # ธงฟ้า (เข้าปาร์ตี้)
    mask = (white | blue).astype(np.uint8) * 255
    num, _, stats, cents = cv2.connectedComponentsWithStats(mask, connectivity=8)
    rad2 = (min(w, h) * 0.25) ** 2   # หาธงในรัศมีใกล้กลางเท่านั้น (กันจับบอส/ผู้เล่นอื่น)
    best, bestd = None, rad2
    for i in range(1, num):
        a = int(stats[i, cv2.CC_STAT_AREA])
        bh = int(stats[i, cv2.CC_STAT_HEIGHT])
        if not (25 <= a <= 500 and bh >= 7):
            continue
        d = (cents[i][0] - cx0) ** 2 + (cents[i][1] - cy0) ** 2
        if d < bestd:
            best, bestd = (float(cents[i][0]), float(cents[i][1])), d
    return best if best else (cx0, cy0)


def mask_ui_icons(minimap_bgr, pad=10, min_area=100):
    """ทาดำไอคอน UI ที่ซ้อนอยู่บนแผนที่ย่อ (ปุ่มแผนที่ ฯลฯ) ก่อนตรวจจับจุดมอน/วาร์ป

    เจอจากจอจริง: รูปไอคอนปุ่มแผนที่มีหมุดสีแดง+น้ำทะเลสีฟ้าในตัว บอทจับเป็น
    มอน/วาร์ปปลอมแล้วพยายามเดินเข้ามุมแผนที่ไม่เลิก ไอคอนพวกนี้มีสีฟ้าอมเขียวสด
    เป็นเอกลักษณ์ (เกณฑ์เดียวกับ find_map_icon) เลยใช้หาตัวไอคอนแล้วทาดำคลุม
    ทั้งก้อนพร้อมขอบรอบๆ — ไอคอนอยู่ตรงไหนของกรอบก็โดนตัดถูกจุด
    (ยกเว้นวงตัวผู้เล่นที่สีโทนเดียวกัน — ดู _blob_is_player)
    """
    import cv2
    mask = _map_icon_color_mask(minimap_bgr)
    num, _, stats, _c = cv2.connectedComponentsWithStats(mask, connectivity=8)
    out = minimap_bgr
    h, w = mask.shape
    for i in range(1, num):
        if stats[i, cv2.CC_STAT_AREA] < min_area:
            continue
        if _blob_is_player(int(stats[i, cv2.CC_STAT_AREA]),
                           int(stats[i, cv2.CC_STAT_WIDTH]),
                           int(stats[i, cv2.CC_STAT_HEIGHT])):
            continue   # วงตัวผู้เล่น — ห้ามลบ ต้องใช้เป็นจุดอ้างอิง
        if out is minimap_bgr:
            out = minimap_bgr.copy()
        x, y, bw, bh = (int(stats[i, cv2.CC_STAT_LEFT]), int(stats[i, cv2.CC_STAT_TOP]),
                        int(stats[i, cv2.CC_STAT_WIDTH]), int(stats[i, cv2.CC_STAT_HEIGHT]))
        out[max(0, y - pad):min(h, y + bh + pad),
            max(0, x - pad):min(w, x + bw + pad)] = 0
    return out


def target_hpbar_region(sw, sh):
    """กรอบค้นหลอดเลือดมอนเป้าหมาย (แถบแดงกลางบนสุด) จากขนาดจอ — สัมพัทธ์ ใช้ได้ทุกความละเอียด
    วัดจากเกมจริง: หลอดอยู่ y ~5-10% ของจอ, กลางแนวนอน ±18%"""
    xc = sw // 2
    xr = int(sw * 0.18)
    return (xc - xr, int(sh * 0.045), xc + xr, int(sh * 0.105))


def find_target_hpbar_width(screen_bgr, region):
    """ความกว้างแถบแดงยาวสุดในกรอบ (px) — หลอดเลือด 'มอนเป้าหมาย' บนสุดกลางจอ
    0/น้อย = ไม่ได้เล็งโดนมอน. ใช้ยืนยันเล็งแม่น + จับคิล (แดงยาว -> หาย = มอนตาย)

    วัดจากเกมจริง (SpiritVale): ชี้/ตีโดนมอน หลอดแดงยาวโผล่กลางบน
    จำกัดเฉพาะแถบบนสุด กันเอฟเฟกต์สกิลไฟสีแดงกลางจอ (อยู่ล่างกว่า) มากวน
    """
    import numpy as np
    x1, y1, x2, y2 = region
    reg = screen_bgr[max(0, y1):y2, max(0, x1):x2]
    if reg.size == 0:
        return 0
    b = reg[:, :, 0].astype(int)
    g = reg[:, :, 1].astype(int)
    r = reg[:, :, 2].astype(int)
    red = (r > 150) & (r - g > 60) & (r - b > 60)
    if red.size == 0:
        return 0
    return int(red.sum(axis=1).max())   # แถวแดงยาวสุด = ความกว้างหลอด


def find_map_icon(screen_bgr, min_area=250, max_area=800):
    """หาไอคอนปุ่มแผนที่ (สีฟ้าอมเขียวสด อยู่ชิดมุมขวาล่างของแผนที่ย่อในเกม)
    บนภาพหน้าจอ -> (x, y) จุดกึ่งกลางไอคอน หรือ None

    ใช้เป็นหมุดอ้างอิงให้ปุ่ม 'หาแผนที่อัตโนมัติ' — สีวัดจากเกมจริง (B~192 G~140 R~11)
    UI/ฉาก 3D อื่นในเกมก็มีสีคล้าย เลยกรองด้วย**ขนาดไอคอนจริง** (~35×25 px, area 250-700)
    ก่อน แล้วเลือกก้อนที่ "ใกล้มุมขวาบนของจอสุด" — วัดจากจอจริงแยกถูกตัวชัดเจน เสถียรขึ้น
    """
    import cv2
    mask = _map_icon_color_mask(screen_bgr)
    num, _, stats, centroids = cv2.connectedComponentsWithStats(mask, connectivity=8)
    w = mask.shape[1]
    best, best_d = None, None
    for i in range(1, num):
        area = int(stats[i, cv2.CC_STAT_AREA])
        bw = int(stats[i, cv2.CC_STAT_WIDTH])
        bh = int(stats[i, cv2.CC_STAT_HEIGHT])
        # ไอคอนปุ่มแผนที่ = แท่งเล็กแนวนอน (กว้างกว่าสูงเล็กน้อย) ขนาดเฉพาะ — กันจับฉาก/UI อื่น
        if not (min_area <= area <= max_area and 22 <= bw <= 55 and 14 <= bh <= 40):
            continue
        cx, cy = float(centroids[i][0]), float(centroids[i][1])
        d = (w - cx) ** 2 + cy ** 2   # ระยะถึงมุมขวาบน
        if best_d is None or d < best_d:
            best, best_d = (cx, cy), d
    return best


def find_moving_blob(prev_bgr, cur_bgr, org, near, avoid=None, avoid_r=55,
                     min_area=45, thresh=55):
    """หา 'ก้อนที่ขยับ' ระหว่างภาพจอ 2 เฟรม -> พิกัดจอ (x, y) หรือ None

    ใช้เล็งเม้าส์ให้แม่น: ตำแหน่งที่ฉายจากแผนที่หยาบ (ซูมจอแกว่งตามมุมกล้อง 3D)
    แต่มอนบนจอมีอนิเมชันขยับตลอดเวลาส่วนฉากอยู่นิ่ง — เทียบ 2 เฟรมแล้วเลือกก้อน
    ที่ขยับใกล้จุดเล็ง (near) สุด ก็ได้ตำแหน่งตัวมอนจริง
    org = พิกัดจอมุมซ้ายบนของภาพ, avoid = จุดห้ามเล็ง (ตัวเรากลางจอขยับตลอดเหมือนกัน)
    """
    import cv2
    import numpy as np
    d = np.abs(prev_bgr.astype(np.int16) - cur_bgr.astype(np.int16)).sum(axis=2)
    mask = (d > thresh).astype(np.uint8) * 255
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    num, _, stats, cents = cv2.connectedComponentsWithStats(mask, connectivity=8)
    best, bestd = None, None
    for i in range(1, num):
        if int(stats[i, cv2.CC_STAT_AREA]) < min_area:
            continue
        x = org[0] + float(cents[i][0])
        y = org[1] + float(cents[i][1])
        if avoid and (x - avoid[0]) ** 2 + (y - avoid[1]) ** 2 < avoid_r ** 2:
            continue
        dd = (x - near[0]) ** 2 + (y - near[1]) ** 2
        if bestd is None or dd < bestd:
            best, bestd = (x, y), dd
    return best


def _hp_green_mask(bgr):
    """หน้ากากสีเขียวสดของแถบเลือด (วัดจากเกมจริง: เขียวนำแดง/น้ำเงินชัด)"""
    b = bgr[:, :, 0].astype(int)
    g = bgr[:, :, 1].astype(int)
    r = bgr[:, :, 2].astype(int)
    return (g > 130) & (g - r > 50) & (g - b > 50)


def find_hp_bar(origin):
    """หาแถบเลือดเขียวมุมซ้ายบนของหน้าต่างเกม -> กรอบจอ [x1,y1,x2,y2] หรือ None

    วัดจากเกมจริง: แถบ HP เขียวสด สูง ~23px กว้าง ~250px มีตัวหนังสือขาว
    "HP xxxx / xxxx" คั่นกลางแถบ อยู่แถวบนสุดของโซนซ้ายบน (แถบ MP ฟ้าอยู่ใต้ลงไป)
    เผื่อความกว้างด้านขวาไว้ด้วย — ตอนหาแถบเลือดอาจไม่เต็มหลอด
    """
    import cv2
    import numpy as np
    bgr = grab_bgr((origin[0], origin[1], origin[0] + 600, origin[1] + 300))
    m = _hp_green_mask(bgr).astype(np.uint8) * 255
    num, _, stats, _c = cv2.connectedComponentsWithStats(m, connectivity=8)
    # แถบเลือด = แท่งนอนแบนๆ ชิดซ้ายบน (ฉากหลังเกมมีหญ้า/ต้นไม้สีเขียวโทนเดียวกัน
    # หลอกได้ — แต่หญ้าเป็นก้อนใหญ่รูปร่างมั่ว ไม่ใช่แท่งเตี้ยยาวตัน)
    cands = []
    for i in range(1, num):
        x, y, w, h, a = (int(stats[i, k]) for k in range(5))
        if 10 <= h <= 35 and 30 <= w <= 350 and x <= 60 + 300 and y <= 150 \
                and a / (w * h) >= 0.5:
            cands.append((x, y, w, h))
    if not cands:
        return None
    # ตัวหนังสือ "HP xxxx" คั่นแถบขาดเป็น 2-3 ก้อนแถวเดียวกัน — รวมก้อนแถวเดียวกัน
    # แล้วไล่ทีละแถวจากบนลงล่าง เอาแถวแรกที่หน้าตาเป็นแถบเลือดจริง (ชิดซ้าย ยาวพอ)
    cands.sort(key=lambda c: c[1])
    seen = set()
    for c in cands:
        if c in seen:
            continue
        band = [d for d in cands if abs(d[1] - c[1]) <= 8]
        seen.update(band)
        x1 = min(d[0] for d in band)
        y1 = min(d[1] for d in band)
        x2 = max(d[0] + d[2] for d in band)
        y2 = max(d[1] + d[3] for d in band)
        if 60 <= x2 - x1 <= 400 and x1 <= 60 and y2 - y1 <= 35:
            full_x2 = min(600, x1 + int((x2 - x1) * 1.7))   # เผื่อขวา — แถบอาจไม่เต็ม
            return [origin[0] + max(0, x1 - 2), origin[1] + max(0, y1 - 2),
                    origin[0] + full_x2, origin[1] + y2 + 3]
    return None


def hp_green_width(bar_bgr, max_gap=15):
    """ความกว้าง (px) ของส่วนเขียวในกรอบแถบเลือด — ขอบขวาของสีเขียว = ระดับเลือด

    วัดเป็นช่วงต่อเนื่องจากขอบซ้ายเท่านั้น (แถบเลือดยึดฝั่งซ้ายเสมอ): ข้ามช่องว่าง
    ตัวหนังสือขาวคั่นได้ไม่เกิน max_gap แต่หญ้าเขียวในฉากหลังที่อยู่เลยปลายแถบ
    ออกไปจะไม่ถูกนับ (ช่องว่างกว้างกว่า) — เจอจากจอจริงว่าหญ้าหลอกการวัดได้"""
    cols = _hp_green_mask(bar_bgr).any(axis=0)
    xs = [i for i, v in enumerate(cols) if v]
    if not xs or xs[0] > 40:
        return 0   # เขียวไม่เริ่มจากฝั่งซ้าย = ไม่ใช่เนื้อแถบเลือด (เลือดหมด/หญ้าล้วน)
    end = xs[0]
    for x in xs[1:]:
        if x - end > max_gap:
            break
        end = x
    return end - xs[0] + 1


def _mp_blue_mask(bgr):
    """หน้ากากสีฟ้าอมเขียวของแถบมานา (วัดจริง BGR ~[155,110,0]: B เด่น, R≈0)"""
    b = bgr[:, :, 0].astype(int)
    g = bgr[:, :, 1].astype(int)
    r = bgr[:, :, 2].astype(int)
    return (b > 120) & (b - r > 55) & (b - g > 18)


def find_mp_bar(origin):
    """หาแถบมานา (ฟ้า อยู่ใต้แถบเลือดเขียว) มุมซ้ายบน -> กรอบจอ [x1,y1,x2,y2] หรือ None

    โครงเดียวกับ find_hp_bar แต่สีฟ้า — แถบ MP สูง ~23px กว้าง ~260px ชิดซ้ายบน
    ใต้แถบ HP มีตัวหนังสือขาว "MP xxxx / xxxx" คั่นกลาง"""
    import cv2
    import numpy as np
    bgr = grab_bgr((origin[0], origin[1], origin[0] + 600, origin[1] + 300))
    m = _mp_blue_mask(bgr).astype(np.uint8) * 255
    num, _, stats, _c = cv2.connectedComponentsWithStats(m, connectivity=8)
    cands = []
    for i in range(1, num):
        x, y, w, h, a = (int(stats[i, k]) for k in range(5))
        if 10 <= h <= 35 and 30 <= w <= 360 and x <= 60 and y <= 220 \
                and a / (w * h) >= 0.5:
            cands.append((x, y, w, h))
    if not cands:
        return None
    cands.sort(key=lambda c: c[1])
    seen = set()
    for c in cands:
        if c in seen:
            continue
        band = [d for d in cands if abs(d[1] - c[1]) <= 8]
        seen.update(band)
        x1 = min(d[0] for d in band)
        y1 = min(d[1] for d in band)
        x2 = max(d[0] + d[2] for d in band)
        y2 = max(d[1] + d[3] for d in band)
        if 60 <= x2 - x1 <= 400 and x1 <= 60 and y2 - y1 <= 35:
            full_x2 = min(600, x1 + int((x2 - x1) * 1.7))
            return [origin[0] + max(0, x1 - 2), origin[1] + max(0, y1 - 2),
                    origin[0] + full_x2, origin[1] + y2 + 3]
    return None


def mp_blue_width(bar_bgr, max_gap=15):
    """ความกว้าง (px) ของส่วนฟ้าในกรอบแถบมานา (ช่วงต่อเนื่องจากขอบซ้าย) — เหมือน hp_green_width"""
    cols = _mp_blue_mask(bar_bgr).any(axis=0)
    xs = [i for i, v in enumerate(cols) if v]
    if not xs or xs[0] > 40:
        return 0
    end = xs[0]
    for x in xs[1:]:
        if x - end > max_gap:
            break
        end = x
    return end - xs[0] + 1


# ทิศบนแผนที่ (ตามภาพ — ไม่ผูกกับปุ่มจริง เพราะผู้ใช้สลับแกนได้)
_OPPOSITE = {"up": "down", "down": "up", "left": "right", "right": "left"}
_PERPENDICULAR = {"up": ("left", "right"), "down": ("left", "right"),
                  "left": ("up", "down"), "right": ("up", "down")}


def farm_direction(ox, oy, th):
    """แปลงตำแหน่งเป้าหมายเทียบตัวเรา (พิกเซลบนแผนที่ บวก=ขวา/ล่าง) เป็นทิศที่ต้องเดิน"""
    dirs = set()
    if oy < -th:
        dirs.add("up")
    elif oy > th:
        dirs.add("down")
    if ox > th:
        dirs.add("right")
    elif ox < -th:
        dirs.add("left")
    if not dirs:
        # เป้าอยู่เฉียงใกล้ๆ ทั้งสองแกนต่ำกว่า th แต่ระยะรวมยังไกลเกินระยะตี
        # ถ้าไม่กดอะไรเลยบอทจะยืนค้าง — เดินตามแกนที่ห่างกว่าให้ขยับเข้าไป
        if abs(ox) >= abs(oy):
            dirs.add("right" if ox > 0 else "left")
        else:
            dirs.add("down" if oy > 0 else "up")
    return dirs


def dirs_to_keys(dirs, swap_lr, swap_ud):
    """แปลงทิศบนแผนที่เป็นปุ่ม WASD (แผนที่ทิศเหนืออยู่บน สลับแกนได้ตามสวิตช์)"""
    m = {"up": "s" if swap_ud else "w", "down": "w" if swap_ud else "s",
         "right": "a" if swap_lr else "d", "left": "d" if swap_lr else "a"}
    return {m[d] for d in dirs}


def _portal_ahead(d, portals, avoid):
    """ทิศนี้มีจุดวาร์ปขวางอยู่ข้างหน้าไหม (ในระยะ avoid และไม่เยื้องข้างเกินไป)"""
    for bx, by in portals:
        if d == "right" and 0 < bx < avoid and abs(by) < avoid * 0.8:
            return True
        if d == "left" and -avoid < bx < 0 and abs(by) < avoid * 0.8:
            return True
        if d == "down" and 0 < by < avoid and abs(bx) < avoid * 0.8:
            return True
        if d == "up" and -avoid < by < 0 and abs(bx) < avoid * 0.8:
            return True
    return False


def steer_around_portals(dirs, portals, avoid):
    """ตัดทิศที่พาเดินชนจุดวาร์ป ถ้าโดนตัดหมดให้เบี่ยงทิศตั้งฉาก/ถอยหลังอ้อมแทน"""
    if not portals or not dirs:
        return dirs
    safe = {d for d in dirs if not _portal_ahead(d, portals, avoid)}
    if safe:
        return safe
    candidates = []
    for d in dirs:
        candidates.extend(_PERPENDICULAR[d])
    candidates.extend(_OPPOSITE[d] for d in dirs)
    for c in candidates:
        if c not in dirs and not _portal_ahead(c, portals, avoid):
            return {c}
    return {_OPPOSITE[next(iter(dirs))]}   # ทุกทิศตัน — ถอยหลังออกมาก่อน


class PetTracker:
    """จับตาจุดแดงที่ 'เกาะติดตัวเราตลอด' = สัตว์เลี้ยงเก็บของ — กันบอทเล็ง/ไล่ตีมัน

    บนแผนที่ สัตว์เลี้ยงเป็นจุดแดงสีเดียวกับมอนเป๊ะ (วัดจากเกมจริง) แยกด้วยสีไม่ได้
    แต่พฤติกรรมต่างกัน: มอนจริงเดี๋ยวก็ตาย/เราเดินหนีห่าง ส่วนสัตว์เลี้ยงวิ่งตามเราตลอด
    จุดไหนอยู่ใกล้ตัวเรา (รัศมี follow_r) ต่อเนื่องเกิน mark_secs วินาที = สัตว์เลี้ยง
    ถ้าจุดที่ฟันธงเลิกตามเรา (เช่น เป็นมอนจริงที่โดนเข้าใจผิด) จะปลดออกให้เอง
    """

    def __init__(self, follow_r=28, mark_secs=6.0, jump=15, grace=1.2):
        self.follow_r = follow_r
        self.mark_secs = mark_secs
        self.jump = jump          # ระยะสูงสุดที่จุดเดิมขยับได้ระหว่างเฟรม (ใช้ตามรอย)
        self.grace = grace        # หายจากจอชั่วคราวได้ไม่เกินกี่วิ ก่อนถือว่าหลุดการตามรอย
        self.cand = None          # ผู้ต้องสงสัย: (x, y, เวลาที่เริ่มเห็น)
        self.pet = None           # ตำแหน่งล่าสุดของตัวที่ฟันธงแล้ว
        self.pet_seen = 0.0

    @staticmethod
    def _near(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def filter(self, dots):
        """ตัดจุดที่อยู่แถวตำแหน่งสัตว์เลี้ยงล่าสุดออก (ใช้ตอนเห็นภาพไม่ครบทั้งแผนที่)"""
        if self.pet is None:
            return dots
        return [d for d in dots if self._near(d, self.pet) > 16 ** 2]

    def update(self, dots, cx, cy, now):
        """อัปเดตจากจุดทั้งแผนที่เฟรมนี้ คืนรายการจุดที่ 'ไม่ใช่สัตว์เลี้ยง'"""
        if self.pet is not None:
            tracked = min(dots, key=lambda d: self._near(d, self.pet), default=None)
            if tracked is not None and self._near(tracked, self.pet) <= self.jump ** 2:
                self.pet = (tracked[0], tracked[1])
                self.pet_seen = now
                return [d for d in dots if d != tracked]
            if now - self.pet_seen <= self.grace:
                return self.filter(dots)   # หายแวบเดียว (โดนมอนบัง) — ยังกันที่เดิมไว้
            self.pet = None                # เลิกตามเราแล้ว — ไม่ใช่สัตว์เลี้ยง ปลดออก
        near = [d for d in dots
                if (d[0] - cx) ** 2 + (d[1] - cy) ** 2 <= self.follow_r ** 2]
        if not near:
            self.cand = None
            return dots
        if self.cand is not None:
            c = min(near, key=lambda d: self._near(d, self.cand))
            if self._near(c, self.cand) <= self.jump ** 2:
                if now - self.cand[2] >= self.mark_secs:
                    self.pet = (c[0], c[1])   # เกาะติดเรานานพอแล้ว — ฟันธงว่าสัตว์เลี้ยง
                    self.pet_seen = now
                    self.cand = None
                    return [d for d in dots if d != c]
                self.cand = (c[0], c[1], self.cand[2])
                return dots
        c = min(near, key=lambda d: (d[0] - cx) ** 2 + (d[1] - cy) ** 2)
        self.cand = (c[0], c[1], now)
        return dots


DIR_VEC = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
KEY_TO_DIR = {"d": "right", "a": "left", "s": "down", "w": "up"}


def cal_is_valid(cal):
    """เช็คว่าเมทริกซ์จูนยังมีสภาพดีไหม: สองแกนต้องเกือบตั้งฉากกัน (แกนแผนที่จริง
    ตั้งฉากเสมอ) และขนาดสมเหตุผล — ค่าที่เสื่อม (แกนลู่เข้าหากัน) ทำให้เล็ง/เดินมั่ว
    เจอจากการรันจริง: การวัดพลาดสะสม (โดนผลัก/ไถลกำแพง) พังเมทริกซ์ได้"""
    try:
        exx, exy = cal["m00"], cal["m01"]
        eyx, eyy = cal["m10"], cal["m11"]
    except (KeyError, TypeError):
        return False
    mx = (exx * exx + exy * exy) ** 0.5
    my = (eyx * eyx + eyy * eyy) ** 0.5
    if not (1.0 <= mx <= 60 and 1.0 <= my <= 60):
        return False
    dot = abs((exx / mx) * (eyx / my) + (exy / mx) * (eyy / my))
    return dot <= 0.6


def walk_keys_from_cal(cal, dirs, second=0.45):
    """เลือกปุ่มเดิน 1-2 ปุ่มจากเมทริกซ์จูน: อยากไปทิศนี้บนแผนที่ ควรกดปุ่มไหนบ้าง

    หลักบอทที่ดี: อย่าเดาทิศ ให้ใช้ทิศจริงของแต่ละปุ่มที่วัดมาจากการจูน —
    แผนที่หมุนกี่องศาก็เลือกปุ่มถูก (แทนสวิตช์สลับแกนที่ถูกแค่บางมุมกล้อง)
    เป้าเฉียงกดสองปุ่มพร้อมกัน (เดินทแยง) — เร็วกว่าซิกแซกทีละแกน ~40%
    และไม่สลับปุ่มถี่จนตัวละครกระตุก (ผู้ใช้รายงานว่าเดินช้า)
    ปุ่มที่สองเอาเฉพาะที่ช่วยจริง (คะแนน >= second เท่าของปุ่มหลัก)"""
    vx = sum(DIR_VEC[d][0] for d in dirs)
    vy = sum(DIR_VEC[d][1] for d in dirs)
    n = (vx * vx + vy * vy) ** 0.5
    if n < 1e-6:
        return set()
    ux, uy = vx / n, vy / n
    ex, ey = (cal["m00"], cal["m01"]), (cal["m10"], cal["m11"])
    em = (ex[0] ** 2 + ex[1] ** 2) ** 0.5 or 1.0
    eym = (ey[0] ** 2 + ey[1] ** 2) ** 0.5 or 1.0
    sd = (ex[0] * ux + ex[1] * uy) / em
    ss = (ey[0] * ux + ey[1] * uy) / eym
    kx = ("d", sd) if sd >= 0 else ("a", -sd)
    ky = ("s", ss) if ss >= 0 else ("w", -ss)
    first, other = (kx, ky) if kx[1] >= ky[1] else (ky, kx)
    keys = {first[0]}
    if other[1] >= second * first[1] and other[1] > 0.25:
        keys.add(other[0])
    return keys


def pick_target(dots, prev, cx, cy, reach, search):
    """เลือกเป้าเล็งเม้าส์: เกาะเป้าเดิมก่อนถ้ามันยังอยู่แถวตำแหน่งเดิม (กันเม้าส์กระโดด
    สลับตัวไปมา) ไม่งั้นค่อยล็อคมอนตัวใกล้กลางสุดที่ยังอยู่ในระยะตี — ไม่มีคืน None"""
    if not dots:
        return None
    if prev is not None:
        cand = min(dots, key=lambda d: (d[0] - prev[0]) ** 2 + (d[1] - prev[1]) ** 2)
        if ((cand[0] - prev[0]) ** 2 + (cand[1] - prev[1]) ** 2) ** 0.5 < search * 0.9:
            return cand
    cand = min(dots, key=lambda d: (d[0] - cx) ** 2 + (d[1] - cy) ** 2)
    if ((cand[0] - cx) ** 2 + (cand[1] - cy) ** 2) ** 0.5 <= reach * 1.6:
        return cand
    return None


def find_monster_cluster(dots, cx, cy, group_r=45):
    """หา 'กลุ่มมอนหนาแน่นสุด' -> (จุดกึ่งกลางกลุ่ม x, y, จำนวนมอนในกลุ่ม)

    สำหรับสายสาดสกิล AOE: แทนที่จะไล่ตีมอนใกล้สุดทีละตัว ให้เดินเข้าไปกลาง 'กระจุก'
    ที่มีมอนเยอะที่สุด (ในรัศมี group_r) แล้วสาดสกิลลงกลางกลุ่ม — คุ้มกว่ามาก
    เท่ากันหลายกลุ่ม เลือกกลุ่มที่ใกล้ตัวเราสุด (เดินไปถึงไว)
    """
    if not dots:
        return None
    best = None
    for d in dots:
        near = [e for e in dots
                if (e[0] - d[0]) ** 2 + (e[1] - d[1]) ** 2 <= group_r * group_r]
        n = len(near)
        gx = sum(e[0] for e in near) / n
        gy = sum(e[1] for e in near) / n
        dist_me = (gx - cx) ** 2 + (gy - cy) ** 2
        key = (n, -dist_me)   # มอนเยอะสุดก่อน เท่ากันเลือกใกล้ตัวสุด
        if best is None or key > best[0]:
            best = (key, gx, gy, n)
    return (best[1], best[2], best[3])


def farm_decide(dots, portals, rw, rh, reach, avoid, center=None, aoe=False):
    """ตัดสินใจ 1 เฟรมของโหมดฟาร์ม (แยกเป็นฟังก์ชันล้วนๆ ให้เทสได้/ใช้ร่วมกับหน้าต่างทดสอบ)

    dots = จุดมอน (พิกัดในกรอบ), portals = จุดวาร์ป (offset จากตัวเรา)
    center = ตำแหน่งตัวเราในกรอบ (จาก find_player_dot) — ไม่ส่งมาก็ใช้กลางกรอบ
    aoe = True: เล็งเป้าเป็น 'กลางกลุ่มมอนหนาแน่น' (เดินเข้าไปสาดสกิล) แทนมอนใกล้สุดทีละตัว
    คืน (การกระทำ, ข้อมูล):
      ("flee", ทิศหนี)        เราอยู่ใกล้จุดวาร์ปเกินไป — ถอยออกก่อนเรื่องอื่น
      ("idle", None)          ไม่เห็นมอนบนแผนที่
      ("blocked", None)       มอนที่เห็นอยู่ติดจุดวาร์ปหมด — ไม่เสี่ยงเดินเข้าไป
      ("attack", (เป้า, ระยะ)) ถึงตัว/กลางกลุ่มมอนแล้ว ตี/สาดสกิลได้
      ("walk", (ทิศ, เป้า, ระยะ)) เดินเข้าหามอน/กลุ่ม (เลี่ยงวาร์ปให้แล้ว)
    """
    cx, cy = center if center else (rw / 2, rh / 2)
    if portals:
        bx, by = min(portals, key=lambda p: p[0] ** 2 + p[1] ** 2)
        if (bx * bx + by * by) ** 0.5 < avoid * 0.7:
            return "flee", {"up" if by > 0 else "down", "left" if bx > 0 else "right"}
    if not dots:
        return "idle", None
    safe = [d for d in dots
            if all((d[0] - cx - bx) ** 2 + (d[1] - cy - by) ** 2 > avoid * avoid
                   for bx, by in portals)]
    if not safe:
        return "blocked", None
    if aoe:
        # เล็งกลางกลุ่มมอนหนาแน่นสุด — เดินเข้าไปสาดสกิลลงกลางกลุ่ม
        gx, gy, _n = find_monster_cluster(safe, cx, cy)
        tgt = (gx, gy)
    else:
        tgt = min(safe, key=lambda d: (d[0] - cx) ** 2 + (d[1] - cy) ** 2)
    ox, oy = tgt[0] - cx, tgt[1] - cy
    dist = (ox * ox + oy * oy) ** 0.5
    if dist <= reach:
        return "attack", (tgt, dist)
    th = min(max(3.0, rw * 0.03), reach * 0.6)   # th ต้องเล็กกว่าระยะตี กันจุดบอดยืนค้าง
    dirs = steer_around_portals(farm_direction(ox, oy, th), portals, avoid)
    return "walk", (dirs, tgt, dist)

# ชื่อปุ่มพิเศษของคีย์บอร์ด -> ชื่อที่แสดงใน UI
KEY_DISPLAY = {
    "space": "Space", "enter": "Enter", "tab": "Tab", "esc": "Esc",
    "backspace": "Backspace", "insert": "Insert", "delete": "Delete",
    "home": "Home", "end": "End", "page_up": "PageUp", "page_down": "PageDown",
    "caps_lock": "CapsLock", "num_lock": "NumLock", "scroll_lock": "ScrollLock",
    "print_screen": "PrintScreen", "pause": "Pause", "menu": "Menu",
    "shift": "Shift ซ้าย", "shift_l": "Shift ซ้าย", "shift_r": "Shift ขวา",
    "ctrl": "Ctrl ซ้าย", "ctrl_l": "Ctrl ซ้าย", "ctrl_r": "Ctrl ขวา",
    "alt": "Alt ซ้าย", "alt_l": "Alt ซ้าย", "alt_r": "Alt ขวา", "alt_gr": "AltGr",
    "cmd": "Win", "cmd_l": "Win", "cmd_r": "Win ขวา",
    "up": "ลูกศร ↑", "down": "ลูกศร ↓", "left": "ลูกศร ←", "right": "ลูกศร →",
    "media_play_pause": "Media เล่น/พัก", "media_next": "Media ถัดไป",
    "media_previous": "Media ก่อนหน้า", "media_volume_up": "เสียง +",
    "media_volume_down": "เสียง -", "media_volume_mute": "ปิดเสียง",
    # ปุ่ม F13-F20 — เม้าส์เกมมิ่งหลายรุ่นให้ตั้งปุ่มพิเศษยิงเป็นปุ่มพวกนี้ (ไม่ชนปุ่มจริง)
    **{f"f{i}": f"F{i} (ปุ่มเม้าส์พิเศษ?)" for i in range(13, 21)},
}

# รหัส vk ของปุ่มที่อ่านชื่อไม่ได้จาก char -> ชื่อที่แสดง
VK_DISPLAY = {
    **{96 + i: f"Num {i}" for i in range(10)},
    # F13-F24 (vk 124-135) — ปุ่มพิเศษที่โปรแกรมเม้าส์เกมมิ่งชอบใช้
    **{124 + i: f"F{13 + i} (ปุ่มเม้าส์พิเศษ?)" for i in range(12)},
    106: "Num *", 107: "Num +", 109: "Num -", 110: "Num .", 111: "Num /",
    186: ";", 187: "=", 188: ",", 189: "-", 190: ".", 191: "/",
    192: "`", 219: "[", 220: "\\", 221: "]", 222: "'",
}

MOUSE_DISPLAY = {
    "middle": "เม้าส์กลาง", "x1": "เม้าส์ข้าง X1", "x2": "เม้าส์ข้าง X2",
    "left": "เม้าส์ซ้าย", "right": "เม้าส์ขวา",
    "scroll_up": "ล้อเลื่อนขึ้น", "scroll_down": "ล้อเลื่อนลง",
    "scroll_left": "เอียงล้อซ้าย", "scroll_right": "เอียงล้อขวา",
}


def scroll_to_id(dx, dy):
    """แปลงทิศการหมุน/เอียงล้อเม้าส์เป็นรหัสปุ่มลัด — ล้อเอียงคือปุ่มพิเศษของเม้าส์หลายรุ่น"""
    if dy > 0:
        return "mouse:scroll_up"
    if dy < 0:
        return "mouse:scroll_down"
    if dx < 0:
        return "mouse:scroll_left"
    if dx > 0:
        return "mouse:scroll_right"
    return None


def key_to_id(key):
    """แปลงปุ่มคีย์บอร์ดจาก pynput เป็นรหัสปุ่มลัด (ข้อความ)"""
    if isinstance(key, KeyCode):
        if key.vk is not None:
            return f"vk:{key.vk}"
        if key.char:
            return f"key:{key.char.lower()}"
        return None
    try:
        return f"key:{key.name}"
    except AttributeError:
        return None


def button_to_id(button):
    """แปลงปุ่มเม้าส์จาก pynput เป็นรหัสปุ่มลัด (ข้อความ)"""
    return f"mouse:{button.name}"


def hotkey_display(hid):
    """แปลงรหัสปุ่มลัดเป็นชื่อที่อ่านง่ายสำหรับแสดงใน UI"""
    if not hid:
        return "ยังไม่ตั้ง"
    kind, _, val = hid.partition(":")
    if kind == "mouse":
        return MOUSE_DISPLAY.get(val, f"เม้าส์ {val.upper()}")
    if kind == "vk":
        try:
            v = int(val)
        except ValueError:
            return hid
        if 48 <= v <= 57 or 65 <= v <= 90:   # ตัวเลข 0-9 / ตัวอักษร A-Z
            return chr(v)
        return VK_DISPLAY.get(v, f"ปุ่มพิเศษ #{v}")
    if len(val) == 1:
        return val.upper()
    if val.startswith("f") and val[1:].isdigit():
        return val.upper()
    return KEY_DISPLAY.get(val, val.replace("_", " ").title())


FARM_LOG_DIR = os.path.join(APP_DIR, "farm_logs")


class FarmTuner:
    """ปรับพารามิเตอร์ฟาร์มเองแบบเรียลไทม์จากผลจริง + เขียน log ให้ตรวจย้อนหลังได้

    บันทึกเหตุการณ์ (ติดกำแพง/ตี/ข้ามมอน/ไม่เจอมอน) แล้วประเมินทุก WINDOW วินาที:
      - ติดกำแพงถี่  -> เดินวงแคบลง (leash_r) + เลียบกำแพงนานขึ้น (side_dur) + ข้ามมอนไวขึ้น (giveup_n)
      - ฟาร์มลื่น    -> คลายกลับค่าเริ่ม (ขยายวงฟาร์ม)
    ทุกค่าถูกจำกัดในกรอบปลอดภัย และถ้า log/ปรับพลาดก็ไม่ทำให้ฟาร์มล่ม (degrade เงียบ)
    """
    WINDOW = 30.0   # ประเมิน/ปรับทุก 30 วินาที

    def __init__(self, base_leash_r, log_enabled=True):
        self.base_leash = float(base_leash_r or 70.0)
        self.leash_r = self.base_leash
        self.side_dur = 0.75     # ระยะเวลาเลียบกำแพงต่อครั้ง (วินาที)
        self.giveup_n = 2        # ติดกี่ครั้งค่อยข้ามมอนตัวนั้น
        self.advice = ""         # คำแนะนำล่าสุด (โชว์บนสถานะ)
        self._counts = {}
        self._next = None
        self._f = None
        self._tot = {}           # สะสมทั้ง session ไว้สรุปตอนจบ
        if log_enabled:
            try:
                os.makedirs(FARM_LOG_DIR, exist_ok=True)
                path = os.path.join(FARM_LOG_DIR, time.strftime("farm_%Y%m%d_%H%M%S.log"))
                self._f = open(path, "w", encoding="utf-8")
                self._log(f"=== เริ่มฟาร์ม (leash_r={self.base_leash:.0f}) ===")
            except Exception:
                self._f = None

    def record(self, event, n=1):
        self._counts[event] = self._counts.get(event, 0) + n
        self._tot[event] = self._tot.get(event, 0) + n

    def note(self, msg):
        """บันทึกเหตุการณ์พิเศษลง log (เช่น เตือนหน้าต่างบังแผนที่/จูนเสื่อม)"""
        self._log(f"[{time.strftime('%H:%M:%S')}] {msg}")

    def tick(self, now):
        """เรียกทุกลูป — ครบ WINDOW จะประเมิน+ปรับ+log แล้วคืนคำแนะนำ (หรือ None)"""
        if self._next is None:
            self._next = now + self.WINDOW
            return None
        if now < self._next:
            return None
        self._next = now + self.WINDOW
        stuck = self._counts.get("stuck", 0)
        kills = self._counts.get("kill", 0)
        skip = self._counts.get("blacklist", 0)
        stuck_pm = stuck / (self.WINDOW / 60.0)
        self.advice = self._adjust(stuck_pm)
        self._log(f"[{time.strftime('%H:%M:%S')}] 30วิ: ติด {stuck} ตี {kills} ข้าม {skip} "
                  f"(ติด/นาที {stuck_pm:.1f}) -> leash_r={self.leash_r:.0f} "
                  f"เลียบ={self.side_dur:.2f}วิ ข้ามที่ติด {self.giveup_n} ครั้ง | {self.advice}")
        self._counts.clear()
        return self.advice

    def _adjust(self, stuck_pm):
        if stuck_pm >= 4:                       # ติดกำแพงถี่มาก
            self.leash_r = max(self.base_leash * 0.5, self.leash_r - 12)
            self.side_dur = min(1.2, self.side_dur + 0.15)
            self.giveup_n = 1
            return "ติดบ่อย → เดินวงแคบลง+เลียบนานขึ้น+ข้ามมอนไว"
        if stuck_pm <= 1:                       # ฟาร์มลื่น
            self.leash_r = min(self.base_leash, self.leash_r + 8)
            self.side_dur = max(0.6, self.side_dur - 0.05)
            self.giveup_n = 2
            return "ลื่นดี → ขยายวงฟาร์มกลับ"
        return "ปกติ"

    def _log(self, msg):
        if self._f:
            try:
                self._f.write(msg + "\n")
                self._f.flush()
            except Exception:
                pass

    def close(self, kills=0, deaths=0):
        s = (f"=== จบฟาร์ม: ตีมอน {kills} ตาย {deaths} | "
             f"ติดกำแพงรวม {self._tot.get('stuck', 0)} ข้ามมอนรวม {self._tot.get('blacklist', 0)} ===")
        self._log(s)
        if self._f:
            try:
                self._f.close()
            except Exception:
                pass
            self._f = None


class EasyMacroApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(f"EasyMacro v{APP_VERSION} — มาโครช่วยเล่นเกม")
        # จอเล็ก (โน้ตบุ๊ก 1366x768 + ขยายตัวอักษร) หน้าต่างสูงเกินจอ ปุ่มล่างตกขอบ —
        # เปิดมาให้พอดีพื้นที่จอจริง และเนื้อหาทุกแท็บเลื่อนได้ ย่อเล็กแค่ไหนก็ใช้ครบ
        w = max(560, min(780, self.winfo_screenwidth() - 60))
        h = max(420, min(660, self.winfo_screenheight() - 110))
        self.geometry(f"{w}x{h}")
        self.minsize(560, 420)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("green")

        self.mouse_ctl = MouseController()

        # สถานะการทำงาน
        self.clicker_running = threading.Event()
        self.spammer_running = threading.Event()
        self.buff_running = threading.Event()
        self.walk_running = threading.Event()
        self.anchor_running = threading.Event()
        self.aim_running = threading.Event()
        self.point_running = threading.Event()         # เล็งเม้าส์ชี้มอนอย่างเดียว
        self.revive_running = threading.Event()        # เฝ้าตาย+เกิดใหม่+เดินกลับจุดฟาร์ม
        self._revive_home = None                       # ตำแหน่งวงฟ้าจุดฟาร์มที่มาร์คไว้
        self._warp_macro = []                          # มาโครวาร์ปกลับจุดฟาร์ม (เล่นหลังเกิดใหม่)
        self._warp_recording = False
        self._warp_rec_listeners = []
        self._channel_macro = []                       # มาโครเปลี่ยนห้อง/แชนแนล (มอนหมดนาน)
        self._channel_recording = False
        self._channel_rec_listeners = []
        self.heal_running = threading.Event()          # เฝ้าหลอดเลือด+ฮีลอัตโนมัติ
        self.aim_preview_running = threading.Event()   # หน้าต่างทดสอบการมองเห็น
        self._preview_win = None
        self._pv = {}                                  # ค่าที่หน้าต่างทดสอบใช้ (อ่านจาก UI ฝั่งเธรดหลัก)
        self._aim_cal = None                           # ผลจูนเล็งอัตโนมัติ {"kx","ky"} (px จอ/px แผนที่)
        self._tuning = False
        self._pet_tracker = PetTracker()               # จับตาสัตว์เลี้ยงเก็บของ (จุดแดงที่ตามเรา)
        self._pv_tracker = PetTracker()                # ตัวจับตาแยกของหน้าต่างทดสอบ
        self.macro_playing = threading.Event()
        sw0 = self.winfo_screenwidth()
        self.aim_region = [sw0 - 270, 60, sw0 - 20, 320]   # กรอบแผนที่ย่อ (เริ่มต้น: มุมขวาบน)
        # ประสานงานเดินออโต้กับระบบเฝ้าจุดยืน ไม่ให้แย่งปุ่ม WASD กัน
        self.walk_paused = threading.Event()      # ตั้ง = ขอให้เดินออโต้พักชั่วคราว
        self._walk_at_rest = threading.Event()    # ตั้ง = เดินออโต้ไม่ได้กดปุ่มค้างอยู่
        self._walk_at_rest.set()
        self._anchor_img = None                   # ภาพแผนที่อ้างอิงของจุดยืนที่มาร์คไว้
        self._anchor_dot = None                   # ตำแหน่งวงฟ้าตัวเราตอนมาร์คจุดยืน (วิธีหลัก)
        sw = self.winfo_screenwidth()
        self.anchor_region = [sw - 270, 20, sw - 20, 270]   # กรอบแผนที่เริ่มต้น: มุมขวาบน

        # หน้าต่างลอยบนสุด + โหมดย่อ
        self.topmost_on = True
        self._mini = False
        self._mini_frame = None
        self._mini_pos = None                     # ตำแหน่งแถบย่อล่าสุด (จำไว้ใน config)
        self.recording = False
        self.macro_events = []          # [(เวลา(วิ), ชนิด, ข้อมูล...), ...]
        self._record_start = 0.0
        self._rec_listeners = []

        # ปุ่มลัดที่ตั้งไว้ (action -> รหัสปุ่ม) และสถานะโหมดจับปุ่มใหม่
        self.hotkeys = dict(DEFAULT_HOTKEYS)
        self._capturing = None          # action ที่กำลังรอจับปุ่มใหม่อยู่
        self._capture_listeners = []
        self._held_hotkeys = set()      # ปุ่มลัดที่กำลังถูกกดค้าง — กันสัญญาณกดซ้ำรัวของ Windows
        self._play_gen = 0              # เลขรุ่นของการเล่นมาโคร กันเธรดเก่าเล่นซ้อน

        self._build_ui()
        self._load_config()
        self._load_macro_file()
        self._load_warp_macro()
        self._load_channel_macro()
        self._load_monsters()
        self._refresh_anchor_region_label()
        self._refresh_hotkey_ui()
        self._apply_topmost()
        self._start_hotkey_listener()
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        # เช็คอัพเดทอัตโนมัติหลังเปิดโปรแกรม 3 วินาที แล้วเช็คซ้ำเป็นระยะ (แจ้งเตือนไว)
        self._notified_version = None            # เวอร์ชันที่เด้งแจ้งไปแล้ว (กันเด้งซ้ำ)
        self._update_check_interval_ms = 30 * 60 * 1000   # เช็คซ้ำทุก 30 นาที
        self.after(3000, self._schedule_update_check)

    # ---------------------------------------------------------------- UI ----
    def _build_ui(self):
        # ===== แถบหัวโปรแกรม =====
        header = ctk.CTkFrame(self, corner_radius=0, fg_color="#1a1a1a")
        header.pack(fill="x")
        self._header = header
        title_box = ctk.CTkFrame(header, fg_color="transparent")
        title_box.pack(side="left", padx=16, pady=6)
        ctk.CTkLabel(title_box, text="🎮 EasyMacro",
                     font=ctk.CTkFont(size=24, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(title_box, text=DEV_CREDIT, font=ctk.CTkFont(size=10),
                     text_color=GRAY).pack(anchor="w")
        self.status_label = ctk.CTkLabel(header, text="●  พร้อมใช้งาน",
                                         font=ctk.CTkFont(size=15, weight="bold"),
                                         text_color=GRAY)
        self.status_label.pack(side="right", padx=(8, 16))
        self.mini_btn = ctk.CTkButton(header, text="🗕 ย่อ", width=64, height=28,
                                      fg_color="#333333", hover_color="#444444",
                                      command=self._toggle_mini)
        self.mini_btn.pack(side="right", padx=4)
        self.pin_btn = ctk.CTkButton(header, text="📌 บนสุด", width=84, height=28,
                                     fg_color=GREEN, hover_color="#268c60",
                                     command=self._toggle_topmost)
        self.pin_btn.pack(side="right", padx=4)
        # ปุ่มเช็คอัพเดทอยู่แถบหัวตลอด — จอเล็กแค่ไหนก็หาเจอ ไม่ต้องเลื่อนหา
        self.header_upd_btn = ctk.CTkButton(header, text=f"🔄 v{APP_VERSION}", width=96,
                                            height=28, fg_color="#333333",
                                            hover_color="#444444",
                                            command=self._check_update_clicked)
        self.header_upd_btn.pack(side="right", padx=4)

        # ===== แท็บหลัก =====
        self.tabs = ctk.CTkTabview(self, corner_radius=10)
        self.tabs.pack(fill="both", expand=True, padx=12, pady=(6, 0))
        # ชื่อแท็บสั้นๆ — จอเล็ก/หน้าต่างแคบก็เห็นครบทุกแท็บ ไม่ตกขอบ
        tab_click = self.tabs.add("🖱️ คลิก")
        tab_spam = self.tabs.add("⌨️ กดรัว")
        tab_buff = self.tabs.add("⏰ บัพ")
        tab_macro = self.tabs.add("🎬 มาโคร")
        tab_walk = self.tabs.add("🚶 เดิน+จุดยืน")   # เดินออโต้กับเฝ้าจุดยืนทำงานคู่กัน — รวมแท็บเดียว
        tab_aim = self.tabs.add("🌾 ฟาร์ม")
        tab_point = self.tabs.add("🎯 เล็งมอน")
        tab_revive = self.tabs.add("☠️ เกิดใหม่")
        tab_heal = self.tabs.add("💚 ฮีล")
        # แท็บ Data ซ่อนไว้ก่อน — เข้าแล้วหน่วง+ข้อมูลยังไม่ดีพอ ค่อยปรับปรุงทีหลัง
        # (เปิดกลับ: ตั้ง SHOW_DATA_TAB = True)
        tab_data = self.tabs.add("📚 Data") if SHOW_DATA_TAB else None
        tab_hotkey = self.tabs.add("⚙️ ตั้งค่า")
        self._build_clicker_tab(tab_click)
        self._build_spammer_tab(tab_spam)
        self._build_buff_tab(tab_buff)
        self._build_macro_tab(tab_macro)
        self._build_walk_tab(tab_walk)
        self._build_aim_tab(tab_aim)
        self._build_point_tab(tab_point)
        self._build_revive_tab(tab_revive)
        self._build_heal_tab(tab_heal)
        if tab_data is not None:
            self._build_data_tab(tab_data)
        self._build_hotkey_tab(tab_hotkey)

        # ===== แถบปุ่มลัดด้านล่าง =====
        footer = ctk.CTkFrame(self, corner_radius=0, fg_color="#1a1a1a")
        footer.pack(fill="x", side="bottom")
        self._footer = footer
        self.footer_label = ctk.CTkLabel(
            footer, text="", font=ctk.CTkFont(size=13), text_color="#bbbbbb",
            wraplength=530, justify="center")   # จอเล็ก/รายการปุ่มยาว ให้ขึ้นบรรทัดใหม่ ไม่ตกขอบ
        self.footer_label.pack(pady=6)

    @staticmethod
    def _tab_box(tab):
        """กล่องเนื้อหาแท็บแบบเลื่อนขึ้นลงได้ — จอเล็ก/หน้าต่างเตี้ยก็เลื่อนถึงทุกปุ่ม"""
        box = ctk.CTkScrollableFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=2, pady=0)
        return box

    # ---- แท็บ 1: ออโต้คลิก ----
    def _build_clicker_tab(self, tab):
        box = self._tab_box(tab)

        ctk.CTkLabel(box, text="คลิกเม้าส์ซ้ำๆ อัตโนมัติ เช่น ฟาร์มของ / โจมตีรัว",
                     text_color="#aaaaaa").pack(anchor="w", pady=(4, 10))

        # ความเร็วในการคลิก
        row1 = ctk.CTkFrame(box)
        row1.pack(fill="x", pady=6)
        ctk.CTkLabel(row1, text="⏱️ คลิกทุกๆ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.click_interval = ctk.CTkEntry(row1, width=90, justify="center")
        self.click_interval.insert(0, "100")
        self.click_interval.pack(side="left")
        ctk.CTkLabel(row1, text="มิลลิวินาที  (100 = คลิก 10 ครั้ง/วินาที)").pack(side="left", padx=8)

        # ปุ่มเม้าส์ที่ใช้
        row2 = ctk.CTkFrame(box)
        row2.pack(fill="x", pady=6)
        ctk.CTkLabel(row2, text="🖱️ ปุ่มที่คลิก", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 10), pady=10)
        self.click_button = ctk.CTkSegmentedButton(row2, values=["ซ้าย", "ขวา"])
        self.click_button.set("ซ้าย")
        self.click_button.pack(side="left")

        # ตำแหน่งที่คลิก
        row3 = ctk.CTkFrame(box)
        row3.pack(fill="x", pady=6)
        ctk.CTkLabel(row3, text="📍 ตำแหน่ง", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 10), pady=10)
        self.click_mode = ctk.CTkSegmentedButton(
            row3, values=["ตามเม้าส์", "จุดที่กำหนด"], command=self._on_click_mode)
        self.click_mode.set("ตามเม้าส์")
        self.click_mode.pack(side="left")
        self.pick_pos_btn = ctk.CTkButton(row3, text="เลือกจุด (นับถอยหลัง 3 วิ)",
                                          width=170, command=self._pick_position, state="disabled")
        self.pick_pos_btn.pack(side="left", padx=10)
        self.click_pos = None
        self.pos_label = ctk.CTkLabel(box, text="", text_color=ORANGE)
        self.pos_label.pack(anchor="w", padx=12)

        # ปุ่มเริ่ม/หยุด
        self.clicker_btn = ctk.CTkButton(
            box, text="▶  เริ่มออโต้คลิก  (F6)", height=52,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_clicker)
        self.clicker_btn.pack(fill="x", pady=(18, 6))

    # ---- แท็บ 2: กดปุ่มรัว ----
    def _build_spammer_tab(self, tab):
        box = self._tab_box(tab)

        ctk.CTkLabel(box, text="กดปุ่มคีย์บอร์ดซ้ำๆ เช่น กดสกิล 1,2,3 วนไปเรื่อยๆ",
                     text_color="#aaaaaa").pack(anchor="w", pady=(4, 10))

        row1 = ctk.CTkFrame(box)
        row1.pack(fill="x", pady=6)
        ctk.CTkLabel(row1, text="⌨️ ปุ่มที่จะกด", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.spam_keys = ctk.CTkEntry(row1, width=200, justify="center",
                                      placeholder_text="เช่น 1,2,3 หรือ e")
        self.spam_keys.insert(0, "1")
        self.spam_keys.pack(side="left")
        ctk.CTkLabel(box, text="ใส่หลายปุ่มคั่นด้วยลูกน้ำ ( , ) โปรแกรมจะกดวนตามลำดับ\n"
                              "ปุ่มพิเศษพิมพ์ชื่อได้ เช่น space, enter, shift, f1",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(0, 4))

        row2 = ctk.CTkFrame(box)
        row2.pack(fill="x", pady=6)
        ctk.CTkLabel(row2, text="⏱️ กดทุกๆ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.spam_interval = ctk.CTkEntry(row2, width=90, justify="center")
        self.spam_interval.insert(0, "500")
        self.spam_interval.pack(side="left")
        ctk.CTkLabel(row2, text="มิลลิวินาที  (500 = กด 2 ครั้ง/วินาที)").pack(side="left", padx=8)

        self.spammer_btn = ctk.CTkButton(
            box, text="▶  เริ่มกดปุ่มรัว  (F7)", height=52,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_spammer)
        self.spammer_btn.pack(fill="x", pady=(18, 6))

    # ---- แท็บ 3: กดบัพ ----
    def _build_buff_tab(self, tab):
        box = self._tab_box(tab)

        ctk.CTkLabel(box, text="กดปุ่มบัพให้อัตโนมัติตามเวลา แต่ละปุ่มตั้งวินาทีแยกกันได้\n"
                              "เช่น บัพ F1 ทุก 60 วิ, ยาเพิ่มพลัง 2 ทุก 180 วิ",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 8))

        # หัวตาราง
        head = ctk.CTkFrame(box, fg_color="transparent")
        head.pack(fill="x")
        ctk.CTkLabel(head, text="ใช้", width=50).pack(side="left", padx=(10, 4))
        ctk.CTkLabel(head, text="ปุ่มบัพ", width=90).pack(side="left", padx=4)
        ctk.CTkLabel(head, text="กดทุกๆ (วินาที)", width=110).pack(side="left", padx=4)
        ctk.CTkLabel(head, text="สถานะ").pack(side="left", padx=8)

        # ช่องบัพ 5 ช่อง
        self.buff_rows = []
        for i in range(5):
            row = ctk.CTkFrame(box)
            row.pack(fill="x", pady=3)
            enabled = ctk.CTkCheckBox(row, text="", width=50)
            enabled.pack(side="left", padx=(14, 0), pady=7)
            key = ctk.CTkEntry(row, width=90, justify="center",
                               placeholder_text=f"เช่น f{i + 1}")
            key.pack(side="left", padx=4)
            secs = ctk.CTkEntry(row, width=110, justify="center",
                                placeholder_text="เช่น 60")
            secs.pack(side="left", padx=4)
            status = ctk.CTkLabel(row, text="—", text_color="#888888", anchor="w")
            status.pack(side="left", padx=8, fill="x", expand=True)
            self.buff_rows.append({"enabled": enabled, "key": key,
                                   "secs": secs, "status": status})

        rowg = ctk.CTkFrame(box)
        rowg.pack(fill="x", pady=(6, 0))
        ctk.CTkLabel(rowg, text="⏳ หน่วงระหว่างบัพ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=8)
        self.buff_gap = ctk.CTkEntry(rowg, width=90, justify="center")
        self.buff_gap.insert(0, "800")
        self.buff_gap.pack(side="left")
        ctk.CTkLabel(rowg, text="มิลลิวินาที — ร่ายบัพ 1 ตัวแล้วเว้นช่วงก่อนกดตัวถัดไป (กันร่ายชนกัน)").pack(side="left", padx=8)

        ctk.CTkLabel(box, text="ติ๊ก ✔ เฉพาะช่องที่จะใช้  เริ่มทำงานแล้วจะกดทีละตัวตามคิว เว้นช่วงตามหน่วงที่ตั้ง แล้วนับเวลารอบถัดไป",
                     text_color="#888888").pack(anchor="w", padx=4, pady=(6, 0))

        self.buff_btn = ctk.CTkButton(
            box, text="▶  เริ่มกดบัพ  (F10)", height=52,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_buff)
        self.buff_btn.pack(fill="x", pady=(14, 6))

    def toggle_buff(self):
        if self.buff_running.is_set():
            self.buff_running.clear()
        else:
            # รวมเฉพาะช่องที่ติ๊กใช้และกรอกครบ
            buffs = []
            for i, row in enumerate(self.buff_rows):
                if not row["enabled"].get():
                    row["status"].configure(text="—", text_color="#888888")
                    continue
                key = row["key"].get().strip().lower()
                try:
                    secs = float(row["secs"].get())
                except ValueError:
                    secs = 0
                if not key or secs < 1:
                    row["status"].configure(text="⚠️ กรอกปุ่มและวินาที (อย่างน้อย 1)",
                                            text_color=ORANGE)
                    return
                buffs.append({"idx": i, "key": key, "secs": secs})
            if not buffs:
                self.buff_rows[0]["status"].configure(text="⚠️ ยังไม่ได้ติ๊กใช้ช่องไหนเลย",
                                                      text_color=ORANGE)
                return
            bg_hwnd = None
            if self.bg_switch.get():
                bg_hwnd = self._bg_target()
                if not bg_hwnd:
                    return
            try:
                gap = max(0, int(self.buff_gap.get())) / 1000.0
            except ValueError:
                gap = 0.8
            self.buff_running.set()
            threading.Thread(target=self._buff_loop, args=(buffs, gap, bg_hwnd),
                             daemon=True).start()
        self._update_buff_ui()

    def _buff_loop(self, buffs, gap, bg_hwnd=None):
        """กดบัพทีละตัวตามคิว — บัพร่ายพร้อมกันไม่ได้ เลยเว้นช่วง gap วิ หลังร่ายแต่ละตัว
        ตัวที่ถึงเวลาแต่ยังติดหน่วงจะรอคิว แล้วโดนกดทันทีที่พ้นช่วงหน่วง"""
        now = time.time()
        for b in buffs:
            b["next"] = now   # รอบแรกทุกตัวเข้าคิวทันที (ทยอยกดตามหน่วง)
        last_press = 0.0
        last_ui = 0.0
        while self.buff_running.is_set():
            if bg_hwnd and not _user32.IsWindow(bg_hwnd):
                self.buff_running.clear()   # หน้าต่างเกมถูกปิด — หยุดเอง
                break
            now = time.time()
            due = [b for b in buffs if now >= b["next"]]
            if due and now - last_press >= gap:
                b = due[0]   # กดตัวเดียวต่อรอบหน่วง เรียงตามลำดับช่องบนจอ
                try:
                    if bg_hwnd:
                        bg_key_press(bg_hwnd, b["key"])
                    else:
                        pydirectinput.press(b["key"])
                except Exception:
                    pass
                last_press = now
                b["next"] = now + b["secs"]
            if now - last_ui >= 0.2:
                last_ui = now
                for b in buffs:
                    if now >= b["next"]:
                        self.after(0, self._set_buff_status, b["idx"],
                                   "⌛ ถึงเวลาแล้ว — รอคิวร่าย (เว้นช่วงกันชนกัน)", ORANGE)
                    else:
                        remain = max(0, int(b["next"] - now))
                        self.after(0, self._set_buff_status, b["idx"],
                                   f"✅ อีก {remain} วิ กดอีกครั้ง", GREEN)
            time.sleep(0.05)
        for b in buffs:
            self.after(0, self._set_buff_status, b["idx"], "หยุดแล้ว", "#888888")
        self.after(0, self._update_buff_ui)

    def _set_buff_status(self, idx, text, color):
        self.buff_rows[idx]["status"].configure(text=text, text_color=color)

    def _update_buff_ui(self):
        hk = self._hk("buff")
        if self.buff_running.is_set():
            self.buff_btn.configure(text=f"⏹  หยุดกดบัพ  ({hk})", fg_color=RED, hover_color="#c04545")
        else:
            self.buff_btn.configure(text=f"▶  เริ่มกดบัพ  ({hk})", fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    # ---- แท็บ 4: บันทึกมาโคร ----
    def _build_macro_tab(self, tab):
        box = self._tab_box(tab)

        ctk.CTkLabel(box, text="อัดการกดปุ่ม+คลิกเม้าส์ของเรา แล้วให้โปรแกรมเล่นซ้ำให้",
                     text_color="#aaaaaa").pack(anchor="w", pady=(4, 10))

        row1 = ctk.CTkFrame(box)
        row1.pack(fill="x", pady=6)
        ctk.CTkLabel(row1, text="🔁 เล่นซ้ำ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.macro_loops = ctk.CTkEntry(row1, width=90, justify="center")
        self.macro_loops.insert(0, "1")
        self.macro_loops.pack(side="left")
        ctk.CTkLabel(row1, text="รอบ  (ใส่ 0 = วนไม่หยุดจนกว่าจะกด F9)").pack(side="left", padx=8)

        self.record_moves = ctk.CTkCheckBox(box, text="บันทึกการเลื่อนเม้าส์ด้วย (ไฟล์จะใหญ่ขึ้น)")
        self.record_moves.pack(anchor="w", padx=12, pady=6)

        self.macro_info = ctk.CTkLabel(box, text="ยังไม่มีมาโครที่บันทึกไว้", text_color=ORANGE)
        self.macro_info.pack(anchor="w", padx=12, pady=(4, 8))

        self.record_btn = ctk.CTkButton(
            box, text="⏺  เริ่มบันทึก  (F8)", height=48,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color=RED, hover_color="#c04545",
            command=self.toggle_record)
        self.record_btn.pack(fill="x", pady=6)

        self.play_btn = ctk.CTkButton(
            box, text="▶  เล่นมาโคร  (F9)", height=48,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_play)
        self.play_btn.pack(fill="x", pady=6)

    # ---- แท็บ 5: เดินออโต้ ----
    def _build_walk_tab(self, tab):
        box = self._tab_box(tab)

        ctk.CTkLabel(box, text="เดินอัตโนมัติด้วยปุ่ม W A S D ตามรูปแบบที่เลือก\n"
                              "จุดที่ยืนตอนกดเริ่ม = จุดกึ่งกลางที่มาร์คไว้ เดินครบรอบจะกลับมาจุดเดิมเสมอ",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 10))

        row1 = ctk.CTkFrame(box)
        row1.pack(fill="x", pady=6)
        ctk.CTkLabel(row1, text="🧭 รูปแบบเดิน", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 10), pady=10)
        self.walk_pattern = ctk.CTkSegmentedButton(row1, values=list(WALK_PATTERNS))
        self.walk_pattern.set("⭕ วงกลม")
        self.walk_pattern.pack(side="left")

        row2 = ctk.CTkFrame(box)
        row2.pack(fill="x", pady=6)
        ctk.CTkLabel(row2, text="⏱️ เดินช่วงละ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.walk_step = ctk.CTkEntry(row2, width=90, justify="center")
        self.walk_step.insert(0, "1.0")
        self.walk_step.pack(side="left")
        ctk.CTkLabel(row2, text="วินาที  (ยิ่งมาก ยิ่งเดินไกลจากจุดกึ่งกลาง)").pack(side="left", padx=8)

        row3 = ctk.CTkFrame(box)
        row3.pack(fill="x", pady=6)
        ctk.CTkLabel(row3, text="💤 พักครบรอบ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.walk_pause = ctk.CTkEntry(row3, width=90, justify="center")
        self.walk_pause.insert(0, "0")
        self.walk_pause.pack(side="left")
        ctk.CTkLabel(row3, text="วินาที  (หยุดยืนที่จุดกึ่งกลางก่อนเริ่มรอบใหม่)").pack(side="left", padx=8)

        ctk.CTkLabel(box, text="⭕ วงกลม = เดินวนรอบจุดที่ยืน 8 ทิศ   ➖ เส้นตรง = เดินขึ้น-ลงผ่านจุดที่ยืน\n"
                              "➕ บวก = เดินออกทีละแขน บน/ขวา/ล่าง/ซ้าย แล้วกลับจุดกึ่งกลางทุกครั้ง\n"
                              "⬛ สี่เหลี่ยม = เดินตามขอบกรอบรอบจุดที่ยืน   📐 ตัวแอล = เดินรูป L แล้วย้อนกลับ\n"
                              "🎲 สุ่มเดิน = สุ่มทิศเดินใหม่ทุกรอบแบบไม่ซ้ำ แต่เดินย้อนกลับมาจุดตั้งต้นก่อนเริ่มรอบใหม่เสมอ",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(4, 0))

        self.walk_btn = ctk.CTkButton(
            box, text="▶  เริ่มเดินออโต้  (F11)", height=52,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_walk)
        self.walk_btn.pack(fill="x", pady=(16, 6))

        # ---- ส่วนเฝ้าจุดยืน (รวมมาไว้แท็บเดียวกับเดิน — สองระบบนี้ทำงานคู่กัน) ----
        ctk.CTkFrame(box, height=2, fg_color="#3a3a3a").pack(fill="x", pady=(14, 4))
        ctk.CTkLabel(box, text="📍 เฝ้าจุดยืน", font=ctk.CTkFont(size=16, weight="bold")
                     ).pack(anchor="w", padx=8, pady=(4, 0))
        self._build_anchor_section(box)

    def toggle_walk(self):
        if self.walk_running.is_set():
            self.walk_running.clear()
        else:
            try:
                step = max(0.1, float(self.walk_step.get()))
            except ValueError:
                step = 1.0
            try:
                pause = max(0.0, float(self.walk_pause.get()))
            except ValueError:
                pause = 0.0
            seq = WALK_PATTERNS.get(self.walk_pattern.get(), WALK_PATTERNS["⭕ วงกลม"])
            self.walk_running.set()
            threading.Thread(target=self._walk_loop, args=(seq, step, pause), daemon=True).start()
        self._update_walk_ui()

    def _walk_loop(self, seq, step, pause):
        held = []
        try:
            while self.walk_running.is_set():
                # โหมดสุ่มเดิน (seq=None): จับสลากเส้นทางใหม่ทุกรอบ — ขากลับย้อนทางเดิมเสมอ
                for keys in (seq if seq is not None else _random_walk_cycle()):
                    # ระบบเฝ้าจุดยืนกำลังใช้ปุ่ม WASD อยู่ — พักเดินจนกว่าจะเสร็จ
                    while self.walk_paused.is_set() and self.walk_running.is_set():
                        time.sleep(0.05)
                    if not self.walk_running.is_set():
                        break
                    self._walk_at_rest.clear()
                    for k in keys:
                        pydirectinput.keyDown(k)
                        held.append(k)
                    self._sleep_unless_stopped(self.walk_running, step)
                    for k in keys:
                        pydirectinput.keyUp(k)
                    held.clear()
                    self._walk_at_rest.set()
                if pause > 0 and self.walk_running.is_set():
                    self._sleep_unless_stopped(self.walk_running, pause)
        finally:
            # ถูกสั่งหยุดกลางทาง — ปล่อยปุ่มที่กดค้างให้หมด จะได้ไม่เดินต่อเองในเกม
            for k in held:
                try:
                    pydirectinput.keyUp(k)
                except Exception:
                    pass
            self._walk_at_rest.set()
        self.after(0, self._update_walk_ui)

    def _update_walk_ui(self):
        hk = self._hk("walk")
        if self.walk_running.is_set():
            self.walk_btn.configure(text=f"⏹  หยุดเดิน  ({hk})", fg_color=RED, hover_color="#c04545")
        else:
            self.walk_btn.configure(text=f"▶  เริ่มเดินออโต้  ({hk})", fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    # ---- แท็บ 6: เฝ้าจุดยืน (อิงแผนที่ในเกม) ----
    def _build_anchor_section(self, box):
        ctk.CTkLabel(box, text="💡 ระบบจำตำแหน่ง 'วงฟ้าตัวเรา' บนแผนที่ขวาบนเป็นหลัก — ซูมแผนที่ในเกม\n"
                              "ให้ใกล้ที่สุด (กด + บนแผนที่) จะยิ่งจับตำแหน่งแม่นและเดินกลับตรงจุดเป๊ะขึ้น",
                     text_color="#7fbf9f", justify="left").pack(anchor="w", padx=8, pady=(2, 4))
        ctk.CTkLabel(box, text="มาร์คจุดที่ยืนจากแผนที่มุมขวาบนของเกม (เช่น SpiritVale) แล้วเฝ้าไว้ตลอด\n"
                              "ถ้าตัวละครหลุดจากจุด โปรแกรมจะมองแผนที่แล้วเดิน WASD กลับมายืนจุดกึ่งกลางเดิมให้เอง",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 8))

        row1 = ctk.CTkFrame(box)
        row1.pack(fill="x", pady=5)
        ctk.CTkLabel(row1, text="🗺️ กรอบแผนที่", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 8), pady=10)
        ctk.CTkButton(row1, text="🔍 หาอัตโนมัติ", width=120,
                      command=self._auto_find_map_region).pack(side="left", padx=4)
        ctk.CTkButton(row1, text="🖱 ลากกรอบเอง", width=120,
                      fg_color="#444444", hover_color="#555555",
                      command=self._pick_anchor_region).pack(side="left", padx=4)
        self.anchor_region_label = ctk.CTkLabel(row1, text="", text_color="#888888")
        self.anchor_region_label.pack(side="left", padx=8)

        row2 = ctk.CTkFrame(box)
        row2.pack(fill="x", pady=5)
        ctk.CTkLabel(row2, text="⏱️ เช็คทุกๆ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.anchor_interval = ctk.CTkEntry(row2, width=90, justify="center")
        self.anchor_interval.insert(0, "30")
        self.anchor_interval.pack(side="left")
        ctk.CTkLabel(row2, text="วินาที").pack(side="left", padx=(8, 20))
        ctk.CTkLabel(row2, text="🎯 ยอมเพี้ยนได้", font=ctk.CTkFont(size=14)).pack(side="left", padx=(0, 6))
        self.anchor_tol = ctk.CTkEntry(row2, width=70, justify="center")
        self.anchor_tol.insert(0, "3")
        self.anchor_tol.pack(side="left")
        ctk.CTkLabel(row2, text="พิกเซล").pack(side="left", padx=8)

        ctk.CTkLabel(box, text="ตอนกดเริ่ม โปรแกรมจะแคปแผนที่เก็บเป็นภาพจุดยืนให้อัตโนมัติ (บันทึกไว้ที่ anchor.png)\n"
                              "ทดสอบ: มาร์คจุด → เดินหนีในเกม → กด 📏 วัดระยะ ดูตัวเลขว่าถูกทิศไหม (ไม่ขยับตัวละคร)\n"
                              "ถ้าเดินกลับผิดทิศ ใช้สวิตช์สลับแกนในแท็บ 🌾 ฟาร์มมอน (ใช้ค่าเดียวกัน)",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(2, 4))

        rowb = ctk.CTkFrame(box, fg_color="transparent")
        rowb.pack(fill="x", pady=(6, 0))
        ctk.CTkButton(rowb, text="📸 มาร์คจุดยืนใหม่เดี๋ยวนี้", height=36, width=190,
                      fg_color="#444444", hover_color="#555555",
                      command=self._mark_anchor).pack(side="left", padx=(0, 8))
        ctk.CTkButton(rowb, text="📏 วัดระยะตอนนี้", height=36, width=130,
                      fg_color="#444444", hover_color="#555555",
                      command=self._test_anchor_now).pack(side="left", padx=(0, 8))
        self.anchor_status = ctk.CTkLabel(rowb, text="ยังไม่ได้มาร์คจุดยืน", text_color=ORANGE, anchor="w")
        self.anchor_status.pack(side="left", fill="x", expand=True)

        self.anchor_btn = ctk.CTkButton(
            box, text="▶  เริ่มเฝ้าจุดยืน  (F12)", height=52,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_anchor)
        self.anchor_btn.pack(fill="x", pady=(14, 6))

    def _refresh_anchor_region_label(self):
        x1, y1, x2, y2 = self.anchor_region
        self.anchor_region_label.configure(
            text=f"({x1},{y1}) → ({x2},{y2})  ขนาด {x2 - x1}×{y2 - y1}", text_color="#888888")

    def _pick_anchor_region(self):
        """ตั้งกรอบแผนที่จุดยืน: ลากคลุมครั้งเดียวบนม่านทึบ (แบบเครื่องมือแคปหน้าจอ)"""
        if self.anchor_running.is_set():
            return

        def done(region):
            if not region or region[2] - region[0] < 40 or region[3] - region[1] < 40:
                self.anchor_region_label.configure(
                    text="⚠️ ยกเลิก/กรอบเล็กไป (ต้องกว้างเกิน 40px) ลองใหม่", text_color=ORANGE)
                return
            self.anchor_region = region
            self._anchor_img = None   # เปลี่ยนกรอบแล้ว ภาพจุดยืนเดิมใช้ไม่ได้ ต้องมาร์คใหม่
            self._anchor_dot = None
            self._save_config()
            self._refresh_anchor_region_label()
            self.anchor_status.configure(text="✅ ตั้งกรอบแผนที่แล้ว — กดเริ่มเฝ้าจุดยืนได้เลย",
                                         text_color=GREEN)

        self._select_region_overlay(done)

    def _grab_minimap(self):
        from PIL import ImageGrab
        x1, y1, x2, y2 = self.anchor_region
        return ImageGrab.grab(bbox=(x1, y1, x2, y2)).convert("L")

    def _mark_anchor(self):
        """มาร์คจุดยืน: จำตำแหน่งวงฟ้าตัวเราบนแผนที่ขวาบน (วิธีหลัก แม่นสุด — ยิ่งซูม
        แผนที่ในเกมใกล้สุดยิ่งละเอียด) + เก็บภาพแผนที่ไว้เป็นวิธีสำรอง"""
        from PIL import Image
        try:
            bgr = grab_bgr(self.anchor_region)
        except Exception as e:
            self.anchor_status.configure(text=f"⚠️ แคปหน้าจอไม่ได้: {e}", text_color=RED)
            return False
        img = Image.fromarray(bgr[:, :, ::-1]).convert("L")
        self._anchor_img = img
        self._anchor_dot = find_player_dot(bgr)
        try:
            img.save(os.path.join(APP_DIR, "anchor.png"))
        except Exception:
            pass
        if self._anchor_dot:
            self.anchor_status.configure(
                text=f"📸 มาร์คแล้ว — จำตำแหน่งวงฟ้าตัวเราบนแผนที่ ({self._anchor_dot[0]:.0f},"
                     f"{self._anchor_dot[1]:.0f})", text_color=GREEN)
        else:
            self.anchor_status.configure(
                text="📸 มาร์คด้วยภาพแผนที่ (ไม่เห็นวงฟ้าตัวเรา — ซูมแผนที่ในเกมให้ใกล้สุดจะแม่นขึ้น)",
                text_color=ORANGE)
        return True

    def _anchor_offset(self):
        """ระยะที่หลุดจากจุดยืน — ค่าที่คืน = ทิศที่ต้องเดินกลับ (แบบแผนเดียวกับ _minimap_shift)

        มุม top-down: เรดาร์ centered ที่ตัวเรา (ตัวเรานิ่งกลาง พื้นหลังแผนที่เลื่อนตอนเดิน)
        จึงเทียบ 'พื้นหลังแผนที่' ที่เลื่อน = การเดินจริง (จุดอ้างอิงชัดในมุมนี้) — แม่นกว่า
        การหาตัวเรา(ที่นิ่งกลางเสมอ) เยอะ"""
        from PIL import Image
        bgr = grab_bgr(self.anchor_region)
        cur = Image.fromarray(bgr[:, :, ::-1]).convert("L")
        return _minimap_shift(self._anchor_img, cur)

    def toggle_anchor(self):
        if self.anchor_running.is_set():
            self.anchor_running.clear()
        else:
            try:
                import numpy   # noqa: F401 — เช็คว่าไลบรารีพร้อม
                from PIL import ImageGrab   # noqa: F401
            except ImportError:
                self.anchor_status.configure(
                    text="⚠️ ขาดไลบรารี pillow/numpy — เปิดไฟล์ ติดตั้งครั้งแรก.bat อีกรอบ",
                    text_color=RED)
                return
            try:
                interval = max(3.0, float(self.anchor_interval.get()))
            except ValueError:
                interval = 30.0
            try:
                tol = max(1, int(float(self.anchor_tol.get())))
            except ValueError:
                tol = 3
            if not self._mark_anchor():   # มาร์คจุดที่ยืนตอนนี้ไว้เสมอ
                return
            swap_lr = bool(self.walk_swap_lr.get())
            swap_ud = bool(self.walk_swap_ud.get())
            self._focus_game_window()   # ปุ่ม WASD ตอนเดินกลับจะได้ลงเกมแน่ๆ
            self.anchor_running.set()
            threading.Thread(target=self._anchor_loop,
                             args=(interval, tol, swap_lr, swap_ud),
                             daemon=True).start()
        self._update_anchor_ui()

    def _anchor_loop(self, interval, tol, swap_lr, swap_ud):
        while self.anchor_running.is_set():
            self._sleep_unless_stopped(self.anchor_running, interval)
            if not self.anchor_running.is_set():
                break
            self._correct_position(tol, swap_lr, swap_ud)
        self.after(0, self._update_anchor_ui)

    def _test_anchor_now(self):
        """วัดว่าตอนนี้ห่างจากจุดยืนที่มาร์คไว้เท่าไหร่ แล้วโชว์ตัวเลข — ไม่ขยับตัวละคร
        ไว้ทดสอบว่าโปรแกรมอ่านแผนที่ถูกไหม: เดินหนีในเกมเอง แล้วกดปุ่มนี้ดูค่า"""
        if self._anchor_img is None:
            self.anchor_status.configure(text="⚠️ ยังไม่ได้มาร์คจุดยืน — กด 📸 มาร์คก่อน",
                                         text_color=ORANGE)
            return

        def work():
            try:
                dx, dy = self._anchor_offset()
            except Exception as e:
                self._set_anchor_status(f"⚠️ {str(e) or type(e).__name__}", RED)
                return
            lr = ("ขวา" if dx > 0 else "ซ้าย") if dx else ""
            ud = ("ล่าง" if dy > 0 else "บน") if dy else ""
            tis = " ".join(t for t in (lr, ud) if t) or "ตรงจุดพอดี"
            self._set_anchor_status(
                f"📏 ห่างจุดยืน x={dx}, y={dy} px (ต้องเดินกลับทาง: {tis}) — "
                f"เดินในเกมแล้วกดซ้ำ เช็คว่าตัวเลขวิ่งถูกทิศ", GREEN if tis != "ตรงจุดพอดี" else GRAY)

        threading.Thread(target=work, daemon=True).start()

    def _set_anchor_status(self, text, color):
        self.after(0, lambda: self.anchor_status.configure(text=text, text_color=color))

    def _correct_position(self, tol, swap_lr=False, swap_ud=False):
        """เทียบแผนที่กับภาพจุดยืน ถ้าหลุดจุดให้เดิน WASD กลับ เช็คซ้ำทุกก้าวจนตรง"""
        self.walk_paused.set()               # ขอให้เดินออโต้พัก จะได้ไม่แย่งปุ่มกัน
        self._walk_at_rest.wait(timeout=3)
        held = []
        try:
            for _ in range(60):              # กันลูปค้าง: แก้ได้มากสุด ~60 ก้าวต่อรอบ
                if not self.anchor_running.is_set():
                    return
                dx, dy = self._anchor_offset()
                if abs(dx) <= tol and abs(dy) <= tol:
                    self._set_anchor_status(
                        f"✅ อยู่ตรงจุดยืน (เพี้ยน {abs(dx)},{abs(dy)} px)", GREEN)
                    return
                self._set_anchor_status(f"🚶 เดินกลับจุดยืน... (ห่าง {dx},{dy} px)", ORANGE)
                # ทิศที่พื้นหลังแผนที่เลื่อน = ทิศที่ต้องเดินกลับ (ดูคำอธิบายใน _minimap_shift)
                # สลับแกนได้ด้วยสวิตช์เดียวกับแท็บฟาร์มมอน — เผื่อเกมกลับทิศ
                keys = []
                if abs(dx) > tol:
                    k = "d" if dx > 0 else "a"
                    keys.append({"a": "d", "d": "a"}[k] if swap_lr else k)
                if abs(dy) > tol:
                    k = "s" if dy > 0 else "w"
                    keys.append({"w": "s", "s": "w"}[k] if swap_ud else k)
                for k in keys:
                    pydirectinput.keyDown(k)
                    held.append(k)
                time.sleep(0.15)             # เดินก้าวสั้นๆ แล้ววัดใหม่ ค่อยๆ เข้าเป้า
                for k in keys:
                    pydirectinput.keyUp(k)
                held = []
                time.sleep(0.30)             # รอตัวละครหยุดนิ่งก่อนแคปวัดรอบถัดไป
            self._set_anchor_status(
                "⚠️ เดินกลับไม่ถึงจุดยืน (ฉากอาจเปลี่ยนไปมาก) จะลองใหม่รอบหน้า", RED)
        except Exception as e:
            self._set_anchor_status(f"⚠️ {str(e) or type(e).__name__}", RED)
        finally:
            for k in held:
                try:
                    pydirectinput.keyUp(k)
                except Exception:
                    pass
            self.walk_paused.clear()

    def _update_anchor_ui(self):
        hk = self._hk("anchor")
        if self.anchor_running.is_set():
            self.anchor_btn.configure(text=f"⏹  หยุดเฝ้าจุดยืน  ({hk})", fg_color=RED, hover_color="#c04545")
        else:
            self.anchor_btn.configure(text=f"▶  เริ่มเฝ้าจุดยืน  ({hk})", fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    # ---- แท็บ 7: ฟาร์มมอน (อ่าน minimap เดินเข้าหามอน + ตีอัตโนมัติ) ----
    def _build_aim_tab(self, tab):
        box = self._tab_box(tab)

        ctk.CTkLabel(box, text="อ่านจุดแดง(มอน)บนแผนที่มุมขวาบน แล้วเดิน WASD เข้าหามอนใกล้สุด พอถึงก็ตีให้อัตโนมัติ\n"
                              "ใช้กับเกมที่ไม่พับหน้าต่าง — เกมต้องเป็นหน้าต่างที่โฟกัสอยู่ (บอทกดคีย์เข้าเกมโดยตรง)",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 8))

        r1 = ctk.CTkFrame(box)
        r1.pack(fill="x", pady=4)
        ctk.CTkButton(r1, text="🔍 หาแผนที่อัตโนมัติ", width=170,
                      command=self._auto_find_map_region).pack(side="left", padx=(12, 6), pady=8)
        ctk.CTkButton(r1, text="🖱 ลากกรอบเอง", width=130,
                      fg_color="#444444", hover_color="#555555",
                      command=self._pick_aim_region).pack(side="left", padx=(0, 8))
        self.aim_region_label = ctk.CTkLabel(r1, text="", text_color="#888888")
        self.aim_region_label.pack(side="left", padx=6)

        r2 = ctk.CTkFrame(box)
        r2.pack(fill="x", pady=4)
        ctk.CTkLabel(r2, text="⚔️ ปุ่มโจมตี", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.attack_keys = ctk.CTkEntry(r2, width=150, justify="center",
                                        placeholder_text="เช่น 1,2,3 หรือ leftclick")
        self.attack_keys.insert(0, "1")
        self.attack_keys.pack(side="left")
        ctk.CTkLabel(r2, text="หลายปุ่มคั่น , กดวน | leftclick = คลิกซ้าย").pack(side="left", padx=8)

        r2b = ctk.CTkFrame(box)
        r2b.pack(fill="x", pady=4)
        ctk.CTkLabel(r2b, text="🎯 แบบสกิล", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 8), pady=8)
        self.skill_mode = ctk.CTkSegmentedButton(
            r2b, values=["AOE วงกว้าง", "เล็งตัว (เม้าส์ชี้มอน)"], command=lambda _v: self._save_config())
        self.skill_mode.set("AOE วงกว้าง")
        self.skill_mode.pack(side="left")
        self.aim_tune_btn = ctk.CTkButton(r2b, text="🔧 จูนเล็งใหม่", width=120,
                                          fg_color="#444444", hover_color="#555555",
                                          command=self._auto_tune_aim)
        self.aim_tune_btn.pack(side="left", padx=(14, 6))
        self.aim_cal_label = ctk.CTkLabel(r2b, text="ยังไม่จูน (จะจูนเองตอนเริ่มฟาร์ม)",
                                          text_color="#888888")
        self.aim_cal_label.pack(side="left", padx=4)

        r3 = ctk.CTkFrame(box)
        r3.pack(fill="x", pady=4)
        ctk.CTkLabel(r3, text="⏱️ ตีตัวละ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.attack_secs = ctk.CTkEntry(r3, width=60, justify="center")
        self.attack_secs.insert(0, "3")
        self.attack_secs.pack(side="left")
        ctk.CTkLabel(r3, text="วิ").pack(side="left", padx=(4, 14))
        ctk.CTkLabel(r3, text="🚶 เดินก้าวละ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(0, 6))
        self.walk_step_secs = ctk.CTkEntry(r3, width=60, justify="center")
        self.walk_step_secs.insert(0, "0.4")
        self.walk_step_secs.pack(side="left")
        ctk.CTkLabel(r3, text="วิ").pack(side="left", padx=(4, 14))
        ctk.CTkLabel(r3, text="🎯 ระยะถึงตัว", font=ctk.CTkFont(size=14)).pack(side="left", padx=(0, 6))
        self.reach_px = ctk.CTkEntry(r3, width=56, justify="center")
        self.reach_px.insert(0, "22")
        self.reach_px.pack(side="left")
        ctk.CTkLabel(r3, text="px").pack(side="left", padx=4)

        r_leash = ctk.CTkFrame(box)
        r_leash.pack(fill="x", pady=4)
        self.leash_on = ctk.CTkSwitch(
            r_leash, text="📍 ปักหลักจุดเริ่ม — หามอนในรัศมี", font=ctk.CTkFont(size=14),
            command=self._save_config)
        self.leash_on.pack(side="left", padx=(12, 4), pady=6)
        self.leash_r = ctk.CTkEntry(r_leash, width=52, justify="center")
        self.leash_r.insert(0, "70")
        self.leash_r.pack(side="left")
        ctk.CTkLabel(r_leash, text="px รอบจุดยืน แล้วกลับจุดเดิม (ไม่ไล่มอนไกล/หลังกำแพง)"
                     ).pack(side="left", padx=4)

        r_aoe = ctk.CTkFrame(box)
        r_aoe.pack(fill="x", pady=4)
        self.aoe_group = ctk.CTkSwitch(
            r_aoe, text="💥 เดินเข้ากลุ่มมอนหนาแน่นแล้วสาดสกิล (เหมาะกับสกิล AOE วงกว้าง)",
            font=ctk.CTkFont(size=14), command=self._save_config)
        self.aoe_group.pack(side="left", padx=(12, 4), pady=6)

        r_flee = ctk.CTkFrame(box)
        r_flee.pack(fill="x", pady=4)
        self.flee_hp_on = ctk.CTkSwitch(
            r_flee, text="🏃 เลือดต่ำกว่า", font=ctk.CTkFont(size=14),
            command=self._save_config)
        self.flee_hp_on.pack(side="left", padx=(12, 4), pady=6)
        self.flee_hp_pct = ctk.CTkEntry(r_flee, width=44, justify="center")
        self.flee_hp_pct.insert(0, "30")
        self.flee_hp_pct.pack(side="left")
        ctk.CTkLabel(r_flee, text="% ให้ถอยหนีออกจากกลุ่มมอนก่อน (แล้วค่อยฮีล) — กันโดนรุมตาย"
                     ).pack(side="left", padx=4)

        r_lim = ctk.CTkFrame(box)
        r_lim.pack(fill="x", pady=4)
        ctk.CTkLabel(r_lim, text="⏲ หยุดฟาร์มหลัง", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 4), pady=6)
        self.farm_max_mins = ctk.CTkEntry(r_lim, width=52, justify="center")
        self.farm_max_mins.insert(0, "0")
        self.farm_max_mins.pack(side="left")
        ctk.CTkLabel(r_lim, text="นาที (0=ไม่จำกัด)").pack(side="left", padx=(4, 12))
        self.human_break = ctk.CTkSwitch(
            r_lim, text="🎲 สุ่มพักเป็นระยะ (ให้เหมือนคนเล่น กันตรวจจับบอท)",
            font=ctk.CTkFont(size=13), command=self._save_config)
        self.human_break.pack(side="left", padx=4)

        self.farm_stat_label = ctk.CTkLabel(box, text="📊 สถิติ: ยังไม่เริ่มฟาร์ม",
                                            text_color="#7fbf9f")
        self.farm_stat_label.pack(anchor="w", padx=12, pady=(4, 0))

        r_ch = ctk.CTkFrame(box)
        r_ch.pack(fill="x", pady=4)
        self.channel_on = ctk.CTkSwitch(
            r_ch, text="🔀 มอนหมดนานเกิน", font=ctk.CTkFont(size=14),
            command=self._save_config)
        self.channel_on.pack(side="left", padx=(12, 4), pady=6)
        self.channel_secs = ctk.CTkEntry(r_ch, width=44, justify="center")
        self.channel_secs.insert(0, "60")
        self.channel_secs.pack(side="left")
        ctk.CTkLabel(r_ch, text="วิ ให้เปลี่ยนห้อง/แชนแนล:").pack(side="left", padx=(4, 6))
        self.channel_rec_btn = ctk.CTkButton(r_ch, text="🔴 อัดมาโครเปลี่ยนห้อง", width=170,
                                             fg_color="#444444", hover_color="#555555",
                                             command=self._toggle_channel_record)
        self.channel_rec_btn.pack(side="left", padx=4)
        ctk.CTkButton(r_ch, text="🗑", width=36, fg_color="#444444", hover_color="#555555",
                      command=self._clear_channel_macro).pack(side="left", padx=2)
        self.channel_macro_label = ctk.CTkLabel(box, text="", text_color="#888888")
        self.channel_macro_label.pack(anchor="w", padx=12)

        r_noti = ctk.CTkFrame(box)
        r_noti.pack(fill="x", pady=4)
        ctk.CTkLabel(r_noti, text="🔔 แจ้งเตือน Discord:", font=ctk.CTkFont(size=13)
                     ).pack(side="left", padx=(12, 6), pady=6)
        self.notify_url = ctk.CTkEntry(r_noti, width=300, justify="left",
                                       placeholder_text="วาง Discord Webhook URL (ตายซ้ำ/หลุด/ครบเวลา จะเด้งเข้ามือถือ)")
        self.notify_url.pack(side="left", padx=4, fill="x", expand=True)
        ctk.CTkButton(r_noti, text="ทดสอบ", width=64, fg_color="#444444",
                      hover_color="#555555",
                      command=lambda: self._notify("ทดสอบแจ้งเตือน — ต่อสำเร็จ ✅")
                      ).pack(side="left", padx=(4, 8))

        r_boss = ctk.CTkFrame(box)
        r_boss.pack(fill="x", pady=4)
        self.avoid_boss = ctk.CTkSwitch(
            r_boss, text="💀 เจอบอสแมพ (กะโหลกขาว) ให้เดินหนีออกห่างอัตโนมัติ",
            font=ctk.CTkFont(size=14), command=self._save_config)
        self.avoid_boss.pack(side="left", padx=(12, 4), pady=6)

        r_cam = ctk.CTkFrame(box)
        r_cam.pack(fill="x", pady=4)
        self.cam_search = ctk.CTkSwitch(
            r_cam, text="🔄 หมุนกล้องมองหามอน (ตอนหาไม่เจอ หมุนกล้องสำรวจมุมใหม่)",
            font=ctk.CTkFont(size=14), command=self._save_config)
        self.cam_search.pack(side="left", padx=(12, 4), pady=6)

        r4 = ctk.CTkFrame(box)
        r4.pack(fill="x", pady=4)
        ctk.CTkLabel(r4, text="ถ้าเดินผิดทาง สลับแกน:", font=ctk.CTkFont(size=13)).pack(side="left", padx=(12, 8), pady=6)
        self.walk_swap_lr = ctk.CTkSwitch(r4, text="สลับซ้าย-ขวา", command=self._save_config)
        self.walk_swap_lr.pack(side="left", padx=6)
        self.walk_swap_ud = ctk.CTkSwitch(r4, text="สลับบน-ล่าง", command=self._save_config)
        self.walk_swap_ud.pack(side="left", padx=6)
        ctk.CTkLabel(r4, text="🚫 เลี่ยงจุดฟ้า(วาร์ป)", font=ctk.CTkFont(size=13)).pack(side="left", padx=(16, 4))
        self.avoid_px = ctk.CTkEntry(r4, width=52, justify="center")
        self.avoid_px.insert(0, "35")
        self.avoid_px.pack(side="left")
        ctk.CTkLabel(r4, text="px").pack(side="left", padx=4)

        r5 = ctk.CTkFrame(box)
        r5.pack(fill="x", pady=4)
        ctk.CTkLabel(r5, text="🎨 ความไวจับจุดแดง", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 8), pady=8)
        self.aim_sens = ctk.CTkSlider(r5, from_=1, to=5, number_of_steps=4, width=140,
                                      command=self._on_aim_sens)
        self.aim_sens.set(3)
        self.aim_sens.pack(side="left")
        self.aim_sens_label = ctk.CTkLabel(r5, text="3 (ปกติ)", width=86, anchor="w")
        self.aim_sens_label.pack(side="left", padx=6)
        self.aim_preview_btn = ctk.CTkButton(r5, text="👁 ทดสอบการมองเห็น", width=170,
                                             fg_color="#444444", hover_color="#555555",
                                             command=self._toggle_aim_preview)
        self.aim_preview_btn.pack(side="right", padx=(6, 10))

        ctk.CTkLabel(box, text="💚 เลือดต่ำแล้วให้หยุดฟาร์มไปกดฮีลก่อน — ตั้งค่าที่แท็บ \"💚 ฮีลเลือด\" "
                              "(ติ๊กเปิดไว้ ระบบฟาร์มใช้ค่าชุดเดียวกันอัตโนมัติ)",
                     text_color="#888888", justify="left").pack(anchor="w", padx=4, pady=(6, 0))

        ctk.CTkLabel(box, text="กด 👁 ทดสอบการมองเห็น ดูภาพสดว่าบอทจับจุดมอน/จุดวาร์ปติดไหม (ยังไม่กดปุ่มลงเกม)\n"
                              "เล็งตัว = เดินหามอน+เม้าส์ชี้ตาม แล้วกดสกิล (ไม่คลิก) | AOE = ถึงระยะแล้วกดสกิลเลย\n"
                              "ระบบจูนเล็งให้เองตอนเริ่มฟาร์ม และจูนต่อเนื่องระหว่างเดิน — หมุนกล้องก็ปรับตามอัตโนมัติ",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(4, 0))

        self.aim_status = ctk.CTkLabel(box, text="ตั้งกรอบแผนที่ + ปุ่มโจมตี แล้วกดเริ่ม", text_color=ORANGE, anchor="w")
        self.aim_status.pack(anchor="w", padx=12, pady=(6, 0))

        self.aim_btn = ctk.CTkButton(
            box, text="▶  เริ่มฟาร์มมอน", height=52,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_aim)
        self.aim_btn.pack(fill="x", pady=(12, 6))
        self._refresh_aim_region_label()

    def _refresh_aim_region_label(self):
        x1, y1, x2, y2 = self.aim_region
        self.aim_region_label.configure(text=f"{x2 - x1}×{y2 - y1} px", text_color="#888888")

    SENS_LABELS = {1: "เข้มงวดมาก", 2: "เข้มงวด", 3: "ปกติ", 4: "ไว", 5: "ไวมาก"}

    def _on_aim_sens(self, value):
        s = int(round(value))
        self.aim_sens_label.configure(text=f"{s} ({self.SENS_LABELS[s]})")
        self._save_config()

    # ---- โหมดทดสอบการมองเห็น: โชว์ภาพสดว่าบอทเห็นจุดมอนตรงไหน โดยไม่กดปุ่มลงเกม ----
    def _sync_preview_params(self):
        """อ่านค่าจาก UI ในเธรดหลัก เก็บไว้ให้เธรดทดสอบใช้ (เธรดอื่นแตะ widget ตรงๆ ไม่ได้)"""
        try:
            reach = max(4, int(self.reach_px.get()))
        except (ValueError, tk.TclError):
            reach = 22
        try:
            avoid = max(10, int(self.avoid_px.get()))
        except (ValueError, tk.TclError):
            avoid = 35
        self._pv = {"reach": reach, "avoid": avoid,
                    "sens": int(round(self.aim_sens.get())),
                    "swap_lr": bool(self.walk_swap_lr.get()),
                    "swap_ud": bool(self.walk_swap_ud.get())}

    def _toggle_aim_preview(self):
        if self.aim_preview_running.is_set():
            self.aim_preview_running.clear()   # เธรดทดสอบจะปิดหน้าต่างให้เอง
            return
        try:
            import cv2   # noqa: F401
            import numpy   # noqa: F401
            from PIL import ImageGrab   # noqa: F401
        except ImportError:
            self.aim_status.configure(
                text="⚠️ ขาดไลบรารี OpenCV — เปิดไฟล์ ติดตั้งครั้งแรก.bat อีกรอบ", text_color=RED)
            return
        win = ctk.CTkToplevel(self)
        self._preview_win = win
        win.title("👁 สิ่งที่บอทเห็นบนแผนที่")
        win.attributes("-topmost", True)
        win.resizable(False, False)
        self._preview_img_label = ctk.CTkLabel(win, text="กำลังแคปแผนที่...")
        self._preview_img_label.pack(padx=10, pady=(10, 4))
        self._preview_info = ctk.CTkLabel(win, text="", wraplength=400, justify="left")
        self._preview_info.pack(anchor="w", padx=10, pady=(0, 4))
        ctk.CTkLabel(win, text="🟡 วงเหลือง = จุดมอน   🟢 เส้นเขียว = ตัวที่จะเดินไปหา   🔵 วงฟ้า = ระยะถึงตัว\n"
                              "🟣 วงม่วง = จุดวาร์ป+เขตห้ามเข้า   ⚪ วงขาว = สัตว์เลี้ยงเรา (ยืนนิ่งดู ~6 วิ ระบบจะจับเอง)\n"
                              "⚠️ อย่าลากหน้าต่างนี้ทับแผนที่ในเกม",
                     text_color="#888888", justify="left",
                     font=ctk.CTkFont(size=11)).pack(anchor="w", padx=10, pady=(0, 8))
        win.protocol("WM_DELETE_WINDOW", self.aim_preview_running.clear)
        # วางหน้าต่างฝั่งตรงข้ามกับกรอบแผนที่ กันบังภาพที่บอทกำลังมอง
        sw = self.winfo_screenwidth()
        x = 40 if self.aim_region[0] > sw // 2 else max(40, sw - 480)
        win.geometry(f"+{x}+80")
        self._sync_preview_params()
        self._pv_tracker = PetTracker()   # เริ่มจับตาสัตว์เลี้ยงใหม่ทุกครั้งที่เปิดหน้าต่างทดสอบ
        self.aim_preview_running.set()
        self._update_aim_preview_btn()
        threading.Thread(target=self._aim_preview_loop, daemon=True).start()

    def _update_aim_preview_btn(self):
        if self.aim_preview_running.is_set():
            self.aim_preview_btn.configure(text="⏹ ปิดทดสอบ", fg_color=ORANGE,
                                           hover_color="#c78a2e")
        else:
            self.aim_preview_btn.configure(text="👁 ทดสอบการมองเห็น", fg_color="#444444",
                                           hover_color="#555555")

    def _preview_show(self, photo, text, color):
        if self._preview_win and self._preview_win.winfo_exists():
            if photo is not None:
                self._preview_img_label.configure(image=photo, text="")
            self._preview_info.configure(text=text, text_color=color)

    def _aim_preview_loop(self):
        from PIL import Image, ImageDraw, ImageGrab
        import numpy as np
        while self.aim_preview_running.is_set():
            self.after(0, self._sync_preview_params)   # อ่านค่าล่าสุดจาก UI (สไลเดอร์/ระยะ/สวิตช์)
            p = dict(self._pv)
            region = list(self.aim_region)
            photo = None
            try:
                img = ImageGrab.grab(bbox=tuple(region)).convert("RGB")
                bgr = np.array(img)[:, :, ::-1].copy()
                w, h = img.size
                cx, cy = w / 2, h / 2
                reach, avoid = p["reach"], p["avoid"]
                scan = mask_ui_icons(bgr)   # ตัดไอคอน UI เหมือนตอนฟาร์มจริง
                pdot = find_player_dot(bgr)   # ตัวเราบนแผนที่ (แมพนิ่งไม่อยู่กลางกรอบ)
                if pdot:
                    cx, cy = pdot
                dots = find_red_dots(scan, sensitivity=p["sens"])
                dots = self._pv_tracker.update(dots, cx, cy, time.time())
                blues = [(x, y, a) for x, y, a in find_blue_dots(scan)
                         if (x - cx) ** 2 + (y - cy) ** 2 > 16 ** 2]   # เว้นตัวเรา(ฟ้าปาร์ตี้)
                portals = [(x - cx, y - cy) for x, y, _a in blues]
                action, data = farm_decide(dots, portals, w, h, reach, avoid,
                                           center=(cx, cy))
                draw = ImageDraw.Draw(img)
                draw.ellipse([cx - reach, cy - reach, cx + reach, cy + reach],
                             outline=(60, 180, 255))
                draw.line([(cx - 6, cy), (cx + 6, cy)], fill=(60, 180, 255), width=2)
                draw.line([(cx, cy - 6), (cx, cy + 6)], fill=(60, 180, 255), width=2)
                for mx, my, _a in dots:
                    draw.ellipse([mx - 5, my - 5, mx + 5, my + 5],
                                 outline=(255, 220, 0), width=2)
                for mx, my, _a in blues:   # จุดวาร์ป + เขตห้ามเข้ารอบมัน
                    draw.ellipse([mx - 5, my - 5, mx + 5, my + 5],
                                 outline=(255, 0, 255), width=2)
                    draw.ellipse([mx - avoid, my - avoid, mx + avoid, my + avoid],
                                 outline=(160, 0, 160))
                pet = self._pv_tracker.pet
                if pet:   # สัตว์เลี้ยงเก็บของที่ตัดออกจากเป้าแล้ว — วงขาว
                    draw.ellipse([pet[0] - 7, pet[1] - 7, pet[0] + 7, pet[1] + 7],
                                 outline=(255, 255, 255), width=2)
                base = f"เจอมอน {len(dots)} จุด" + (f" | วาร์ป {len(blues)}" if blues else "") \
                       + (" | 🐾 ตัดสัตว์เลี้ยงออกแล้ว (วงขาว)" if pet else "")
                if not minimap_visible(bgr):
                    text, color = ("🗺 กรอบนี้มองไม่เห็นแผนที่ย่อ (ไม่เจอไอคอนปุ่มแผนที่) — "
                                   "เปิดเกมให้เห็นแผนที่ หรือกดหาแผนที่อัตโนมัติใหม่"), RED
                elif action == "idle":
                    text, color = ("ไม่เจอจุดแดงบนแผนที่ — ลองเลื่อนความไวจับสีขึ้น "
                                   "หรือเช็คว่ากรอบครอบแผนที่พอดี"), ORANGE
                elif action == "blocked":
                    text, color = f"{base} — 🚫 มอนทุกตัวติดจุดวาร์ป บอทจะไม่เข้าไป", ORANGE
                elif action == "flee":
                    keys = dirs_to_keys(data, p["swap_lr"], p["swap_ud"])
                    text, color = (f"{base} — ⚠️ ใกล้จุดวาร์ปเกินไป "
                                   f"บอทจะถอยปุ่ม: {' '.join(sorted(keys)).upper()}"), ORANGE
                else:
                    tgt, dist = (data[0], data[1]) if action == "attack" else (data[1], data[2])
                    draw.line([(cx, cy), (tgt[0], tgt[1])], fill=(0, 230, 90), width=2)
                    if action == "attack":
                        text, color = f"{base} | ใกล้สุด {dist:.0f}px — ⚔️ ถึงระยะตีแล้ว", GREEN
                    else:
                        keys = dirs_to_keys(data[0], p["swap_lr"], p["swap_ud"])
                        text, color = (f"{base} | ใกล้สุด {dist:.0f}px | "
                                       f"จะเดินปุ่ม: {' '.join(sorted(keys)).upper()}"), GREEN
                if max(img.size) <= 320:   # แผนที่เล็ก ขยาย 2 เท่าให้เห็นชัด
                    img = img.resize((w * 2, h * 2), Image.NEAREST)
                photo = ctk.CTkImage(light_image=img, dark_image=img, size=img.size)
                self._preview_photo = photo   # กัน garbage collect ระหว่างแสดง
            except Exception as e:
                text, color = f"⚠️ แคปหน้าจอไม่ได้: {str(e) or type(e).__name__}", RED
            self.after(0, self._preview_show, photo, text, color)
            time.sleep(0.25)
        def close():
            if self._preview_win and self._preview_win.winfo_exists():
                self._preview_win.destroy()
            self._preview_win = None
            self._update_aim_preview_btn()
        self.after(0, close)

    def _load_monsters(self):
        pass   # โหมดฟาร์มใช้จุดแดงบนแผนที่ ไม่ต้องโหลดภาพมอนแล้ว

    # ---- ตั้งกรอบแผนที่: ลากคลุมครั้งเดียว (แบบเครื่องมือแคปหน้าจอ) หรือหาอัตโนมัติ ----
    def _select_region_overlay(self, on_done):
        """เปิดม่านทึบบางๆ ทั้งจอ ให้ลากเม้าส์คลุมกรอบครั้งเดียวแล้วปล่อย — ง่ายกว่าชี้ 2 มุม
        เสร็จแล้วเรียก on_done([x1,y1,x2,y2]) หรือ on_done(None) ถ้ายกเลิก"""
        ov = tk.Toplevel(self)
        ov.overrideredirect(True)
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        ov.geometry(f"{sw}x{sh}+0+0")
        ov.attributes("-topmost", True)
        ov.attributes("-alpha", 0.30)
        cv = tk.Canvas(ov, bg="black", highlightthickness=0, cursor="crosshair")
        cv.pack(fill="both", expand=True)
        cv.create_text(sw // 2, 70, fill="white", font=("Segoe UI", 20, "bold"),
                       text="🖱 ลากเม้าส์คลุมแผนที่ย่อในเกม แล้วปล่อย   (คลิกขวา หรือ Esc = ยกเลิก)")
        state = {"p": None, "rect": None}

        def finish(region):
            ov.destroy()
            on_done(region)

        def press(e):
            state["p"] = (e.x_root, e.y_root)

        def drag(e):
            if state["p"] is None:
                return
            if state["rect"]:
                cv.delete(state["rect"])
            state["rect"] = cv.create_rectangle(state["p"][0], state["p"][1],
                                                e.x_root, e.y_root,
                                                outline="#2fa572", width=3)

        def release(e):
            if state["p"] is None:
                return finish(None)
            x1, x2 = sorted((state["p"][0], e.x_root))
            y1, y2 = sorted((state["p"][1], e.y_root))
            finish([x1, y1, x2, y2])

        cv.bind("<ButtonPress-1>", press)
        cv.bind("<B1-Motion>", drag)
        cv.bind("<ButtonRelease-1>", release)
        cv.bind("<ButtonPress-3>", lambda e: finish(None))
        ov.bind("<Escape>", lambda e: finish(None))
        ov.focus_force()

    # ไอคอนปุ่มแผนที่อยู่ตรงไหนของกรอบแผนที่ + ขนาดกรอบ (วัดจากเกมจริง มุม top-down ซูมใกล้สุด)
    # กรอบครอบแผนที่เรดาร์เต็ม 320×320 โดยตัวเรา(ธง)อยู่กลางกรอบพอดี ไอคอนปุ่มอยู่มุมล่างขวา
    MAP_ICON_TO_REGION = (244, 292, 320, 320)   # (offset x, offset y, กว้าง, สูง)

    def _auto_find_map_region(self):
        """หาแผนที่ย่อบนจอให้อัตโนมัติ: สแกนหาไอคอนปุ่มแผนที่สีฟ้า แล้วคำนวณกรอบจากมัน
        ตั้งให้ทั้งฟาร์มมอนและเฝ้าจุดยืนพร้อมกัน เสร็จแล้วเปิดหน้าต่างทดสอบให้ดูเลย"""
        try:
            import cv2   # noqa: F401
            import numpy as np
            from PIL import ImageGrab
        except ImportError:
            self.aim_status.configure(
                text="⚠️ ขาดไลบรารี OpenCV — เปิดไฟล์ ติดตั้งครั้งแรก.bat อีกรอบ", text_color=RED)
            return
        self.aim_status.configure(text="🔍 กำลังสแกนหาแผนที่บนจอ...", text_color=ORANGE)
        self._focus_game_window()

        def work():
            time.sleep(0.5)   # รอหน้าต่างเกมขึ้นมาหน้าสุดก่อนแคป
            try:
                img = ImageGrab.grab()
                bgr = np.array(img)[:, :, ::-1].copy()
            except Exception as e:
                self.after(0, lambda: self.aim_status.configure(
                    text=f"⚠️ แคปหน้าจอไม่ได้: {e}", text_color=RED))
                return
            half = bgr.shape[1] // 2   # แผนที่อยู่ฝั่งขวาของจอเสมอ — สแกนครึ่งขวาพอ
            hit = find_map_icon(bgr[:, half:])
            self.after(0, self._apply_auto_region,
                       (hit[0] + half, hit[1]) if hit else None,
                       bgr.shape[1], bgr.shape[0])

        threading.Thread(target=work, daemon=True).start()

    def _relocate_map_region(self):
        """หากรอบแผนที่ใหม่ให้อัตโนมัติเมื่อกรอบเดิมมองไม่เห็นแผนที่ (หน้าต่างเกม/จอขยับ)

        แผนที่ในเกมย้ายตำแหน่งบนจอได้ (ผู้ใช้ย้ายหน้าต่าง/เปลี่ยนความละเอียด) ทำให้
        กรอบใน config ล้าสมัย โหมดฟาร์ม/เล็งจึงมองไม่เห็นแผนที่แล้วหยุดทำงาน — ฟังก์ชันนี้
        สแกนหาไอคอนปุ่มแผนที่ใหม่แล้วขยับกรอบให้ตรง คืน True ถ้าหาเจอและปรับแล้ว
        เรียกได้จากเธรด loop (ไม่แตะ UI นอกจากผ่าน after)"""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        try:
            full = grab_bgr((0, 0, sw, sh))
        except Exception:
            return False
        half = full.shape[1] // 2
        hit = find_map_icon(full[:, half:])
        if hit is None:
            return False
        ox, oy, w, h = self.MAP_ICON_TO_REGION
        x1 = max(0, min(int(hit[0] + half) - ox, sw - w))
        y1 = max(0, min(int(hit[1]) - oy, sh - h))
        new_region = [x1, y1, x1 + w, y1 + h]
        # ยืนยันว่ากรอบใหม่เห็นแผนที่จริงก่อนค่อยใช้ (กันย้ายไปทับ UI สีคล้ายผิดตัว)
        if not minimap_visible(grab_bgr(new_region)):
            return False
        self.aim_region = new_region
        self.anchor_region = list(new_region)
        self._anchor_img = self._anchor_dot = None
        self.after(0, self._save_config)
        self.after(0, self._refresh_aim_region_label)
        self.after(0, self._refresh_anchor_region_label)
        return True

    def _app_covers_map(self):
        """เช็คว่าหน้าต่างโปรแกรมตัวเองทับกรอบแผนที่ไหม — ถ้าทับ บอทจะแคปโดน UI ตัวเอง
        มองไม่เห็นแผนที่เกม เล็ง/ฟาร์มเพี้ยนทันที (เจอจากผู้ใช้จริง 2026-07-24)"""
        try:
            ax1, ay1 = self.winfo_rootx(), self.winfo_rooty()
            ax2, ay2 = ax1 + self.winfo_width(), ay1 + self.winfo_height()
        except Exception:
            return False
        mx1, my1, mx2, my2 = self.aim_region
        ox = min(ax2, mx2) - max(ax1, mx1)
        oy = min(ay2, my2) - max(ay1, my1)
        return ox > 0 and oy > 0

    def _app_covers_center(self, hwnd):
        """เช็คว่าหน้าต่างโปรแกรมทับ 'กลางจอเกม' (จุดที่ตัวละคร+เป้าเล็งอยู่) ไหม
        ทับ = เม้าส์ที่เล็งไปตัวมอนจะไปตกบนหน้าต่างแอปแทน เล็ง/คลิกเพี้ยน
        (เจอจากผู้ใช้จริง 2026-07-25: หน้าต่างวางกลางจอเกม จุดเล็งตกบนแอป+แถบสกิล)"""
        try:
            cen = window_center(hwnd) if hwnd else None
            if not cen:
                return False
            ax1, ay1 = self.winfo_rootx(), self.winfo_rooty()
            ax2, ay2 = ax1 + self.winfo_width(), ay1 + self.winfo_height()
            r = 340   # กล่องรอบกลางจอที่ตัวละคร/เป้าเล็งมักอยู่
            return (ax1 < cen[0] + r and ax2 > cen[0] - r
                    and ay1 < cen[1] + r and ay2 > cen[1] - r)
        except Exception:
            return False

    def _apply_auto_region(self, icon_pos, sw, sh):
        if icon_pos is None:
            self.aim_status.configure(
                text="⚠️ หาไอคอนแผนที่ไม่เจอ — เปิดเกมให้เห็นแผนที่ หรือใช้ 🖱 ลากกรอบเอง",
                text_color=ORANGE)
            return
        ox, oy, w, h = self.MAP_ICON_TO_REGION
        x1 = max(0, min(int(icon_pos[0]) - ox, sw - w))
        y1 = max(0, min(int(icon_pos[1]) - oy, sh - h))
        self.aim_region = [x1, y1, x1 + w, y1 + h]
        self.anchor_region = list(self.aim_region)   # จุดยืนใช้แผนที่เดียวกัน
        self._anchor_img = None
        self._anchor_dot = None
        self._save_config()
        self._refresh_aim_region_label()
        self._refresh_anchor_region_label()
        self.aim_status.configure(text=f"✅ เจอแผนที่แล้วที่ ({x1},{y1}) — เช็คในหน้าต่างทดสอบได้เลย",
                                  text_color=GREEN)
        self.anchor_status.configure(text="✅ ตั้งกรอบแผนที่ให้แล้ว (จากปุ่มหาอัตโนมัติ)",
                                     text_color=GREEN)
        if not self.aim_preview_running.is_set():
            self._toggle_aim_preview()

    def _pick_aim_region(self):
        if self.aim_running.is_set():
            return

        def done(region):
            if not region or region[2] - region[0] < 60 or region[3] - region[1] < 60:
                self.aim_status.configure(text="⚠️ ยกเลิก/กรอบเล็กไป (ต้องกว้างเกิน 60px) ลองใหม่",
                                          text_color=ORANGE)
                return
            self.aim_region = region
            self._save_config()
            self._refresh_aim_region_label()
            self.aim_status.configure(
                text=f"✅ ตั้งกรอบแผนที่แล้ว {region[2] - region[0]}×{region[3] - region[1]} px",
                text_color=GREEN)

        self._select_region_overlay(done)

    def toggle_aim(self):
        if self.aim_running.is_set():
            self.aim_running.clear()
        else:
            try:
                import cv2   # noqa: F401
            except ImportError:
                self.aim_status.configure(
                    text="⚠️ ขาดไลบรารี OpenCV — เปิดไฟล์ ติดตั้งครั้งแรก.bat อีกรอบ",
                    text_color=RED)
                return
            keys = [k.strip().lower() for k in self.attack_keys.get().split(",") if k.strip()]
            if not keys:
                self.aim_status.configure(text="⚠️ ยังไม่ได้ตั้งปุ่มโจมตี", text_color=ORANGE)
                return
            if self._app_covers_map():
                self.aim_status.configure(
                    text="🚫 หน้าต่างโปรแกรมบังแผนที่เกมอยู่! ย้ายหน้าต่างนี้ออกจากมุมขวาบน "
                         "(หรือกด 🗕 ย่อ) แล้วเริ่มใหม่ — ไม่งั้นบอทมองไม่เห็นแผนที่", text_color=RED)
                return
            try:
                atk_secs = max(0.3, float(self.attack_secs.get()))
            except ValueError:
                atk_secs = 3.0
            try:
                step_secs = max(0.1, float(self.walk_step_secs.get()))
            except ValueError:
                step_secs = 0.4
            try:
                reach = max(4, int(self.reach_px.get()))
            except ValueError:
                reach = 22
            try:
                avoid = max(10, int(self.avoid_px.get()))
            except ValueError:
                avoid = 35
            # ดึงหน้าต่างเกมขึ้นมาโฟกัสก่อน — ปุ่ม WASD/โจมตีลงเกมแน่ๆ ไม่หลุดไปโปรแกรมอื่น
            hwnd = self._focus_game_window()
            if hwnd:
                self.aim_status.configure(text="🎯 ดึงหน้าต่างเกมขึ้นมาแล้ว — เริ่มฟาร์ม",
                                          text_color=GREEN)
            # เตือน (ไม่บล็อก): หน้าต่างแอปทับกลางจอเกม = จุดเล็งไปตกบนแอป ไม่ตรงตัวมอน
            if hwnd and self._app_covers_center(hwnd):
                self.aim_status.configure(
                    text="⚠️ หน้าต่างโปรแกรมทับกลางจอเกม — จุดเล็งอาจไปตกบนแอป/แถบสกิล "
                         "ควรย้ายหน้าต่างนี้ไปมุมจอหรือกด 🗕 ย่อ", text_color=ORANGE)
                self._push_mini_log("⚠️ หน้าต่างทับกลางจอ — ย้ายไปมุมจอ/ย่อ")
            cfg = {"keys": keys, "atk_secs": atk_secs, "step_secs": step_secs,
                   "reach": reach, "region": list(self.aim_region),
                   "sens": int(round(self.aim_sens.get())),
                   "avoid": avoid, "hwnd": hwnd,
                   "heal_rows": self._heal_row_values(),   # ใช้ค่าชุดเดียวกับแท็บฮีล
                   "cal": self._aim_cal,   # ใช้ dict เดียวกัน — จูนต่อเนื่องระหว่างเดินอัปเดตถึงกัน
                   "aim_mode": self.skill_mode.get().startswith("เล็งตัว"),
                   "aoe_group": bool(self.aoe_group.get()),
                   "avoid_boss": bool(self.avoid_boss.get()),
                   "cam_search": bool(self.cam_search.get()),
                   "leash_r": self._leash_r_val(),
                   "flee_hp": self._flee_hp_val(),
                   "rebuff": bool(self.rebuff_on.get()),
                   "max_mins": self._farm_max_mins_val(),
                   "human_break": bool(self.human_break.get()),
                   "channel_secs": (self._channel_secs_val()
                                    if self.channel_on.get() and self._channel_macro else 0),
                   "walk_secs": self._revive_walk_secs_val(),
                   "swap_lr": bool(self.walk_swap_lr.get()),
                   "swap_ud": bool(self.walk_swap_ud.get())}
            if cfg["aim_mode"] and not cfg["cal"]:
                self.aim_status.configure(
                    text="💡 ยังไม่จูนเล็ง — ใช้ค่าประมาณไปก่อน กด 🔧 จูนเล็งอัตโนมัติ จะแม่นขึ้นมาก",
                    text_color=ORANGE)
            self._pet_tracker = PetTracker()   # เริ่มจับตาสัตว์เลี้ยงใหม่ทุกรอบฟาร์ม
            self.aim_running.set()
            threading.Thread(target=self._farm_loop, args=(cfg,), daemon=True).start()
        self._update_aim_ui()

    # ---- จูนเล็งอัตโนมัติ: เดินสั้นๆ แล้ววัดอัตราส่วนแผนที่->จอเอง ----
    def _auto_tune_aim(self):
        if self.aim_running.is_set() or self._tuning:
            return
        try:
            import numpy   # noqa: F401
            from PIL import ImageGrab   # noqa: F401
        except ImportError:
            self.aim_status.configure(
                text="⚠️ ขาดไลบรารี pillow/numpy — เปิดไฟล์ ติดตั้งครั้งแรก.bat อีกรอบ",
                text_color=RED)
            return
        hwnd = self._focus_game_window()
        center = window_center(hwnd) if hwnd else None
        if center is None:
            center = (self.winfo_screenwidth() // 2, self.winfo_screenheight() // 2)
        self._tuning = True
        self.aim_tune_btn.configure(state="disabled", text="🔧 กำลังจูน...")
        self.aim_status.configure(
            text="🔧 เริ่มจูนเล็ง — ตัวละครจะเดินสั้นๆ 4 ครั้ง อย่าแตะเม้าส์/คีย์บอร์ดสักครู่",
            text_color=ORANGE)
        region = list(self.aim_region)

        def work():
            time.sleep(0.6)
            cal, err = None, None
            try:
                cal = calibrate_aim_scale(
                    region, center, lambda s: self._set_aim_status("🔧 " + s, ORANGE),
                    hwnd=hwnd)
            except Exception as e:
                err = str(e) or type(e).__name__
            self.after(0, self._tune_done, cal, err)

        threading.Thread(target=work, daemon=True).start()

    def _tune_done(self, cal, err):
        self._tuning = False
        self.aim_tune_btn.configure(state="normal", text="🔧 จูนเล็งอัตโนมัติ")
        if cal is None:
            msg = "⚠️ จูนไม่สำเร็จ" + (f" ({err})" if err else "") + \
                  " — พาตัวละครไปยืนที่โล่งๆ ไม่ติดกำแพง แล้วกดจูนใหม่"
            self.aim_status.configure(text=msg, text_color=RED)
            return
        self._aim_cal = cal
        self._save_config()
        self._refresh_cal_label()
        self.aim_status.configure(
            text=f"✅ จูนเล็งสำเร็จ — {self._cal_text(cal)} เล็งแม่นขึ้นแล้ว", text_color=GREEN)

    @staticmethod
    def _cal_text(cal):
        import math
        ang = math.degrees(math.atan2(cal["m01"], cal["m00"]))
        return f"ซูม ×{cal.get('k', 0):.1f} แผนที่เอียง {ang:+.0f}°"

    def _refresh_cal_label(self):
        if self._aim_cal:
            self.aim_cal_label.configure(text=f"จูนแล้ว ✓  {self._cal_text(self._aim_cal)}",
                                         text_color=GREEN)
        else:
            self.aim_cal_label.configure(text="ยังไม่จูน (จะจูนเองตอนเริ่มฟาร์ม)",
                                         text_color="#888888")

    def _focus_game_window(self):
        """หาหน้าต่างเกมตามชื่อที่ตั้งไว้ ดึงขึ้นมาโฟกัส — คืน hwnd (None = ไม่เจอ)"""
        title = self.bg_title.get().strip()
        if not title:
            return None
        wins = find_game_windows(title)
        if not wins:
            return None
        focus_window(wins[0][0])
        return wins[0][0]

    def _set_aim_status(self, text, color):
        self.after(0, lambda: self.aim_status.configure(text=text, text_color=color))
        self._push_mini_log(text)

    def _push_mini_log(self, text):
        """เก็บสถานะลง ring buffer -> แถบย่อ (3 บรรทัด) + popup log สด (เต็ม) ไว้จูนฟังก์ชัน"""
        try:
            buf = getattr(self, "_log_full", None)
            if buf is None:
                self._log_full = buf = []
            line = f"{time.strftime('%H:%M:%S')} {text}"
            if buf and buf[-1] == line:
                return   # ซ้ำบรรทัดเดิม ไม่ต้องเก็บ
            buf.append(line)
            del buf[:-500]   # เก็บ 500 บรรทัดล่าสุด
            if self._mini and getattr(self, "mini_log", None) is not None:
                last3 = "\n".join(buf[-3:])
                self.after(0, lambda: self.mini_log.configure(text=last3))
            if getattr(self, "_logpop_box", None) is not None:
                self.after(0, lambda l=line: self._logpop_append(l))
        except Exception:
            pass

    def _open_log_popup(self):
        """เปิดหน้าต่าง log สดแยก — ลากไปวางอีกจอได้ ปักบนสุด ไว้ดูจูนฟังก์ชันแบบเรียลไทม์"""
        pop = getattr(self, "_logpop", None)
        if pop is not None and pop.winfo_exists():
            pop.lift()
            pop.focus_force()
            return
        pop = ctk.CTkToplevel(self)
        self._logpop = pop
        pop.title("📄 EasyMacro Log — ลากไปวางอีกจอได้")
        pop.geometry("480x540")
        try:
            pop.attributes("-topmost", True)
        except Exception:
            pass
        head = ctk.CTkFrame(pop, fg_color="transparent")
        head.pack(fill="x", padx=8, pady=(8, 2))
        ctk.CTkLabel(head, text="📄 บันทึกการทำงานสด (ดูว่าบอททำอะไร → จูนให้แม่นขึ้น)",
                     font=ctk.CTkFont(size=12, weight="bold")).pack(side="left")
        self._logpop_top = tk.BooleanVar(value=True)
        ctk.CTkButton(head, text="ล้าง", width=48, height=24, fg_color="#444444",
                      hover_color="#555555", command=self._logpop_clear).pack(side="right", padx=3)
        ctk.CTkCheckBox(head, text="บนสุด", variable=self._logpop_top, width=18,
                        checkbox_width=18, checkbox_height=18,
                        command=lambda: self._logpop_settop()).pack(side="right", padx=6)
        box = ctk.CTkTextbox(pop, font=ctk.CTkFont(size=12), wrap="word")
        box.pack(fill="both", expand=True, padx=8, pady=(2, 8))
        box.insert("end", "\n".join(getattr(self, "_log_full", [])) + "\n")
        box.see("end")
        box.configure(state="disabled")
        self._logpop_box = box

        def _on_close():
            self._logpop_box = None
            self._logpop = None
            pop.destroy()
        pop.protocol("WM_DELETE_WINDOW", _on_close)

    def _logpop_settop(self):
        pop = getattr(self, "_logpop", None)
        if pop is not None and pop.winfo_exists():
            try:
                pop.attributes("-topmost", self._logpop_top.get())
            except Exception:
                pass

    def _logpop_append(self, line):
        box = getattr(self, "_logpop_box", None)
        if box is None:
            return
        try:
            box.configure(state="normal")
            box.insert("end", line + "\n")
            box.see("end")
            box.configure(state="disabled")
        except Exception:
            pass

    def _logpop_clear(self):
        box = getattr(self, "_logpop_box", None)
        if box is not None:
            try:
                box.configure(state="normal")
                box.delete("1.0", "end")
                box.configure(state="disabled")
            except Exception:
                pass

    def _passive_axis_update(self, cal, key_dir, g0, g1, p0=None, p1=None):
        """จูนทิศเล็งต่อเนื่องจากการเดินจริงระหว่างฟาร์ม — ไม่ต้องกดปุ่มจูนอีก

        ระหว่างเดินหามอน บอทเดินทีละแกนอยู่แล้ว เทียบแผนที่ก่อน-หลังก้าวได้ทิศจริง
        ของแกนนั้นสดๆ แล้วค่อยๆ ปรับเมทริกซ์ตาม (EMA) — ผู้ใช้หมุนกล้อง แผนที่เอียงใหม่
        ค่าจูนก็ไหลตามเองภายในไม่กี่ก้าว
        p0, p1 = ตำแหน่งวงผู้เล่นก่อน-หลังก้าว (ถ้าเห็น) — แมพแบบแผนที่นิ่งพื้นหลัง
        ไม่เลื่อน ต้องวัดจากวงผู้เล่นแทน"""
        move = None
        if p0 is not None and p1 is not None:
            ddx, ddy = p1[0] - p0[0], p1[1] - p0[1]
            if (ddx * ddx + ddy * ddy) ** 0.5 >= 3:
                move = (ddx, ddy)   # วงผู้เล่นเลื่อน = ทิศที่ตัวเราขยับตรงๆ
        if move is None:
            try:
                dx, dy = _minimap_shift(g0, g1)
            except Exception:
                return
            if (dx * dx + dy * dy) ** 0.5 < 3:
                return   # ก้าวนี้แทบไม่ขยับ (ติดกำแพง?) — อย่าเอามาจูน
            # ทิศที่ตัวเราขยับ = ลบของทิศที่พื้นหลังแผนที่เลื่อน
            move = (-dx, -dy)
        dx, dy = move
        n = (dx * dx + dy * dy) ** 0.5
        # ฝั่งลบของแกน (ซ้าย/บน) กลับเครื่องหมายให้เป็นทิศของฝั่งบวกก่อนจูน
        sx, sy = dx / n, dy / n
        if key_dir in ("left", "up"):
            sx, sy = -sx, -sy
        row = ("m00", "m01") if _axis_of(key_dir) == "x" else ("m10", "m11")
        other = ("m10", "m11") if row == ("m00", "m01") else ("m00", "m01")
        ox, oy = cal[row[0]], cal[row[1]]
        mag = (ox * ox + oy * oy) ** 0.5 or 6.0
        bx = 0.7 * (ox / mag) + 0.3 * sx
        by = 0.7 * (oy / mag) + 0.3 * sy
        bn = (bx * bx + by * by) ** 0.5
        if bn < 1e-6:
            return
        # กันเมทริกซ์เสื่อม: แกนแผนที่จริงตั้งฉากกันเสมอ — ถ้าการวัดนี้จะดันสองแกน
        # ลู่เข้าหากัน (เช่น วัดตอนโดนผลัก/ไถลตามกำแพง) ให้ทิ้งการวัดนี้ไปเลย
        o2x, o2y = cal[other[0]], cal[other[1]]
        om = (o2x * o2x + o2y * o2y) ** 0.5
        if om > 1e-6 and abs((bx / bn) * (o2x / om) + (by / bn) * (o2y / om)) > 0.45:
            return
        cal[row[0]] = round(mag * bx / bn, 3)
        cal[row[1]] = round(mag * by / bn, 3)

    def _aim_screen_point(self, cfg, center, ax, ay):
        """แปลง offset บนแผนที่ (ax, ay จากกลางแผนที่) เป็นพิกัดจอที่เม้าส์ควรชี้"""
        cal = cfg["cal"]
        if cal:
            # เมทริกซ์จากการจูนอัตโนมัติ — รวมทั้งการหมุนของแผนที่และซูมในตัว
            px = center[0] + ax * cal["m00"] + ay * cal["m01"]
            py = center[1] + ax * cal["m10"] + ay * cal["m11"]
        else:
            # ยังไม่จูน — ใช้ค่าประมาณ 8 px จอ/1 px แผนที่ + สวิตช์สลับแกนของผู้ใช้
            if cfg["swap_lr"]:
                ax = -ax
            if cfg["swap_ud"]:
                ay = -ay
            px = center[0] + ax * 8.0
            py = center[1] + ay * 8.0
        # ตำแหน่งที่ฉายได้คือ 'เท้า' ของมอนบนพื้น — เล็งสูงขึ้นนิดให้ชี้กลางลำตัว
        return px, py - 30

    def _read_hpbar(self, hpbar_reg):
        """อ่านความกว้างหลอดเลือดมอนเป้าหมาย (แถบแดงกลางบนจอ) -> px (0 = ไม่ได้เล็งโดนมอน)"""
        try:
            img = grab_bgr(hpbar_reg)
            return find_target_hpbar_width(img, (0, 0, img.shape[1], img.shape[0]))
        except Exception:
            return 0

    def _aim_search(self, cfg, center, tgt, pc, hpbar_reg):
        """เล็งเม้าส์ไปมอน — ถ้าหลอดไม่ขึ้น (เล็งพลาด/ค่าจูนหมุนเพี้ยน) กวาดหาเป็นวงขยาย
        จากจุดที่ฉาย ออกไปทั้งจอ จนเจอตำแหน่งที่หลอดเลือดมอนขึ้น (ชี้โดนมอนจริง)
        เจอแล้ว 'ค่อยๆ จูน' aim_cal จากตำแหน่งจริง — เจอมอนหลายทิศเมทริกซ์เข้าที่เอง
        คืน True ถ้าเจอ. ทำเฉพาะตอนเล็งพลาด (cal ดีอยู่แล้วจุดแรกก็โดน ไม่ต้องกวาด)"""
        import math as _m
        ax, ay = tgt[0] - pc[0], tgt[1] - pc[1]
        bx, by = self._aim_screen_point(cfg, center, ax, ay)
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        checked = [0]

        def hit(sx, sy):
            if not (5 <= sx < sw - 5 and 5 <= sy < sh - 5):
                return False
            checked[0] += 1
            self.mouse_ctl.position = (int(sx), int(sy))
            self._sleep_unless_stopped(self.aim_running, 0.02)
            return self._read_hpbar(hpbar_reg) > 80

        if hit(bx, by):
            return True   # ฉายตรงเลย — cal ดี ไม่ต้องกวาด
        # กวาดเป็นวงขยายจากจุดที่ฉาย (เจอตัวใกล้จุดฉายสุดก่อน = น่าจะเป้าที่ตั้งใจ)
        # จำกัดจำนวนจุด กันช้าเกิน — พอ cal เข้าที่แล้วรอบหน้าจะไม่ต้องกวาดอีก
        r = 55
        while r <= 640 and checked[0] < 140:
            steps = max(6, int(2 * _m.pi * r / 60))
            for i in range(steps):
                if not self.aim_running.is_set():
                    return False
                a = 2 * _m.pi * i / steps
                sx, sy = bx + r * _m.cos(a), by + r * _m.sin(a)
                if hit(sx, sy):
                    # ค่อยๆ จูน cal: อยากให้ฉาย offset นี้ไปตรงตำแหน่งที่เจอ
                    self._learn_aim(cfg, ax, ay, sx - center[0], sy - center[1] + 30)
                    return True
            r += 55
        self.mouse_ctl.position = (int(bx), int(by))   # ไม่เจอ กลับไปจุดที่ฉาย
        return False

    def _learn_aim(self, cfg, ax, ay, tx, ty):
        """ค่อยๆ จูน aim_cal (LMS) ให้ฉาย offset (ax,ay) ไปตรงเป้า (tx,ty) ที่เจอจริง
        เจอมอนหลายทิศทาง เมทริกซ์ M จะลู่เข้าค่าที่ถูก (แก้ค่าจูนหมุน/เพี้ยนเองแบบค่อยเป็นค่อยไป)"""
        cal = cfg.get("cal")
        if not cal:
            return
        n2 = ax * ax + ay * ay + 1e-6
        ex = tx - (cal["m00"] * ax + cal["m01"] * ay)
        ey = ty - (cal["m10"] * ax + cal["m11"] * ay)
        lr = 0.5   # ก้าวละครึ่งทาง — เจอ 2-3 ครั้งต่อทิศก็เข้าที่ ไม่กระตุกแรง
        cal["m00"] += lr * ex * ax / n2
        cal["m01"] += lr * ex * ay / n2
        cal["m10"] += lr * ey * ax / n2
        cal["m11"] += lr * ey * ay / n2
        self._aim_cal = cal   # ใช้ dict เดียวกัน — เก็บค่าล่าสุดตอนจบฟาร์ม

    def _rotate_camera(self, dx, dy=0):
        """หมุนมุมกล้อง: คลิกขวาค้าง + ลากเม้าส์ — dx แนวนอน (หมุนรอบมองหามอน)
        / dy แนวตั้ง (ก้ม-เงย ดูด้านหน้า/ด้านบน). ปล่อยคลิกขวาเสมอ (finally) กันกล้องค้างโหมดหมุน"""
        import pydirectinput
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        try:
            pydirectinput.moveTo(sw // 2, sh // 2)
            self._sleep_unless_stopped(self.aim_running, 0.05)
            pydirectinput.mouseDown(button="right")
            self._sleep_unless_stopped(self.aim_running, 0.06)
            n = max(1, max(abs(dx), abs(dy)) // 30)   # ลากเป็นก้าวย่อยให้หมุนลื่น
            for _ in range(n):
                if not self.aim_running.is_set():
                    break
                pydirectinput.moveRel(int(dx / n), int(dy / n), relative=True)
                self._sleep_unless_stopped(self.aim_running, 0.015)
            self._sleep_unless_stopped(self.aim_running, 0.06)
        finally:
            try:
                pydirectinput.mouseUp(button="right")   # ปล่อยคลิกขวาเสมอ ห้ามค้าง
            except Exception:
                pass

    def _press_attack_key(self, k):
        try:
            if k in ("leftclick", "left", "click"):
                self.mouse_ctl.click(Button.left)
            elif k in ("rightclick", "right"):
                self.mouse_ctl.click(Button.right)
            else:
                pydirectinput.press(k)
        except Exception:
            pass

    def _farm_attack(self, cfg):
        """โจมตีมอนที่อยู่ตรงหน้า: กดปุ่ม/คลิกที่ตั้งไว้วนๆ ตามเวลาที่กำหนด
        แบบเล็งตัว = ล็อคเป้าแล้วเม้าส์เล็งตามมอนต่อเนื่อง | แบบ AOE = กดเฉยๆ"""
        if cfg["aim_mode"]:
            self._farm_attack_aimed(cfg)
            return
        deadline = time.time() + cfg["atk_secs"]
        keys = cfg["keys"]
        i = 0
        while self.aim_running.is_set() and time.time() < deadline:
            self._press_attack_key(keys[i % len(keys)])
            i += 1
            # เว้นจังหวะแบบสุ่มเล็กน้อย — จังหวะเป๊ะเกินไปมักชนรอบรับคำสั่งของเกมเอง
            self._sleep_unless_stopped(self.aim_running, 0.22 + random.random() * 0.1)

    @staticmethod
    def _read_heal_pcts(rows, bars, peaks, nf, origin, now):
        """หา+อ่านแถบ HP/MP ที่ชุดฮีลต้องใช้ -> {kind: pct%}. อัปเดต bars/peaks/nf ในตัว"""
        pcts = {}
        for kind in {r["bar"] for r in rows}:
            if bars.get(kind) is None:
                if now >= nf.get(kind, 0.0):
                    bars[kind] = (find_hp_bar(origin) if kind == "hp"
                                  else find_mp_bar(origin))
                    nf[kind] = now + 10
                if bars.get(kind) is None:
                    continue
            w = (hp_green_width(grab_bgr(bars[kind])) if kind == "hp"
                 else mp_blue_width(grab_bgr(bars[kind])))
            if w == 0:
                bars[kind] = None
                continue
            peaks[kind] = max(peaks.get(kind, 1), w)
            if peaks[kind] >= 40:
                pcts[kind] = w / peaks[kind] * 100
        return pcts

    def _heal_burst(self, cfg, bars, peaks):
        """เลือด/มานาต่ำ — พักเดิน/ตี กดปุ่มฮีลตามชุด (HP/MP) จนพ้นเขตปลอดภัย หรือครบ 8 วิ"""
        rows = [dict(r, next=0.0) for r in cfg["heal_rows"]]
        origin = window_origin(cfg["hwnd"])
        safe = min(95.0, max(r["pct"] for r in rows) + 25.0)
        need = {r["bar"] for r in rows}
        nf = {"hp": 0.0, "mp": 0.0}
        t0 = time.time()
        while self.aim_running.is_set() and time.time() - t0 < 8:
            now = time.time()
            pcts = self._read_heal_pcts(rows, bars, peaks, nf, origin, now)
            if not pcts:
                break
            pressed = []
            for r in rows:
                pct = pcts.get(r["bar"])
                if pct is not None and pct < r["pct"] and now >= r["next"]:
                    self._press_attack_key(r["key"])
                    r["next"] = now + r["cd"]
                    pressed.append(r["key"].upper())
            info = " ".join(f"{'💚' if k=='hp' else '💧'}{v:.0f}%" for k, v in pcts.items())
            self._set_aim_status(
                f"{info} — ฮีล ({' + '.join(pressed) if pressed else 'รอคูลดาวน์'})...", ORANGE)
            # พ้นเขตปลอดภัยทุกแถบที่เฝ้า → กลับไปฟาร์ม
            if all(pcts.get(k, 100) >= safe for k in need):
                break
            self._sleep_unless_stopped(self.aim_running, 0.25)

    # ค่าจูนระบบเล็งตัว
    AIM_HZ = 0.05        # รอบเล็ง (วินาที) ~20 ครั้ง/วิ — เม้าส์เกาะติดมอนที่กำลังวิ่ง
    AIM_SEARCH = 34      # ครึ่งกว้างหน้าต่างค้นหารอบเป้าเดิม (แคปจอเล็กลง = เร็วขึ้นมาก)
    AIM_LEAD = 0.09      # วินาทีที่เล็งดักหน้ามอน (ชดเชยเวลาแคปจอ+ขยับเม้าส์)
    AIM_LOST_SECS = 0.5  # เป้าหายนานเกินนี้ = มอนตายแล้ว เลิกตี
    AIM_REFINE_R = 170   # ครึ่งกว้างหน้าต่างเล็งละเอียดบนจอ (จับก้อนที่ขยับ = ตัวมอนจริง)

    def _farm_attack_aimed(self, cfg):
        """โหมดเล็งตัว: ล็อคเป้ามอนตัวเดิม เล็งเม้าส์ตาม ~20 ครั้ง/วิ พร้อมเล็งดักหน้า
        มอนที่กำลังวิ่ง แล้วกดสกิลตามรอบของมันโดยไม่หยุดเล็ง — แม่นและไวสุดที่ทำได้

        เทคนิคความเร็ว: หลังล็อคเป้าแล้ว แคปเฉพาะสี่เหลี่ยมเล็กรอบเป้าเดิมแทนทั้งแผนที่
        เทคนิคความแม่น: เกาะเป้าเดิม (กันสลับตัว), เฉลี่ยความเร็วเป้าแบบ EMA (กันสั่น),
        smooth ตำแหน่งเม้าส์ เพราะ 1px บนแผนที่ = หลาย px บนจอ
        """
        region = cfg["region"]
        rx1, ry1 = region[0], region[1]
        rw, rh = region[2] - rx1, region[3] - ry1
        # ตัวเราบนแผนที่ — ระหว่างตีเรายืนกับที่ หาครั้งเดียวตอนเริ่มพอ
        pdot = find_player_dot(grab_bgr(region))
        cx, cy = pdot if pdot else (rw / 2, rh / 2)
        center = window_center(cfg["hwnd"]) if cfg["hwnd"] else None
        if center is None:
            center = (self.winfo_screenwidth() // 2, self.winfo_screenheight() // 2)
        deadline = time.time() + cfg["atk_secs"]
        keys = cfg["keys"]
        next_press = 0.0
        i = 0
        tgt = None            # ตำแหน่งเป้าล่าสุด (พิกัดในกรอบแผนที่)
        vel = (0.0, 0.0)      # ความเร็วเป้า px/วิ (เฉลี่ยแบบ EMA กันกระตุก)
        last_t = None
        lost_since = None
        sm = None             # ตำแหน่งเม้าส์บนจอแบบ smooth แล้ว
        # เล็งละเอียดชั้นที่สอง (ภาพจอ): ฉายจากแผนที่ได้แค่ตำแหน่งหยาบ เพราะซูมจอ
        # แกว่งตามมุมกล้อง 3D — จับก้อนที่ขยับบนจอ (มอนมีอนิเมชันตลอด ฉากนิ่ง)
        # แล้วค่อยๆ ดูดเม้าส์เข้าหาตัวมอนจริง
        sw = ctypes.windll.user32.GetSystemMetrics(0)
        sh = ctypes.windll.user32.GetSystemMetrics(1)
        ref_frame = None      # ภาพรอบจุดเล็งรอบก่อน
        ref_org = None
        ref_t = 0.0
        aim_off = (0.0, 0.0)  # ระยะเยื้อง จุดฉายแผนที่ -> ตัวมอนจริงบนจอ (EMA)
        while self.aim_running.is_set() and time.time() < deadline:
            t0 = time.time()
            # แคปแคบๆ รอบเป้าเดิมถ้ามี (เร็วกว่าแคปทั้งแผนที่หลายเท่า)
            if tgt is not None:
                sx1 = max(0, int(tgt[0]) - self.AIM_SEARCH)
                sy1 = max(0, int(tgt[1]) - self.AIM_SEARCH)
                sx2 = min(rw, int(tgt[0]) + self.AIM_SEARCH)
                sy2 = min(rh, int(tgt[1]) + self.AIM_SEARCH)
                bbox = [rx1 + sx1, ry1 + sy1, rx1 + sx2, ry1 + sy2]
                off = (sx1, sy1)
            else:
                bbox = list(region)
                off = (0, 0)
            try:
                found = find_red_dots(mask_ui_icons(grab_bgr(bbox)),
                                      sensitivity=cfg["sens"], center_ignore=0)
            except Exception:
                found = []
            # แปลงกลับเป็นพิกัดเต็มกรอบ + ตัดไอคอนตัวเรากลางแผนที่ทิ้ง
            dots = [(x + off[0], y + off[1], a) for x, y, a in found
                    if abs(x + off[0] - cx) > 9 or abs(y + off[1] - cy) > 9]
            # ตัดสัตว์เลี้ยงตามตำแหน่งที่จับตาไว้ (ภาพนี้เป็นแค่ส่วนเล็กๆ ไม่พออัปเดตสถานะ)
            dots = self._pet_tracker.filter(dots)
            now = time.time()
            pick = pick_target(dots, tgt, cx, cy, cfg["reach"], self.AIM_SEARCH)
            if pick is None:
                if lost_since is None:
                    lost_since = now
                elif now - lost_since > self.AIM_LOST_SECS:
                    return   # มอนตาย/หลุดระยะ — กลับไปหาตัวใหม่ ไม่กดสกิลทิ้งเปล่า
            else:
                lost_since = None
                if tgt is not None and last_t and now > last_t:
                    dt = now - last_t
                    vel = (0.5 * vel[0] + 0.5 * (pick[0] - tgt[0]) / dt,
                           0.5 * vel[1] + 0.5 * (pick[1] - tgt[1]) / dt)
                tgt = (pick[0], pick[1])
                last_t = now
            if tgt is not None:
                # เล็งดักหน้าตามความเร็วมอน (จำกัดระยะดัก กันเผลอเล็งเลยตัว)
                lx = max(-6.0, min(6.0, vel[0] * self.AIM_LEAD))
                ly = max(-6.0, min(6.0, vel[1] * self.AIM_LEAD))
                ax, ay = tgt[0] + lx - cx, tgt[1] + ly - cy
                px, py = self._aim_screen_point(cfg, center, ax, ay)
                # เล็งละเอียด: ทุก ~0.12 วิ เทียบภาพรอบจุดเล็ง 2 เฟรม หา "ก้อนที่ขยับ"
                # (ตรึงกรอบบนกริด 32px ให้สองเฟรมแคปตำแหน่งเดียวกันเป๊ะ ถึงจะเทียบได้)
                R = self.AIM_REFINE_R
                gx = max(0, min(sw - 2 * R, ((int(px) >> 5) << 5) - R))
                gy = max(0, min(sh - 2 * R, ((int(py) >> 5) << 5) - R))
                org = (gx, gy)
                if t0 - ref_t >= 0.12:
                    hit = None
                    try:
                        curf = grab_bgr((gx, gy, gx + 2 * R, gy + 2 * R))
                        if ref_org == org and ref_frame is not None and t0 - ref_t <= 0.8:
                            hit = find_moving_blob(ref_frame, curf, org, (px, py),
                                                   avoid=center)
                        ref_frame, ref_org, ref_t = curf, org, t0
                    except Exception:
                        pass
                    if hit is not None and ((hit[0] - px) ** 2
                                            + (hit[1] - py) ** 2) <= (R * 0.95) ** 2:
                        aim_off = (0.5 * aim_off[0] + 0.5 * (hit[0] - px),
                                   0.5 * aim_off[1] + 0.5 * (hit[1] - py))
                    else:
                        # รอบนี้ไม่เจอก้อนขยับ — ค่อยๆ ถอยกลับหาจุดฉายแผนที่ กันเล็งค้างที่ผิด
                        aim_off = (aim_off[0] * 0.8, aim_off[1] * 0.8)
                px += aim_off[0]
                py += aim_off[1]
                sm = (px, py) if sm is None else (0.3 * sm[0] + 0.7 * px,
                                                  0.3 * sm[1] + 0.7 * py)
                self.mouse_ctl.position = (int(round(sm[0])), int(round(sm[1])))
                # กดสกิลตามรอบของมัน — เม้าส์ชี้เป้าค้างอยู่แล้ว ไม่ต้องรอเล็งใหม่
                if now >= next_press:
                    self._press_attack_key(keys[i % len(keys)])
                    i += 1
                    next_press = now + 0.22 + random.random() * 0.1
            elapsed = time.time() - t0
            self._sleep_unless_stopped(self.aim_running,
                                       max(0.01, self.AIM_HZ - elapsed))

    def _farm_loop(self, cfg):
        region = cfg["region"]
        rw, rh = region[2] - region[0], region[3] - region[1]
        center = window_center(cfg["hwnd"]) if cfg["hwnd"] else None
        if center is None:
            center = (self.winfo_screenwidth() // 2, self.winfo_screenheight() // 2)
        held = []

        def release():
            for k in held:
                try:
                    pydirectinput.keyUp(k)
                except Exception:
                    pass
            held.clear()

        def hold_keys(want):
            # ปล่อยปุ่มที่ไม่ใช้ทิศนี้แล้ว กดปุ่มทิศใหม่ค้างไว้
            for k in list(held):
                if k not in want:
                    try:
                        pydirectinput.keyUp(k)
                    except Exception:
                        pass
                    held.remove(k)
            for k in want:
                if k not in held:
                    try:
                        pydirectinput.keyDown(k)
                    except Exception:
                        pass
                    held.append(k)

        # สถานะตามหลักบอทที่ดี: วัดผลทุกการกระทำจากจอจริง — เดินแล้วต้องรู้ว่าขยับจริงไหม
        # เป้าที่เอาชนะไม่ได้ต้องข้าม ไม่ใช่กดปุ่มวนไปเรื่อยๆ โดยไม่ดูผล
        axis_key = None    # ทิศ (up/down/left/right) ที่กำลังเดินวัดจูนอยู่
        axis_gray = None   # ภาพแผนที่ตอนเริ่มช่วงวัดแกนนี้
        axis_pc = None     # ตำแหน่งวงผู้เล่นตอนเริ่มช่วงวัดแกนนี้ (ถ้าเห็น)
        axis_t0 = 0.0
        prog_gray = None   # ภาพแผนที่ไว้เช็คว่าเดินแล้ว "ขยับจริง" ไหม (จับติดกำแพง)
        prog_pc = None     # ตำแหน่งวงผู้เล่นคู่กับ prog_gray (แมพนิ่งพื้นหลังไม่เลื่อน)
        prog_t = 0.0
        stuck_n = 0
        blacklist = []     # [(x, y, หมดอายุ)] มอนที่เดินไม่ถึง/ตีไม่ตาย — ข้ามชั่วคราว
        atk_pos = None     # ตำแหน่งมอนที่กำลังตี + นับรอบ ไว้จับ 'ตีเท่าไหร่ก็ไม่ตาย'
        atk_rounds = 0
        hp_seen = False    # เคยเห็นหลอดเลือดมอนเป้านี้ไหม (เห็นแล้วหาย = ตายจริง)
        pd_last = None     # ตำแหน่งวงผู้เล่นล่าสุดที่เห็น (วงโดนจุดมอนทับได้ชั่วคราว)
        pd_last_t = 0.0
        heal_bars = {"hp": None, "mp": None}   # กรอบแถบเลือด/มานา (หาอัตโนมัติ)
        heal_peaks = {"hp": 1, "mp": 1}        # ความกว้างมากสุด = เต็ม (ไว้คิด %)
        heal_nf = {"hp": 0.0, "mp": 0.0}
        idle_t = None      # เวลาเริ่มไม่เจอมอน — ยืนรอสั้นๆ ก่อนออกเดินลาดตระเวน
        roam_dir = None    # ทิศลาดตระเวนหามอนปัจจุบัน (up/down/left/right)
        roam_until = 0.0   # เดินทิศนี้ถึงเมื่อไหร่ค่อยสุ่มทิศใหม่
        cam_dir = [1]      # ทิศหมุนกล้องล่าสุด (สลับซ้าย/ขวาทุกรอบสำรวจ)
        roam_gray = None   # ภาพแผนที่ไว้จับติดกำแพงระหว่างลาดตระเวน
        roam_pc = None     # ตำแหน่งวงผู้เล่นคู่กับ roam_gray
        roam_t = 0.0
        death_next = 0.0   # เวลาถัดไปที่จะสแกนหาปุ่มเกิดใหม่ (ตรวจตายในโหมดฟาร์ม)
        death_times = []   # เวลาที่ตายล่าสุด — กันลูปตายซ้ำถี่ไม่จบ
        leash_home = None  # โหมดปักหลัก: ตำแหน่งจุดเริ่มบนแผนที่ (เดินหามอนรอบนี้ แล้วกลับ)
        farm_start = time.time()   # สถิติ: เวลาเริ่มฟาร์ม / นับตี / นับตาย
        stat_kills = 0
        stat_deaths = 0
        last_atk_key = None
        stat_ui_t = 0.0
        break_next = time.time() + random.uniform(900, 1500)  # สุ่มพักครั้งแรก 15-25 นาที

        wall_side = [None]   # ทิศที่เลียบกำแพงล่าสุด — ติดซ้ำให้สลับอีกฝั่ง
        tuner = FarmTuner(cfg.get("leash_r", 70))   # ปรับพารามิเตอร์เอง + เขียน log
        boss_trk = BossTracker()   # ยืนยันบอสจริง กันควัน/เอฟเฟกต์ขาวหลอกให้หนีเปล่า
        portal_trk = PortalTracker()   # ยืนยันจุดวาร์ปจริง กันเอฟเฟกต์สกิลฟ้าหลอกให้หนีรัวๆ
        # กรอบหลอดเลือด 'มอนเป้าหมาย' (แถบแดงกลางบนจอ) — ยืนยันว่าเล็งโดนมอนจริง
        hpbar_reg = target_hpbar_region(self.winfo_screenwidth(), self.winfo_screenheight())

        def unstick(cur_keys):
            """ติดสิ่งกีดขวาง: ถอยนิด + 'เลียบกำแพง' (เดินตั้งฉากทิศที่จะไป) ให้อ้อมสิ่งกีดขวาง

            เดินเลียบตั้งฉากอ้อมกำแพงได้ดีกว่าสะบัดสุ่ม — ติดซ้ำสลับเลียบอีกฝั่ง
            (เลียบทางเดียวไม่หลุดก็ลองอีกทาง = wall-following แบบง่าย)"""
            release()
            moving = next(iter(cur_keys), "s")
            back = {"w": "s", "s": "w", "a": "d", "d": "a"}.get(moving, "s")
            perp = ("a", "d") if moving in ("w", "s") else ("w", "s")
            side = perp[1] if wall_side[0] == perp[0] else perp[0]   # สลับฝั่งถ้าติดซ้ำ
            wall_side[0] = side
            # ถอยหลุดจากกำแพงสั้นๆ แล้วเดินเลียบตั้งฉากยาวขึ้น (อ้อมสิ่งกีดขวาง)
            # ระยะเวลาเลียบปรับเองตามความถี่การติด (FarmTuner)
            for k, dur in ((back, 0.2), (side, tuner.side_dur)):
                if not self.aim_running.is_set():
                    return
                try:
                    pydirectinput.keyDown(k)
                    self._sleep_unless_stopped(self.aim_running, dur)
                finally:
                    try:
                        pydirectinput.keyUp(k)
                    except Exception:
                        pass

        try:
            # เผื่อเวลาให้ Windows สลับโฟกัสไปหน้าต่างเกมก่อน ค่อยเริ่มกดปุ่ม
            self._sleep_unless_stopped(self.aim_running, 0.4)
            if cfg["cal"] and not cal_is_valid(cfg["cal"]):
                # ค่าจูนเก่าเสื่อมสภาพ (สองแกนลู่เข้าหากัน) — ทิ้งแล้วจูนใหม่เลย
                cfg["cal"] = None
                self._aim_cal = None
            # ยังไม่เคยจูนทิศเดิน/เล็ง — จูนอัตโนมัติให้เลยก่อนเริ่ม (เดินสั้นๆ 4 ครั้ง)
            if not cfg["cal"] and self.aim_running.is_set():
                self._set_aim_status("🔧 จูนเล็งอัตโนมัติก่อนเริ่มฟาร์ม...", ORANGE)
                try:
                    cal = calibrate_aim_scale(
                        region, center, lambda s: self._set_aim_status("🔧 " + s, ORANGE),
                        hwnd=cfg["hwnd"], stop=self.aim_running.is_set)
                except Exception:
                    cal = None
                if not cal:
                    # จูนไม่ได้ — ตั้งค่าเริ่มจากสวิตช์สลับแกนไปก่อน แล้วให้ระบบจูน
                    # ต่อเนื่องระหว่างเดินปรับทิศให้เข้าที่เองภายในไม่กี่ก้าว
                    cal = {"m00": -8.0 if cfg["swap_lr"] else 8.0, "m01": 0.0,
                           "m10": 0.0, "m11": -8.0 if cfg["swap_ud"] else 8.0, "k": 8.0}
                    self._set_aim_status(
                        "⚠️ จูนก่อนเริ่มไม่ได้ (ติดกำแพง?) — จะค่อยๆ จูนเองระหว่างเดินหามอน",
                        ORANGE)
                cfg["cal"] = cal
                self._aim_cal = cal
                self.after(0, self._save_config)
                self.after(0, self._refresh_cal_label)
            while self.aim_running.is_set():
                frame = grab_bgr(region)
                now = time.time()
                adv = tuner.tick(now)   # ประเมิน+ปรับพารามิเตอร์เองทุก 30 วิ (จาก log จริง)
                if adv and adv != "ปกติ":
                    self._set_aim_status("🤖 ปรับเอง: " + adv, GRAY)
                # ตั้งเวลาหยุด — ฟาร์มครบเวลาที่ตั้งแล้วหยุดเอง
                if cfg["max_mins"] and now - farm_start > cfg["max_mins"] * 60:
                    self._set_aim_status(
                        f"⏲ ฟาร์มครบ {cfg['max_mins']} นาทีแล้ว — หยุดตามที่ตั้งเวลา", GREEN)
                    self._notify(f"✅ ฟาร์มครบ {cfg['max_mins']} นาที — หยุดแล้ว "
                                 f"(ตีมอน {stat_kills} ครั้ง, ตาย {stat_deaths} ครั้ง)")
                    break
                # สุ่มพักเป็นระยะ (humanization — ให้ดูเหมือนคนเล่น กันตรวจจับบอท)
                if cfg["human_break"] and now >= break_next:
                    release()
                    dur = random.uniform(30, 90)
                    self._set_aim_status(f"🎲 สุ่มพัก {dur:.0f} วิ (ให้เหมือนคนเล่น)...", ORANGE)
                    self._sleep_unless_stopped(self.aim_running, dur)
                    break_next = time.time() + random.uniform(900, 1500)
                    continue
                # อัปเดตสถิติทุก ~2 วิ
                if now - stat_ui_t > 2:
                    stat_ui_t = now
                    mn = (now - farm_start) / 60
                    self.after(0, lambda k=stat_kills, d=stat_deaths, m=mn:
                               self.farm_stat_label.configure(
                                   text=f"📊 ฟาร์มมา {m:.0f} นาที | ตีมอน {k} ครั้ง | ตาย {d} ครั้ง"))
                if not minimap_visible(frame):
                    # หลุดจากเกม/แผนที่ถูกปิด/มีหน้าต่างบัง — หยุดกดปุ่มทันที รอเห็นอีกครั้ง
                    release()
                    prog_gray = None
                    idle_t = roam_dir = roam_gray = roam_pc = None
                    axis_key = axis_gray = axis_pc = None
                    # กรอบอาจล้าสมัย (หน้าต่างเกม/จอขยับ) — ลองหากรอบแผนที่ใหม่ให้เอง
                    if self._relocate_map_region():
                        region = list(self.aim_region)
                        rw, rh = region[2] - region[0], region[3] - region[1]
                        self._set_aim_status("🔍 แผนที่ขยับ — ปรับกรอบแผนที่ใหม่ให้แล้ว ฟาร์มต่อ", GREEN)
                        continue
                    self._set_aim_status(
                        "🗺 มองไม่เห็นแผนที่ย่อในกรอบ — หลุดจากเกม/แผนที่ถูกปิด? หยุดรอจนกว่าจะเห็น...", RED)
                    self._sleep_unless_stopped(self.aim_running, 1.0)
                    continue
                # ตายไหม? — สแกนปุ่มเกิดใหม่ทุก ~1.5 วิ (ถ้าไม่ได้เปิดแท็บเกิดใหม่แยกไว้)
                # ตายแล้ว = หยุดฟาร์มทุกอย่าง ทำ flow เกิดใหม่+กลับจุดฟาร์มให้จบก่อน แล้วค่อยฟาร์มต่อ
                if not self.revive_running.is_set() and now >= death_next:
                    death_next = now + 1.5
                    if find_respawn_button(grab_bgr((0, 0,
                            self.winfo_screenwidth(), self.winfo_screenheight()))):
                        release()
                        death_times[:] = [t for t in death_times if now - t < 60]
                        death_times.append(now)
                        stat_deaths += 1
                        if len(death_times) >= 5:
                            self._set_aim_status(
                                "🛑 ตายซ้ำถี่เกินไป (5 ครั้ง/นาที) — จุดฟาร์มอันตราย? หยุดฟาร์ม", RED)
                            self._notify("⚠️ ตายซ้ำเกิน 5 ครั้ง/นาที — หยุดฟาร์มแล้ว มาดูหน่อย")
                            break
                        self._revive_do(cfg, self.aim_running, self._set_aim_status)
                        heal_peaks = {"hp": 1, "mp": 1}
                        prog_gray = None
                        idle_t = roam_dir = roam_gray = roam_pc = None
                        axis_key = axis_gray = axis_pc = None
                        continue
                # เฝ้าหลอดเลือดตัวเอง — เลือดต่ำสำคัญกว่าทุกอย่าง สลับไปกดฮีลรัวก่อน
                # (ถ้าเปิดเฝ้าจากแท็บฮีลค้างไว้ เธรดนั้นกดให้อยู่แล้ว ไม่ต้องกดซ้ำซ้อน)
                if cfg["heal_rows"] and not self.heal_running.is_set():
                    pcts = self._read_heal_pcts(cfg["heal_rows"], heal_bars, heal_peaks,
                                                heal_nf, window_origin(cfg["hwnd"]), now)
                    hp_pct = pcts.get("hp", 100)
                    # หนีวิกฤต: เลือดต่ำมาก + มีมอนใกล้ตัว → ถอยสวนทางกลุ่มมอนก่อน (กันโดนรุมตาย)
                    if cfg["flee_hp"] and hp_pct < cfg["flee_hp"]:
                        near = [d for d in dots
                                if (d[0] - pc[0]) ** 2 + (d[1] - pc[1]) ** 2
                                < (cfg["reach"] * 2.5) ** 2]
                        if near:
                            mxc = sum(d[0] for d in near) / len(near)
                            myc = sum(d[1] for d in near) / len(near)
                            dirs = farm_direction(pc[0] - mxc, pc[1] - myc, 3.0)  # หนีจากมอน
                            want = (walk_keys_from_cal(cfg["cal"], dirs) if cfg["cal"]
                                    else dirs_to_keys(dirs, cfg["swap_lr"], cfg["swap_ud"]))
                            hold_keys(want)
                            for r in cfg["heal_rows"]:   # กดฮีลไปพร้อมหนี
                                if pcts.get(r["bar"], 100) < r["pct"]:
                                    self._press_attack_key(r["key"])
                            self._set_aim_status(f"🏃 เลือด {hp_pct:.0f}% วิกฤต — ถอยหนีจากมอน+ฮีล", RED)
                            self._sleep_unless_stopped(self.aim_running, 0.15)
                            continue
                    if any(pcts.get(r["bar"], 100) < r["pct"] for r in cfg["heal_rows"]):
                        release()
                        self._heal_burst(cfg, heal_bars, heal_peaks)
                        prog_gray = None
                        idle_t = roam_dir = roam_gray = roam_pc = None
                        axis_key = axis_gray = axis_pc = None
                        continue
                gray = frame.mean(axis=2)   # ไว้เทียบวัดทิศแผนที่ระหว่างเดิน
                scan = mask_ui_icons(frame)   # ตัดไอคอน UI บนแผนที่ กันจับเป็นมอน/วาร์ปปลอม
                # ตัวเราบนแผนที่: บางแมพแผนที่นิ่ง/หนีบขอบ ตัวเราไม่อยู่กลางกรอบ
                pdot = find_player_dot(frame)
                if pdot:
                    pd_last, pd_last_t = pdot, now
                # วงโดนจุดมอนรุมทับจนรูปทรงเพี้ยนได้ — ใช้ตำแหน่งล่าสุดแทน (ตัวเราไม่วาร์ป)
                pc = pdot or (pd_last if pd_last and now - pd_last_t <= 3.0
                              else None) or (rw / 2, rh / 2)
                dots = find_red_dots(scan, sensitivity=cfg["sens"])
                # ตัดจุดสัตว์เลี้ยงเก็บของที่วิ่งตามเราออก — ไม่ใช่มอน อย่าไปไล่ตีมัน
                dots = self._pet_tracker.update(dots, pc[0], pc[1], now)
                if blacklist:   # ข้ามมอนที่พิสูจน์แล้วว่าเดินไม่ถึง/ตีไม่เข้า (มีหมดอายุ)
                    blacklist[:] = [b for b in blacklist if b[2] > now]
                    dots = [d for d in dots
                            if all((d[0] - b[0]) ** 2 + (d[1] - b[1]) ** 2 > 12 ** 2
                                   for b in blacklist)]
                # โหมดปักหลัก: ยืนจุดเริ่ม เดินหามอนแค่รอบๆ ในรัศมี แล้วกลับจุดเดิม
                # (ไม่ไล่มอนไกล/หลังกำแพง — แก้ปัญหาเดินติดขอบ)
                if cfg["leash_r"]:
                    if leash_home is None and pdot:
                        leash_home = pdot        # มาร์คจุดเริ่มครั้งแรกที่เห็นตัวเรา
                    if leash_home is not None:
                        hdx, hdy = leash_home[0] - pc[0], leash_home[1] - pc[1]
                        hdist = (hdx * hdx + hdy * hdy) ** 0.5
                        if hdist > tuner.leash_r:
                            # ห่างจุดเริ่มเกินรัศมี → เดินกลับจุดเริ่มก่อน (ไม่สนใจมอน)
                            dirs = farm_direction(hdx, hdy, 3.0)
                            want = (walk_keys_from_cal(cfg["cal"], dirs) if cfg["cal"]
                                    else dirs_to_keys(dirs, cfg["swap_lr"], cfg["swap_ud"]))
                            hold_keys(want)
                            self._set_aim_status(
                                f"↩️ กลับจุดยืน (ห่าง {hdist:.0f}px) — ปักหลักไม่ไล่มอนไกล", ORANGE)
                            idle_t = roam_dir = roam_gray = roam_pc = None
                            self._sleep_unless_stopped(self.aim_running, 0.12)
                            continue
                        # เลือกตีเฉพาะมอนที่อยู่ในรัศมีรอบจุดเริ่ม (ตัวไกล/หลังกำแพง ไม่ไล่)
                        dots = [d for d in dots
                                if (d[0] - leash_home[0]) ** 2
                                + (d[1] - leash_home[1]) ** 2 <= tuner.leash_r ** 2]
                # เว้นจุดฟ้าใกล้ตัวเรา (กันจับ 'ไอคอนตัวเราสีฟ้าตอนเข้าปาร์ตี้' เป็นวาร์ปแล้วเลี่ยงตัวเอง)
                # จุดวาร์ป: ผ่าน PortalTracker ยืนยันต่อเนื่องหลายเฟรม (กันเอฟเฟกต์สกิลฟ้ากระพริบ)
                portals = [(x - pc[0], y - pc[1])
                           for x, y, _a in portal_trk.update(find_blue_dots(scan), now)
                           if (x - pc[0]) ** 2 + (y - pc[1]) ** 2 > 16 ** 2]
                # หาบอสแมพ (กะโหลกขาว) — เจอใกล้ตัวให้หนีออกห่างก่อนเรื่องอื่น (บอสอันตราย)
                # ผ่าน BossTracker ก่อน: ยืนยันว่านิ่งจริงหลายเฟรม กันควัน/เอฟเฟกต์สกิลขาว
                if cfg["avoid_boss"]:
                    boss = boss_trk.update(find_boss(frame, pc), now)
                    if boss is not None:
                        bx, by = boss[0] - pc[0], boss[1] - pc[1]
                        if (bx * bx + by * by) ** 0.5 < cfg["avoid"] * 2.2:
                            release()
                            dirs = {"up" if by > 0 else "down",
                                    "left" if bx > 0 else "right"}   # หนีสวนทางบอส
                            want = (walk_keys_from_cal(cfg["cal"], dirs) if cfg["cal"]
                                    else dirs_to_keys(dirs, cfg["swap_lr"], cfg["swap_ud"]))
                            hold_keys(want)
                            self._set_aim_status("💀 เจอบอสแมพ! กำลังหนีออกห่าง", RED)
                            self._sleep_unless_stopped(self.aim_running, 0.15)
                            continue
                action, data = farm_decide(dots, portals, rw, rh,
                                           cfg["reach"], cfg["avoid"], center=pc,
                                           aoe=cfg["aoe_group"])
                if action != "idle":
                    idle_t = roam_dir = roam_gray = None   # เจอมอนแล้ว — จบช่วงลาดตระเวน
                if action != "walk" and axis_key is not None:
                    # จบช่วงเดิน — ปิดการวัดแกนค้างไว้ (ยาวพอก็เก็บผลจูน)
                    if cfg["cal"] and axis_gray is not None and now - axis_t0 >= 0.35:
                        self._passive_axis_update(cfg["cal"], axis_key, axis_gray, gray,
                                                  axis_pc, pdot)
                    axis_key = axis_gray = axis_pc = None
                if action == "idle":
                    prog_gray = None
                    if idle_t is None:
                        idle_t = now
                        release()
                    # มอนหมดนานเกินเกณฑ์ → เปลี่ยนห้อง/แชนแนล (เล่นมาโครที่อัดไว้)
                    if cfg["channel_secs"] and now - idle_t > cfg["channel_secs"]:
                        release()
                        self._set_aim_status("🔀 มอนหมดนาน — เปลี่ยนห้อง/แชนแนล", ORANGE)
                        if cfg["hwnd"]:
                            focus_window(cfg["hwnd"])
                            time.sleep(0.2)
                        self._play_events(self._channel_macro, self.aim_running.is_set)
                        self._sleep_unless_stopped(self.aim_running, 2.5)   # รอโหลดห้องใหม่
                        if not minimap_visible(grab_bgr(region)):
                            self._relocate_map_region()
                            region = list(self.aim_region)
                            rw, rh = region[2] - region[0], region[3] - region[1]
                        idle_t = roam_dir = roam_gray = roam_pc = None
                        continue
                    if now - idle_t < 0.5:
                        # ยืนรอแวบเดียวกันภาพหลอก (มอนเพิ่งตายจุดยังไม่หาย) แล้วรีบออกหา
                        self._set_aim_status("👀 ไม่เจอมอนบนแผนที่ — กำลังออกหา...", ORANGE)
                        self._sleep_unless_stopped(self.aim_running, 0.15)
                        continue
                    # หลักบอทลาดตระเวน: แผนที่ว่างนานพอแล้วต้องออกเดินหามอนเอง
                    # สุ่มทิศเดินทีละช่วง (ไม่ย้อนทางเดิมทันที) เลี่ยงจุดวาร์ปเสมอ
                    if roam_dir is None or now >= roam_until:
                        # หมุนกล้องสำรวจมุมใหม่ก่อนออกเดิน (ถ้าเปิด) — สลับหมุนซ้าย/ขวา + เงยดูด้านหน้า
                        if cfg.get("cam_search"):
                            self._set_aim_status("🔄 หมุนกล้องมองหามอน...", ORANGE)
                            cam_dir[0] = -cam_dir[0]
                            self._rotate_camera(260 * cam_dir[0], -40)
                        choices = [d for d in ("up", "down", "left", "right")
                                   if not _portal_ahead(d, portals, cfg["avoid"])
                                   and (roam_dir is None or d != _OPPOSITE[roam_dir])]
                        roam_dir = random.choice(choices or ["up", "down", "left", "right"])
                        # ขายาวหน่อย — เปลี่ยนทิศถี่ๆ จะเดินวนใกล้ที่เดิม หามอนไม่เจอสักที
                        roam_until = now + random.uniform(3.5, 5.5)
                    dirs = steer_around_portals({roam_dir}, portals, cfg["avoid"])
                    if cfg["cal"]:
                        want = walk_keys_from_cal(cfg["cal"], dirs)
                    else:
                        want = dirs_to_keys(dirs, cfg["swap_lr"], cfg["swap_ud"])
                    hold_keys(want)
                    # ติดกำแพงระหว่างลาดตระเวน (แผนที่+วงผู้เล่นไม่ขยับ) — สะบัดออกเปลี่ยนทิศ
                    if roam_gray is None:
                        roam_gray, roam_pc, roam_t = gray, pdot, now
                    elif now - roam_t >= 1.1:
                        rdx, rdy = _minimap_shift(roam_gray, gray)
                        moved = (rdx * rdx + rdy * rdy) ** 0.5
                        if roam_pc and pdot:
                            moved = max(moved, ((pdot[0] - roam_pc[0]) ** 2
                                                + (pdot[1] - roam_pc[1]) ** 2) ** 0.5)
                        if moved < 2:
                            unstick(tuple(held))
                            roam_dir = None
                        roam_gray, roam_pc, roam_t = None, None, 0.0
                    self._set_aim_status(
                        f"🧭 ไม่เจอมอน — เดินลาดตระเวนหา ({' '.join(sorted(want)).upper()})",
                        ORANGE)
                    self._sleep_unless_stopped(self.aim_running,
                                               0.12 if cfg["cal"] else cfg["step_secs"])
                    continue
                if action == "blocked":
                    release()
                    prog_gray = None
                    self._set_aim_status(
                        f"🚫 มอนที่เห็นอยู่ติดจุดวาร์ปหมด ({len(portals)} วาร์ป) — รอตัวอื่น...", ORANGE)
                    self._sleep_unless_stopped(self.aim_running, 0.6)
                    continue
                if action == "attack":
                    release()
                    prog_gray = None
                    tgt, _dist = data
                    if atk_pos and ((tgt[0] - atk_pos[0]) ** 2
                                    + (tgt[1] - atk_pos[1]) ** 2) <= 15 ** 2:
                        atk_rounds += 1
                    else:
                        atk_pos, atk_rounds, hp_seen = (tgt[0], tgt[1]), 1, False
                    # เล็งเม้าส์ไปมอน + แก้เล็งพลาดเอง (aim_mode): หลอดไม่ขึ้น กวาดหาจนหลอดขึ้น
                    if cfg["aim_mode"]:
                        self._aim_search(cfg, center, tgt, pc, hpbar_reg)
                    hp_w = self._read_hpbar(hpbar_reg)   # หลอดเลือดมอนเป้าหมาย (กลางบนจอ)
                    if hp_w > 80:
                        hp_seen = True
                    # จับคิลแม่นจากหลอด: เคยเห็นหลอด แล้วหาย = มอนตายจริง -> เปลี่ยนเป้าทันที
                    if hp_seen and hp_w < 20:
                        atk_pos, atk_rounds, hp_seen = None, 0, False
                        stat_kills += 1
                        tuner.record("kill")
                        self._set_aim_status("💀 มอนตาย (หลอดหมด) — เปลี่ยนเป้า", GREEN)
                        continue
                    # ข้ามมอน: เห็นหลอด(กำลังตีเข้า) ให้โอกาสตีมากกว่า / ไม่เห็นเลย = เล็งไม่โดน ข้ามไว
                    if atk_rounds > (6 if hp_seen else 3):
                        blacklist.append((tgt[0], tgt[1], now + 25))
                        tuner.record("blacklist")
                        atk_pos, atk_rounds, hp_seen = None, 0, False
                        self._set_aim_status(
                            "🛡 มอนอึด/หลอดไม่ลด — ข้ามไปก่อน" if hp_seen
                            else "🙅 ตีไม่เข้า/เอื้อมไม่ถึง — ข้ามไปหาตัวอื่น", ORANGE)
                        continue
                    tag = "✅ เลือดมอนขึ้น (เล็งโดน)" if hp_w > 80 else "(ยังไม่เห็นหลอด)"
                    self._set_aim_status(
                        f"⚔️ กำลังตี {tag} ({len(dots)} ตัวรอบตัว)", GREEN)
                    self._farm_attack(cfg)
                    if not hp_seen:   # สาย AOE (ไม่มีหลอดยืนยัน) — นับคิลแบบประมาณเหมือนเดิม
                        stat_kills += 1
                        tuner.record("kill")
                    continue
                if action == "flee":
                    dirs, note = data, "⚠️ ใกล้จุดวาร์ป — ถอยออกก่อน"
                    prog_gray = None
                    if cfg["cal"]:
                        want = walk_keys_from_cal(cfg["cal"], dirs)
                    else:
                        want = dirs_to_keys(dirs, cfg["swap_lr"], cfg["swap_ud"])
                else:   # "walk"
                    dirs, tgt, dist = data
                    note = f"🚶 เดินเข้าหามอน ห่าง {dist:.0f}px" + \
                           (f" (เลี่ยง {len(portals)} วาร์ป)" if portals else "")
                    # จับติดกำแพง: เดินมา ~0.7 วิแล้วแผนที่แทบไม่ขยับ = ติดสิ่งกีดขวาง
                    # (ตรวจไวขึ้นจาก 1.1 → 0.7 วิ ไม่ยืนดันกำแพงนาน)
                    if prog_gray is None:
                        prog_gray, prog_pc, prog_t = gray, pdot, now
                    elif now - prog_t >= 0.7:
                        pdx, pdy = _minimap_shift(prog_gray, gray)
                        moved = (pdx * pdx + pdy * pdy) ** 0.5
                        if prog_pc and pdot:
                            moved = max(moved, ((pdot[0] - prog_pc[0]) ** 2
                                                + (pdot[1] - prog_pc[1]) ** 2) ** 0.5)
                        if moved < 2:
                            stuck_n += 1
                            tuner.record("stuck")
                            unstick(tuple(held))   # ครั้งแรกเลียบฝั่งหนึ่ง ครั้งสองสลับอีกฝั่ง
                            # เลียบอ้อมแล้วยังไม่หลุด = มอนอยู่หลังกำแพง/ในป้อม เดินไปไม่ถึงจริง
                            # ข้ามไปหาตัวอื่น (จำนวนครั้งก่อนข้ามปรับเองตามความถี่การติด = tuner.giveup_n)
                            if stuck_n >= tuner.giveup_n:
                                blacklist.append((tgt[0], tgt[1], now + 25))
                                tuner.record("blacklist")
                                stuck_n = 0
                                wall_side[0] = None
                                self._set_aim_status(
                                    "🚧 มอนตัวนี้อยู่หลังกำแพง/ในป้อม เดินไปไม่ถึง — ข้ามไปหาตัวอื่น",
                                    ORANGE)
                            else:
                                self._set_aim_status("🧱 ติดกำแพง — เลียบอ้อม", ORANGE)
                            prog_gray = None
                            axis_key = axis_gray = None
                            continue
                        stuck_n = 0
                        wall_side[0] = None   # ขยับได้แล้ว — รีเซ็ตทิศเลียบ
                        prog_gray, prog_pc, prog_t = gray, pdot, now
                    if cfg["cal"]:
                        # เดินด้วยทิศจริงจากเมทริกซ์จูน (แผนที่หมุนยังไงก็เดินถูก)
                        # เป้าเฉียงกดสองปุ่มเดินทแยง; ก้าวปุ่มเดียววัดทิศจูนต่อเนื่องด้วย
                        want = walk_keys_from_cal(cfg["cal"], dirs)
                        kd = (KEY_TO_DIR.get(next(iter(want)))
                              if len(want) == 1 else None)
                        if kd != axis_key:
                            if (axis_key is not None and axis_gray is not None
                                    and now - axis_t0 >= 0.35):
                                self._passive_axis_update(cfg["cal"], axis_key, axis_gray,
                                                          gray, axis_pc, pdot)
                            axis_key, axis_gray, axis_pc, axis_t0 = kd, gray, pdot, now
                        elif now - axis_t0 >= 0.6 and axis_gray is not None:
                            self._passive_axis_update(cfg["cal"], axis_key, axis_gray,
                                                      gray, axis_pc, pdot)
                            axis_gray, axis_pc, axis_t0 = gray, pdot, now
                    else:
                        want = dirs_to_keys(dirs, cfg["swap_lr"], cfg["swap_ud"])
                    if cfg["aim_mode"]:
                        # เดินไปก็เอาเม้าส์ชี้มอนเป้าหมายตามไปด้วย — ถึงระยะแล้วกดสกิลได้ทันที
                        px, py = self._aim_screen_point(cfg, center,
                                                        tgt[0] - pc[0], tgt[1] - pc[1])
                        self.mouse_ctl.position = (int(px), int(py))
                        note = "🚶🎯 เดิน+เม้าส์ชี้มอน ห่าง " + f"{dist:.0f}px"
                hold_keys(want)
                self._set_aim_status(f"{note} ({' '.join(sorted(want)).upper()})",
                                     ORANGE if action == "flee" else GREEN)
                # มีค่าจูนแล้วเดินก้าวถี่ (ตอบสนองไว เม้าส์ชี้ตามลื่น) ไม่งั้นตามจังหวะก้าวเดิม
                self._sleep_unless_stopped(self.aim_running,
                                           0.12 if cfg["cal"] else cfg["step_secs"])
        except Exception as e:
            self._set_aim_status(f"⚠️ {str(e) or type(e).__name__}", RED)
        finally:
            release()
            try:
                tuner.close(kills=stat_kills, deaths=stat_deaths)
            except Exception:
                pass
            if cfg["cal"]:   # เก็บค่าจูนล่าสุด (รวมที่ปรับระหว่างเดิน) ไว้ใช้รอบหน้า
                self.after(0, self._save_config)
                self.after(0, self._refresh_cal_label)
        self.aim_running.clear()
        self.after(0, self._update_aim_ui)

    def _update_aim_ui(self):
        hk = self._hk("aim")
        suffix = f"  ({hk})" if hk and hk != "ยังไม่ตั้ง" else ""
        if self.aim_running.is_set():
            self.aim_btn.configure(text=f"⏹  หยุดฟาร์ม{suffix}", fg_color=RED, hover_color="#c04545")
        else:
            self.aim_btn.configure(text=f"▶  เริ่มฟาร์มมอน{suffix}", fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    # ---- แท็บ: เล็งมอน (เม้าส์ชี้มอนอย่างเดียว — เราเป็นคนกดสกิลเอง) ----
    def _build_point_tab(self, tab):
        box = self._tab_box(tab)
        ctk.CTkLabel(box, text="เม้าส์เล็งชี้มอนให้อัตโนมัติอย่างเดียว ไม่เดิน ไม่กดสกิล — เรากดสกิลเองตามจังหวะที่ต้องการ\n"
                              "อ่านจุดมอนจากแผนที่ขวาบน (ใช้กรอบ/ความไว/ค่าจูนชุดเดียวกับแท็บฟาร์ม)\n"
                              "แล้วเล็งละเอียดด้วยภาพจอ: จับตัวมอนที่ขยับรอบจุดเล็ง เม้าส์ดูดเข้าตัวจริง แม่นและไว",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 8))

        row = ctk.CTkFrame(box)
        row.pack(fill="x", pady=4)
        ctk.CTkLabel(row, text="🎯 เล็งเฉพาะมอนที่ห่างตัวเราไม่เกิน",
                     font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=8)
        self.point_reach = ctk.CTkEntry(row, width=56, justify="center")
        self.point_reach.insert(0, "80")
        self.point_reach.pack(side="left")
        ctk.CTkLabel(row, text="px บนแผนที่").pack(side="left", padx=4)

        self.point_status = ctk.CTkLabel(box, text="ยังไม่เริ่ม", text_color="#888888",
                                         justify="left")
        self.point_status.pack(anchor="w", padx=4, pady=(8, 4))

        self.point_btn = ctk.CTkButton(box, text="▶  เริ่มเล็งมอน", height=44,
                                       font=ctk.CTkFont(size=15, weight="bold"),
                                       fg_color=GREEN, hover_color="#268c60",
                                       command=self.toggle_point)
        self.point_btn.pack(fill="x", pady=6)

        ctk.CTkLabel(box, text="💡 จูนเล็งก่อน (ปุ่ม 🔧 ในแท็บฟาร์ม) จะแม่นขึ้นมาก | ระหว่างเปิด เม้าส์จะถูกโปรแกรม\n"
                              "ขยับตาม — ตั้งปุ่มลัด (แท็บตั้งค่า) ไว้กดปิดได้ทันทีที่อยากใช้เม้าส์เอง",
                     text_color="#888888", justify="left").pack(anchor="w", padx=4)

    def _update_point_ui(self):
        hk = self._hk("point")
        suffix = f"  ({hk})" if hk and hk != "ยังไม่ตั้ง" else ""
        if self.point_running.is_set():
            self.point_btn.configure(text=f"⏹  หยุดเล็งมอน{suffix}",
                                     fg_color=RED, hover_color="#c04545")
        else:
            self.point_btn.configure(text=f"▶  เริ่มเล็งมอน{suffix}",
                                     fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    def _set_point_status(self, text, color):
        self.after(0, lambda: self.point_status.configure(text=text, text_color=color))

    def toggle_point(self):
        if self.point_running.is_set():
            self.point_running.clear()
            self._update_point_ui()
            return
        if self._app_covers_map():
            self._set_point_status(
                "🚫 หน้าต่างโปรแกรมบังแผนที่เกม! ย้ายหน้าต่างนี้ออกจากมุมขวาบน (หรือกด 🗕 ย่อ) แล้วเริ่มใหม่",
                RED)
            return
        try:
            reach = max(10, int(self.point_reach.get()))
        except ValueError:
            reach = 80
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        cfg = {"region": list(self.aim_region), "sens": int(round(self.aim_sens.get())),
               "cal": self._aim_cal, "reach": reach,
               "hwnd": wins[0][0] if wins else None,
               "swap_lr": bool(self.walk_swap_lr.get()),
               "swap_ud": bool(self.walk_swap_ud.get())}
        if not cfg["cal"]:
            self._set_point_status("💡 ยังไม่จูนเล็ง — ใช้ค่าประมาณไปก่อน (จูนที่แท็บฟาร์มจะแม่นขึ้นมาก)",
                                   ORANGE)
        self._point_tracker = PetTracker()
        self.point_running.set()
        threading.Thread(target=self._point_loop, args=(cfg,), daemon=True).start()
        self._update_point_ui()

    def _point_loop(self, cfg):
        """เล็งเม้าส์ชี้มอนล้วนๆ ~20 ครั้ง/วิ: ล็อคเป้าใกล้ตัวสุด เกาะตามจนตาย/หลุดระยะ
        แล้วหาตัวใหม่เอง — โครงเดียวกับเล็งตอนฟาร์มแต่ไม่มีเดิน/กดสกิล/เวลาจำกัด"""
        region = cfg["region"]
        rx1, ry1 = region[0], region[1]
        rw, rh = region[2] - rx1, region[3] - ry1
        center = window_center(cfg["hwnd"]) if cfg["hwnd"] else None
        if center is None:
            center = (self.winfo_screenwidth() // 2, self.winfo_screenheight() // 2)
        sw = ctypes.windll.user32.GetSystemMetrics(0)
        sh = ctypes.windll.user32.GetSystemMetrics(1)
        cx, cy = rw / 2, rh / 2
        tgt = None
        vel = (0.0, 0.0)
        last_t = None
        lost_since = None
        sm = None
        ref_frame = None
        ref_org = None
        ref_t = 0.0
        aim_off = (0.0, 0.0)
        last_full = 0.0
        last_ui = 0.0
        try:
            while self.point_running.is_set():
                t0 = time.time()
                # เกาะเป้าด้วยหน้าต่างแคบ (เร็ว) + แคปเต็มแผนที่เป็นระยะ ไว้อัปเดต
                # ตำแหน่งวงตัวเรา/หามอนตัวใหม่
                if tgt is not None and t0 - last_full < 0.4:
                    sx1 = max(0, int(tgt[0]) - self.AIM_SEARCH)
                    sy1 = max(0, int(tgt[1]) - self.AIM_SEARCH)
                    bbox = [rx1 + sx1, ry1 + sy1,
                            rx1 + min(rw, int(tgt[0]) + self.AIM_SEARCH),
                            ry1 + min(rh, int(tgt[1]) + self.AIM_SEARCH)]
                    off = (sx1, sy1)
                else:
                    bbox, off, last_full = list(region), (0, 0), t0
                try:
                    frame = grab_bgr(bbox)
                except Exception:
                    self._sleep_unless_stopped(self.point_running, 0.3)
                    continue
                if off == (0, 0):
                    if not minimap_visible(frame):
                        # กรอบเดิมมองไม่เห็นแผนที่ (หน้าต่าง/จอขยับ) — ลองหากรอบใหม่ให้เอง
                        self._set_point_status("🔍 แผนที่ขยับ — กำลังหากรอบแผนที่ใหม่...", ORANGE)
                        if self._relocate_map_region():
                            region = list(self.aim_region)
                            rx1, ry1 = region[0], region[1]
                            rw, rh = region[2] - rx1, region[3] - ry1
                            cx, cy = rw / 2, rh / 2
                            tgt = None
                            continue
                        self._set_point_status(
                            "🗺 มองไม่เห็นแผนที่ย่อ — เปิดเกมให้เห็นแผนที่ หรือกดหาแผนที่ในแท็บฟาร์ม", RED)
                        self._sleep_unless_stopped(self.point_running, 0.8)
                        continue
                    pd = find_player_dot(frame)
                    if pd:
                        cx, cy = pd
                    frame = mask_ui_icons(frame)
                found = find_red_dots(frame, sensitivity=cfg["sens"], center_ignore=0)
                dots = [(x + off[0], y + off[1], a) for x, y, a in found
                        if abs(x + off[0] - cx) > 9 or abs(y + off[1] - cy) > 9]
                dots = self._point_tracker.update(dots, cx, cy, t0) if off == (0, 0) \
                    else self._point_tracker.filter(dots)
                pick = pick_target(dots, tgt, cx, cy, cfg["reach"], self.AIM_SEARCH)
                now = time.time()
                if pick is None:
                    if lost_since is None:
                        lost_since = now
                    elif now - lost_since > self.AIM_LOST_SECS:
                        tgt, sm, lost_since = None, None, None   # หาตัวใหม่รอบถัดไป
                        aim_off = (0.0, 0.0)
                else:
                    lost_since = None
                    if tgt is not None and last_t and now > last_t:
                        dt = now - last_t
                        vel = (0.5 * vel[0] + 0.5 * (pick[0] - tgt[0]) / dt,
                               0.5 * vel[1] + 0.5 * (pick[1] - tgt[1]) / dt)
                    tgt = (pick[0], pick[1])
                    last_t = now
                if tgt is not None:
                    lx = max(-6.0, min(6.0, vel[0] * self.AIM_LEAD))
                    ly = max(-6.0, min(6.0, vel[1] * self.AIM_LEAD))
                    px, py = self._aim_screen_point(cfg, center,
                                                    tgt[0] + lx - cx, tgt[1] + ly - cy)
                    # เล็งละเอียดด้วยภาพจอ (ก้อนที่ขยับ = ตัวมอนจริง)
                    R = self.AIM_REFINE_R
                    gx = max(0, min(sw - 2 * R, ((int(px) >> 5) << 5) - R))
                    gy = max(0, min(sh - 2 * R, ((int(py) >> 5) << 5) - R))
                    org = (gx, gy)
                    if t0 - ref_t >= 0.12:
                        hit = None
                        try:
                            curf = grab_bgr((gx, gy, gx + 2 * R, gy + 2 * R))
                            if ref_org == org and ref_frame is not None and t0 - ref_t <= 0.8:
                                hit = find_moving_blob(ref_frame, curf, org, (px, py),
                                                       avoid=center)
                            ref_frame, ref_org, ref_t = curf, org, t0
                        except Exception:
                            pass
                        if hit is not None and ((hit[0] - px) ** 2
                                                + (hit[1] - py) ** 2) <= (R * 0.95) ** 2:
                            aim_off = (0.5 * aim_off[0] + 0.5 * (hit[0] - px),
                                       0.5 * aim_off[1] + 0.5 * (hit[1] - py))
                        else:
                            aim_off = (aim_off[0] * 0.8, aim_off[1] * 0.8)
                    px += aim_off[0]
                    py += aim_off[1]
                    sm = (px, py) if sm is None else (0.3 * sm[0] + 0.7 * px,
                                                     0.3 * sm[1] + 0.7 * py)
                    self.mouse_ctl.position = (int(round(sm[0])), int(round(sm[1])))
                    if now - last_ui >= 0.4:
                        last_ui = now
                        d = ((tgt[0] - cx) ** 2 + (tgt[1] - cy) ** 2) ** 0.5
                        self._set_point_status(
                            f"🎯 เล็งมอนอยู่ (ห่าง {d:.0f}px บนแผนที่, มอนแถวนี้ {len(dots)})",
                            GREEN)
                elif now - last_ui >= 0.4:
                    last_ui = now
                    self._set_point_status(
                        f"👀 ไม่มีมอนในระยะ {cfg['reach']}px — รอมอนเข้ามาใกล้...", ORANGE)
                elapsed = time.time() - t0
                self._sleep_unless_stopped(self.point_running,
                                           max(0.01, self.AIM_HZ - elapsed))
        except Exception as e:
            self._set_point_status(f"⚠️ {str(e) or type(e).__name__}", RED)
        self.point_running.clear()
        self.after(0, self._update_point_ui)

    # ---- แท็บ: ตายแล้วเกิดใหม่ + เดินกลับจุดฟาร์ม (ระบบแยก ทำงานคู่กับฟาร์มได้) ----
    def _build_revive_tab(self, tab):
        box = self._tab_box(tab)
        ctk.CTkLabel(box, text="เฝ้าดูว่าตัวละครตายไหม — ตายแล้วกดปุ่ม 'เกิดใหม่ในเมือง' ให้เอง\n"
                              "รอฟื้นเสร็จแล้วเดินกลับ 'จุดฟาร์ม' ที่มาร์คไว้ (เทียบตำแหน่งวงฟ้าตัวเราบนแผนที่)\n"
                              "แยกจากระบบฟาร์ม — เปิดคู่กับฟาร์มได้ ตายเมื่อไหร่ระบบนี้จัดการ ฟาร์มทำต่อเอง",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 8))

        r1 = ctk.CTkFrame(box)
        r1.pack(fill="x", pady=4)
        ctk.CTkButton(r1, text="📍 มาร์คจุดฟาร์ม (ยืนตรงจุดที่จะกลับมา แล้วกด)",
                      height=40, fg_color="#444444", hover_color="#555555",
                      command=self._mark_revive_home).pack(side="left", padx=(10, 8), pady=8)
        self.revive_home_label = ctk.CTkLabel(r1, text="ยังไม่มาร์คจุดฟาร์ม",
                                              text_color="#888888")
        self.revive_home_label.pack(side="left", padx=4)

        # ---- มาโครวาร์ป: อัดขั้นตอนวาร์ปกลับเอง (เผื่อเกิดใหม่คนละแมพ ต้องเปิดแผนที่วาร์ป) ----
        ctk.CTkFrame(box, height=2, fg_color="#3a3a3a").pack(fill="x", pady=(10, 4))
        ctk.CTkLabel(box, text="🌀 มาโครวาร์ปกลับ (ถ้าเกิดใหม่คนละแมพ) — อัดครั้งเดียว: หลังเกิดใหม่\n"
                              "กดเปิดแผนที่ → คลิกโซนฟาร์ม → กดปุ่มวาร์ป เอง 1 รอบ ระบบจะเล่นซ้ำให้ทุกครั้งที่ตาย",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", padx=4, pady=(2, 4))
        rw_row = ctk.CTkFrame(box)
        rw_row.pack(fill="x", pady=4)
        self.warp_rec_btn = ctk.CTkButton(rw_row, text="🔴 อัดมาโครวาร์ป", width=170,
                                          fg_color="#444444", hover_color="#555555",
                                          command=self._toggle_warp_record)
        self.warp_rec_btn.pack(side="left", padx=(10, 6), pady=8)
        ctk.CTkButton(rw_row, text="🗑 ล้าง", width=70, fg_color="#444444",
                      hover_color="#555555", command=self._clear_warp_macro).pack(side="left", padx=4)
        self.warp_macro_label = ctk.CTkLabel(rw_row, text="", text_color="#888888")
        self.warp_macro_label.pack(side="left", padx=8)

        r_rb = ctk.CTkFrame(box)
        r_rb.pack(fill="x", pady=4)
        self.rebuff_on = ctk.CTkSwitch(
            r_rb, text="🛡 ร่ายบัพใหม่หลังเกิดใหม่ (ใช้ปุ่มบัพที่ติ๊กไว้ในแท็บ ⏰ กดบัพ)",
            font=ctk.CTkFont(size=14), command=self._save_config)
        self.rebuff_on.pack(side="left", padx=(12, 4), pady=6)

        r2 = ctk.CTkFrame(box)
        r2.pack(fill="x", pady=4)
        ctk.CTkLabel(r2, text="⏱️ เดินกลับนานสุด", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 6), pady=8)
        self.revive_walk_secs = ctk.CTkEntry(r2, width=56, justify="center")
        self.revive_walk_secs.insert(0, "30")
        self.revive_walk_secs.pack(side="left")
        ctk.CTkLabel(r2, text="วิ (เดินไม่ถึงในเวลานี้ = ยอมอยู่ตรงที่เกิดใหม่)"
                     ).pack(side="left", padx=6)

        self.revive_status = ctk.CTkLabel(box, text="ยังไม่เริ่ม", text_color="#888888",
                                          justify="left")
        self.revive_status.pack(anchor="w", padx=4, pady=(8, 4))

        self.revive_btn = ctk.CTkButton(box, text="▶  เริ่มเฝ้าตาย", height=44,
                                        font=ctk.CTkFont(size=15, weight="bold"),
                                        fg_color=GREEN, hover_color="#268c60",
                                        command=self.toggle_revive)
        self.revive_btn.pack(fill="x", pady=6)
        self._refresh_warp_label()

        ctk.CTkLabel(box, text="💡 ต้องมาร์คจุดฟาร์มก่อนถึงจะเดินกลับได้ (ไม่มาร์ค = เกิดใหม่เฉยๆ ไม่เดินกลับ)\n"
                              "เดินกลับใช้ค่าจูนทิศจากแท็บฟาร์ม — จูนไว้ก่อนจะแม่นสุด | ใช้กรอบแผนที่เดียวกับฟาร์ม",
                     text_color="#888888", justify="left").pack(anchor="w", padx=4)

    def _play_events(self, events, is_running):
        """เล่นลำดับ event ที่อัดไว้ (kd/ku/mc/ms/mm) 1 รอบ — ใช้ร่วมมาโครวาร์ป

        is_running = ฟังก์ชันคืน True ตราบที่ยังควรเล่นต่อ (กดหยุด/ตายซ้ำก็หยุดได้ทันที)
        คืน True ถ้าเล่นจบครบ, False ถ้าถูกสั่งหยุดกลางคัน (ปล่อยปุ่มค้างให้เสมอ)"""
        btn_map = {"left": Button.left, "right": Button.right, "middle": Button.middle}
        keys_down, btns_down = set(), set()
        done = True
        last_t = 0.0
        try:
            for ev in events:
                deadline = time.time() + (ev[0] - last_t)
                while is_running():
                    remain = deadline - time.time()
                    if remain <= 0:
                        break
                    time.sleep(min(remain, 0.05))
                if not is_running():
                    done = False
                    break
                last_t, kind = ev[0], ev[1]
                try:
                    if kind == "kd":
                        pydirectinput.keyDown(ev[2]); keys_down.add(ev[2])
                    elif kind == "ku":
                        pydirectinput.keyUp(ev[2]); keys_down.discard(ev[2])
                    elif kind == "mc":
                        _, _, x, y, bname, pressed = ev
                        self.mouse_ctl.position = (x, y)
                        b = btn_map.get(bname, Button.left)
                        if pressed:
                            self.mouse_ctl.press(b); btns_down.add(b)
                        else:
                            self.mouse_ctl.release(b); btns_down.discard(b)
                    elif kind == "ms":
                        self.mouse_ctl.position = (ev[2], ev[3])
                        self.mouse_ctl.scroll(ev[4], ev[5])
                    elif kind == "mm":
                        self.mouse_ctl.position = (ev[2], ev[3])
                except Exception:
                    pass
        finally:
            for k in keys_down:
                try:
                    pydirectinput.keyUp(k)
                except Exception:
                    pass
            for b in btns_down:
                try:
                    self.mouse_ctl.release(b)
                except Exception:
                    pass
        return done

    def _toggle_warp_record(self):
        """อัด/หยุดอัดมาโครวาร์ป — อัดทุกปุ่มคีย์บอร์ด+คลิก+เลื่อนเม้าส์ (ไว้เปิดแผนที่ กดวาร์ป)"""
        if self._warp_recording:
            self._warp_recording = False
            for lis in self._warp_rec_listeners:
                lis.stop()
            self._warp_rec_listeners = []
            self._save_warp_macro()
            self.warp_rec_btn.configure(text="🔴 อัดมาโครวาร์ป", fg_color="#444444",
                                        hover_color="#555555")
            self._refresh_warp_label()
            return
        if self.revive_running.is_set():
            return
        self._warp_macro = []
        self._warp_recording = True
        t0 = time.time()

        def on_press(key, injected=False):
            if injected:
                return
            n = pynput_to_name(key)
            if n:
                self._warp_macro.append([time.time() - t0, "kd", n])

        def on_release(key, injected=False):
            if injected:
                return
            n = pynput_to_name(key)
            if n:
                self._warp_macro.append([time.time() - t0, "ku", n])

        def on_click(x, y, button, pressed, injected=False):
            if injected:
                return
            self._warp_macro.append([time.time() - t0, "mc", x, y, button.name, pressed])

        def on_scroll(x, y, dx, dy, injected=False):
            if injected:
                return
            self._warp_macro.append([time.time() - t0, "ms", x, y, dx, dy])

        kl = keyboard.Listener(on_press=on_press, on_release=on_release)
        ml = mouse.Listener(on_click=on_click, on_scroll=on_scroll)
        kl.start(); ml.start()
        self._warp_rec_listeners = [kl, ml]
        self.warp_rec_btn.configure(text="⏹ หยุดอัด (กดวาร์ปในเกมให้ครบก่อน)",
                                    fg_color=ORANGE, hover_color="#c78a2e")
        self._refresh_warp_label()

    def _clear_warp_macro(self):
        self._warp_macro = []
        self._save_warp_macro()
        self._refresh_warp_label()

    def _refresh_warp_label(self):
        n = len(self._warp_macro)
        if self._warp_recording:
            self.warp_macro_label.configure(text=f"🔴 กำลังอัด... ({n} จังหวะ)",
                                            text_color=ORANGE)
        elif n:
            self.warp_macro_label.configure(text=f"✅ มีมาโครวาร์ป {n} จังหวะ", text_color=GREEN)
        else:
            self.warp_macro_label.configure(text="ยังไม่มีมาโครวาร์ป (ตายแล้วจะเดินกลับอย่างเดียว)",
                                            text_color="#888888")

    def _save_warp_macro(self):
        try:
            with open(WARP_MACRO_FILE, "w", encoding="utf-8") as f:
                json.dump(self._warp_macro, f)
        except Exception:
            pass

    def _load_warp_macro(self):
        try:
            with open(WARP_MACRO_FILE, encoding="utf-8") as f:
                self._warp_macro = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self._warp_macro = []
        if hasattr(self, "warp_macro_label"):
            self._refresh_warp_label()

    @staticmethod
    def _macro_listeners(lst):
        """เริ่ม listener อัดทุกปุ่ม/คลิก/เลื่อน ลง list ที่ให้มา — คืน [kl, ml]"""
        t0 = time.time()

        def on_press(key, injected=False):
            if not injected:
                n = pynput_to_name(key)
                if n:
                    lst.append([time.time() - t0, "kd", n])

        def on_release(key, injected=False):
            if not injected:
                n = pynput_to_name(key)
                if n:
                    lst.append([time.time() - t0, "ku", n])

        def on_click(x, y, button, pressed, injected=False):
            if not injected:
                lst.append([time.time() - t0, "mc", x, y, button.name, pressed])

        def on_scroll(x, y, dx, dy, injected=False):
            if not injected:
                lst.append([time.time() - t0, "ms", x, y, dx, dy])

        kl = keyboard.Listener(on_press=on_press, on_release=on_release)
        ml = mouse.Listener(on_click=on_click, on_scroll=on_scroll)
        kl.start(); ml.start()
        return [kl, ml]

    def _toggle_channel_record(self):
        """อัด/หยุดมาโครเปลี่ยนห้อง/แชนแนล (อัดขั้นตอนเปลี่ยนแชนแนลในเกมเอง 1 รอบ)"""
        if self._channel_recording:
            self._channel_recording = False
            for lis in self._channel_rec_listeners:
                lis.stop()
            self._channel_rec_listeners = []
            try:
                with open(CHANNEL_MACRO_FILE, "w", encoding="utf-8") as f:
                    json.dump(self._channel_macro, f)
            except Exception:
                pass
            self.channel_rec_btn.configure(text="🔴 อัดมาโครเปลี่ยนห้อง", fg_color="#444444",
                                           hover_color="#555555")
            self._refresh_channel_label()
            return
        if self.aim_running.is_set():
            return
        self._channel_macro = []
        self._channel_recording = True
        self._channel_rec_listeners = self._macro_listeners(self._channel_macro)
        self.channel_rec_btn.configure(text="⏹ หยุดอัด (กดเปลี่ยนห้อง/แชนแนลในเกมให้ครบ)",
                                       fg_color=ORANGE, hover_color="#c78a2e")
        self._refresh_channel_label()

    def _clear_channel_macro(self):
        self._channel_macro = []
        try:
            with open(CHANNEL_MACRO_FILE, "w", encoding="utf-8") as f:
                json.dump([], f)
        except Exception:
            pass
        self._refresh_channel_label()

    def _refresh_channel_label(self):
        n = len(self._channel_macro)
        if self._channel_recording:
            self.channel_macro_label.configure(text=f"🔴 กำลังอัด... ({n} จังหวะ)",
                                               text_color=ORANGE)
        elif n:
            self.channel_macro_label.configure(text=f"✅ มีมาโครเปลี่ยนห้อง {n} จังหวะ",
                                               text_color=GREEN)
        else:
            self.channel_macro_label.configure(text="ยังไม่มีมาโครเปลี่ยนห้อง",
                                               text_color="#888888")

    def _load_channel_macro(self):
        try:
            with open(CHANNEL_MACRO_FILE, encoding="utf-8") as f:
                self._channel_macro = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self._channel_macro = []
        if hasattr(self, "channel_macro_label"):
            self._refresh_channel_label()

    def _mark_revive_home(self):
        pdot = find_player_dot(grab_bgr(self.aim_region))
        if pdot is None:
            self.revive_home_label.configure(
                text="⚠️ ไม่เห็นวงฟ้าตัวเราบนแผนที่ — เปิดเกม/ซูมแผนที่ให้ใกล้แล้วลองใหม่",
                text_color=ORANGE)
            return
        self._revive_home = pdot
        self.revive_home_label.configure(
            text=f"✅ มาร์คจุดฟาร์มแล้ว ({pdot[0]:.0f},{pdot[1]:.0f})", text_color=GREEN)
        self._save_config()

    def _update_revive_ui(self):
        hk = self._hk("revive")
        suffix = f"  ({hk})" if hk and hk != "ยังไม่ตั้ง" else ""
        if self.revive_running.is_set():
            self.revive_btn.configure(text=f"⏹  หยุดเฝ้าตาย{suffix}",
                                      fg_color=RED, hover_color="#c04545")
        else:
            self.revive_btn.configure(text=f"▶  เริ่มเฝ้าตาย{suffix}",
                                      fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    def _revive_walk_secs_val(self):
        try:
            return max(5, int(self.revive_walk_secs.get()))
        except ValueError:
            return 30

    def _flee_hp_val(self):
        if not self.flee_hp_on.get():
            return 0
        try:
            return min(90, max(5, int(self.flee_hp_pct.get())))
        except ValueError:
            return 30

    def _leash_r_val(self):
        if not self.leash_on.get():
            return 0
        try:
            return max(20, int(self.leash_r.get()))
        except ValueError:
            return 70

    def _farm_max_mins_val(self):
        try:
            return max(0, int(self.farm_max_mins.get()))
        except ValueError:
            return 0

    def _channel_secs_val(self):
        try:
            return max(15, int(self.channel_secs.get()))
        except ValueError:
            return 60

    def _notify(self, msg):
        """ส่งข้อความแจ้งเตือนเข้า Discord (ถ้าตั้ง webhook URL ไว้) — ไม่บล็อกเธรดหลัก"""
        url = self.notify_url.get().strip() if hasattr(self, "notify_url") else ""
        if not url.startswith("http"):
            return

        def send():
            try:
                data = json.dumps({"content": f"🎮 [EasyMacro] {msg}"}).encode("utf-8")
                req = urllib.request.Request(
                    url, data=data, headers={"Content-Type": "application/json",
                                             "User-Agent": "EasyMacro"})
                urllib.request.urlopen(req, timeout=10)
            except Exception:
                pass
        threading.Thread(target=send, daemon=True).start()

    def _enabled_buff_keys(self):
        """ปุ่มบัพที่ติ๊กเปิดในแท็บกดบัพ (ไว้ร่ายใหม่หลังเกิดใหม่)"""
        keys = []
        for row in self.buff_rows:
            if row["enabled"].get():
                k = row["key"].get().strip().lower()
                if k:
                    keys.append(k)
        return keys

    def _set_revive_status(self, text, color):
        self.after(0, lambda: self.revive_status.configure(text=text, text_color=color))

    def toggle_revive(self):
        if self.revive_running.is_set():
            self.revive_running.clear()
            self._update_revive_ui()
            return
        try:
            walk_secs = max(5, int(self.revive_walk_secs.get()))
        except ValueError:
            walk_secs = 30
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        cfg = {"region": list(self.aim_region), "hwnd": wins[0][0] if wins else None,
               "cal": self._aim_cal, "home": self._revive_home, "walk_secs": walk_secs,
               "rebuff": bool(self.rebuff_on.get()),
               "swap_lr": bool(self.walk_swap_lr.get()),
               "swap_ud": bool(self.walk_swap_ud.get())}
        self.revive_running.set()
        threading.Thread(target=self._revive_loop, args=(cfg,), daemon=True).start()
        self._update_revive_ui()

    def _revive_loop(self, cfg):
        """เฝ้าหาปุ่มเกิดใหม่ทุก ~1 วิ — เจอเมื่อไหร่ = ตาย ก็จัดการเกิดใหม่+เดินกลับ

        กันลูปเพี้ยน (เจอจากรุ่นก่อน): ตาย→เกิด→ตายทันทีซ้ำๆ ไม่จบ — ถ้าตายซ้ำถี่
        เกิน 5 ครั้งในนาทีเดียว (เกิดใหม่กลางฝูงแล้วโดนรุมตายทันที) ให้หยุดเตือนคน
        แทนที่จะวนเกิด-ตายเผาเวลาเปล่า (แนวคิด max_attempts จากบอทที่ดี)"""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        death_times = []
        try:
            while self.revive_running.is_set():
                if find_respawn_button(grab_bgr((0, 0, sw, sh))) is not None:
                    now = time.time()
                    death_times[:] = [t for t in death_times if now - t < 60]
                    death_times.append(now)
                    if len(death_times) >= 5:
                        self._set_revive_status(
                            "🛑 ตายซ้ำถี่เกินไป (5 ครั้ง/นาที) — จุดฟาร์มอันตรายไป? หยุดเฝ้าแล้ว", RED)
                        break
                    self._revive_do(cfg)
                elif self._revive_home is None:
                    self._set_revive_status(
                        "👀 เฝ้าอยู่ — ยังไม่มาร์คจุดฟาร์ม (ตายจะเกิดใหม่แต่ไม่เดินกลับ)", ORANGE)
                else:
                    self._set_revive_status("👀 เฝ้าอยู่ — ตัวละครยังไม่ตาย", GREEN)
                self._sleep_unless_stopped(self.revive_running, 1.0)
        except Exception as e:
            self._set_revive_status(f"⚠️ {str(e) or type(e).__name__}", RED)
        self.revive_running.clear()
        self.after(0, self._update_revive_ui)

    def _revive_do(self, cfg, running_ev=None, status_fn=None):
        """จัดการ 1 รอบการตาย: กดเกิดใหม่ → รอฟื้น → (เล่นมาโครวาร์ป) → เดินกลับจุดฟาร์ม

        รับ running_ev/status_fn ได้ ให้ทั้งแท็บเกิดใหม่ (revive_running) และโหมดฟาร์ม
        (aim_running) เรียกใช้ร่วมกัน — ตอนฟาร์มตายจะหยุดฟาร์ม มาทำ flow นี้จนกลับถึงจุด"""
        rev = running_ev or self.revive_running
        st = status_fn or self._set_revive_status
        region = cfg["region"]
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        # 1) กดปุ่มเกิดใหม่จนป๊อปอัพหาย (กดพลาด/โหลดช้าก็กดซ้ำ สูงสุด ~15 วิ)
        for _ in range(15):
            if not rev.is_set():
                return
            btn = find_respawn_button(grab_bgr((0, 0, sw, sh)))
            if btn is None:
                break
            st("☠️ ตายแล้ว — กดเกิดใหม่ในเมือง", ORANGE)
            if cfg["hwnd"]:
                focus_window(cfg["hwnd"])
            self.mouse_ctl.position = (int(btn[0]), int(btn[1]))
            time.sleep(0.2)
            self.mouse_ctl.click(Button.left, 1)
            self._sleep_unless_stopped(rev, 1.0)
        # 2) รอฟื้นจนเห็นแผนที่ย่ออีกครั้ง (สูงสุด ~20 วิ)
        for _ in range(20):
            if not rev.is_set():
                return
            if minimap_visible(grab_bgr(region)):
                break
            st("⏳ กำลังเกิดใหม่ — รอเข้าเกม...", ORANGE)
            self._sleep_unless_stopped(rev, 1.0)
        else:
            return
        time.sleep(1.0)   # เผื่อฉากโหลดนิ่งก่อนเริ่มเดิน
        # ร่ายบัพใหม่ (บัพ/อวตาร/โล่หลุดตอนตาย — ต้องร่ายใหม่ก่อนกลับไปฟาร์ม)
        if cfg.get("rebuff"):
            keys = self._enabled_buff_keys()
            if keys:
                st("🛡 เกิดใหม่แล้ว — ร่ายบัพใหม่", GREEN)
                if cfg["hwnd"]:
                    focus_window(cfg["hwnd"])
                    time.sleep(0.2)
                for k in keys:
                    if not rev.is_set():
                        return
                    self._press_attack_key(k)
                    self._sleep_unless_stopped(rev, 0.6)
        # เล่นมาโครวาร์ปก่อน (ถ้าอัดไว้) — เผื่อเกิดใหม่คนละแมพ ต้องเปิดแผนที่วาร์ปกลับ
        if self._warp_macro:
            st("🌀 เกิดใหม่แล้ว — เล่นมาโครวาร์ปกลับจุดฟาร์ม", GREEN)
            if cfg["hwnd"]:
                focus_window(cfg["hwnd"])
                time.sleep(0.2)
            self._play_events(self._warp_macro, rev.is_set)
            self._sleep_unless_stopped(rev, 1.5)   # รอวาร์ปโหลดเข้าแมพ
            # หลังวาร์ปกรอบแผนที่อาจต้องหาใหม่ (คนละแมพ layout ต่าง)
            if not minimap_visible(grab_bgr(region)):
                self._relocate_map_region()
                region = list(self.aim_region)
        home = self._revive_home
        if home is None:
            st("✅ เกิดใหม่แล้ว (ไม่ได้มาร์คจุดฟาร์ม — ไม่เดินกลับ)", GREEN)
            return
        # 3) เดินกลับจุดฟาร์ม: ไล่ให้ตัวเราเข้าใกล้ home
        # ขอให้เดินออโต้/เฝ้าจุดยืนพักก่อน (ใช้ธงเดียวกัน) กันแย่งปุ่ม WASD
        self.walk_paused.set()
        st("🏃 เกิดใหม่แล้ว — กำลังเดินกลับจุดฟาร์ม", GREEN)
        held = []

        def stop_walk():
            for k in held:
                try:
                    pydirectinput.keyUp(k)
                except Exception:
                    pass
            held.clear()

        t0 = time.time()
        stuck_ref = None
        stuck_t = t0
        try:
            while rev.is_set() and time.time() - t0 < cfg["walk_secs"]:
                pdot = find_player_dot(grab_bgr(region))
                if pdot is None:
                    self._sleep_unless_stopped(rev, 0.2)
                    continue
                ox, oy = home[0] - pdot[0], home[1] - pdot[1]
                dist = (ox * ox + oy * oy) ** 0.5
                if dist <= 8:
                    st("✅ กลับถึงจุดฟาร์มแล้ว — พร้อมฟาร์มต่อ", GREEN)
                    break
                dirs = farm_direction(ox, oy, 3.0)
                if cfg["cal"]:
                    want = walk_keys_from_cal(cfg["cal"], dirs)
                else:
                    want = dirs_to_keys(dirs, cfg["swap_lr"], cfg["swap_ud"])
                for k in list(held):
                    if k not in want:
                        try:
                            pydirectinput.keyUp(k)
                        except Exception:
                            pass
                        held.remove(k)
                for k in want:
                    if k not in held:
                        try:
                            pydirectinput.keyDown(k)
                        except Exception:
                            pass
                        held.append(k)
                st(f"🏃 เดินกลับจุดฟาร์ม... (ห่าง {dist:.0f}px)", GREEN)
                # ติดกำแพง: ตัวเราแทบไม่ขยับ ~1.5 วิ = สะบัดออกแล้วลองใหม่
                if stuck_ref is None or (pdot[0] - stuck_ref[0]) ** 2 \
                        + (pdot[1] - stuck_ref[1]) ** 2 > 9:
                    stuck_ref, stuck_t = pdot, time.time()
                elif time.time() - stuck_t > 1.5:
                    stop_walk()
                    side = random.choice(("a", "d", "w", "s"))
                    pydirectinput.keyDown(side)
                    self._sleep_unless_stopped(rev, 0.5)
                    pydirectinput.keyUp(side)
                    stuck_ref = None
                self._sleep_unless_stopped(rev, 0.12)
        finally:
            stop_walk()
            self.walk_paused.clear()

    # ---- แท็บ 8: ฮีลเลือดอัตโนมัติ ----
    def _build_heal_tab(self, tab):
        box = self._tab_box(tab)

        ctk.CTkLabel(box, text="เฝ้าแถบเลือด(เขียว)/มานา(ฟ้า) มุมซ้ายบนของจอเกม — ต่ำกว่าเกณฑ์ = กดปุ่มให้ทันที\n"
                              "ตั้งได้หลายชุด เช่น เลือด<70% จิบยา / เลือด<40% สกิลฮีล / มานา<30% จิบยามานา",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 8))

        self.heal_rows = []
        defaults = (("hp", "40", "9"), ("hp", "70", ""), ("mp", "30", ""))
        for i, (bar0, pct0, key0) in enumerate(defaults):
            row = ctk.CTkFrame(box)
            row.pack(fill="x", pady=3)
            en = ctk.CTkCheckBox(row, text=f"{i + 1}:", width=34,
                                 checkbox_width=20, checkbox_height=20,
                                 command=self._save_config)
            en.pack(side="left", padx=(10, 2), pady=7)
            bar = ctk.CTkOptionMenu(row, values=["💚 เลือด", "💧 มานา"], width=96,
                                    command=lambda _v: self._save_config())
            bar.set("💧 มานา" if bar0 == "mp" else "💚 เลือด")
            bar.pack(side="left", padx=2)
            ctk.CTkLabel(row, text="ต่ำกว่า").pack(side="left", padx=(4, 4))
            pct = ctk.CTkEntry(row, width=44, justify="center")
            pct.insert(0, pct0)
            pct.pack(side="left")
            ctk.CTkLabel(row, text="% กดปุ่ม").pack(side="left", padx=(4, 4))
            key = ctk.CTkEntry(row, width=56, justify="center")
            key.insert(0, key0)
            key.pack(side="left")
            ctk.CTkLabel(row, text="ทุก").pack(side="left", padx=(8, 4))
            cd = ctk.CTkEntry(row, width=44, justify="center")
            cd.insert(0, "0.5")
            cd.pack(side="left")
            ctk.CTkLabel(row, text="วิ").pack(side="left", padx=(4, 8))
            self.heal_rows.append({"enabled": en, "bar": bar, "pct": pct,
                                   "key": key, "cd": cd})

        self.heal_status = ctk.CTkLabel(box, text="ยังไม่เริ่ม — ติ๊กเลือกชุดที่จะใช้ แล้วกดเริ่ม",
                                        text_color="#888888", justify="left")
        self.heal_status.pack(anchor="w", padx=4, pady=(8, 4))

        self.heal_btn = ctk.CTkButton(box, text="▶  เริ่มเฝ้าหลอดเลือด", height=44,
                                      font=ctk.CTkFont(size=15, weight="bold"),
                                      fg_color=GREEN, hover_color="#268c60",
                                      command=self.toggle_heal)
        self.heal_btn.pack(fill="x", pady=6)

        ctk.CTkLabel(box, text="💡 โหมด 🎯 ส่งปุ่มเข้าเกมโดยตรง (แท็บปุ่มลัด) ใช้กับฮีลได้ — เฝ้าเลือดไป ใช้เครื่องทำอย่างอื่นไป\n"
                              "ตอนเปิดฟาร์มมอน ระบบฟาร์มจะใช้ค่าชุดเดียวกันนี้: เลือดต่ำ = หยุดเดิน/ตี ไปกดฮีลก่อนเสมอ",
                     text_color="#888888", justify="left").pack(anchor="w", padx=4)

    def _heal_row_values(self):
        """อ่านค่าชุดฮีลที่ติ๊กเปิดจาก UI -> [{'bar','pct','key','cd'}] (ข้ามชุดที่กรอกไม่ครบ)"""
        rows = []
        for r in self.heal_rows:
            if not r["enabled"].get():
                continue
            key = r["key"].get().strip().lower()
            if not key:
                continue
            try:
                pct = min(95.0, max(1.0, float(r["pct"].get())))
            except ValueError:
                continue
            try:
                cd = max(0.15, float(r["cd"].get()))
            except ValueError:
                cd = 0.5
            bar = "mp" if "มานา" in r["bar"].get() else "hp"
            rows.append({"bar": bar, "pct": pct, "key": key, "cd": cd})
        return rows

    def _update_heal_ui(self):
        hk = self._hk("heal")
        suffix = f"  ({hk})" if hk and hk != "ยังไม่ตั้ง" else ""
        if self.heal_running.is_set():
            self.heal_btn.configure(text=f"⏹  หยุดเฝ้าหลอดเลือด{suffix}",
                                    fg_color=RED, hover_color="#c04545")
        else:
            self.heal_btn.configure(text=f"▶  เริ่มเฝ้าหลอดเลือด{suffix}",
                                    fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    def toggle_heal(self):
        if self.heal_running.is_set():
            self.heal_running.clear()
            self._update_heal_ui()
            return
        rows = self._heal_row_values()
        if not rows:
            self.heal_status.configure(text="⚠️ ยังไม่ได้ติ๊กเปิดชุดฮีล หรือยังไม่ได้ใส่ปุ่ม",
                                       text_color=ORANGE)
            return
        bg_hwnd = None
        if self.bg_switch.get():
            bg_hwnd = self._bg_target()
            if not bg_hwnd:
                return
        self.heal_running.set()
        threading.Thread(target=self._heal_loop, args=(rows, bg_hwnd), daemon=True).start()
        self._update_heal_ui()

    def _set_heal_status(self, text, color):
        self.after(0, lambda: self.heal_status.configure(text=text, text_color=color))

    def _heal_loop(self, rows, bg_hwnd):
        """เฝ้าแถบเลือด(เขียว)+มานา(ฟ้า): อ่านทุก ~0.15 วิ ต่ำกว่าเกณฑ์ชุดไหนก็กดปุ่มชุดนั้น"""
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        origin = window_origin(wins[0][0]) if wins else (0, 0)
        need = {r["bar"] for r in rows}
        bars = {"hp": None, "mp": None}   # กรอบแถบ HP/MP
        peaks = {"hp": 1, "mp": 1}
        next_find = {"hp": 0.0, "mp": 0.0}
        for r in rows:
            r["next"] = 0.0
        try:
            while self.heal_running.is_set():
                now = time.time()
                pcts = {}
                miss = []
                for kind in need:
                    if bars[kind] is None:
                        if now >= next_find[kind]:
                            bars[kind] = (find_hp_bar(origin) if kind == "hp"
                                          else find_mp_bar(origin))
                            next_find[kind] = now + 5
                        if bars[kind] is None:
                            miss.append("เลือด" if kind == "hp" else "มานา")
                            continue
                    w = (hp_green_width(grab_bgr(bars[kind])) if kind == "hp"
                         else mp_blue_width(grab_bgr(bars[kind])))
                    if w == 0:
                        bars[kind] = None   # แถบหาย — หาใหม่รอบหน้า
                        continue
                    peaks[kind] = max(peaks[kind], w)
                    if peaks[kind] >= 40:
                        pcts[kind] = w / peaks[kind] * 100
                if miss:
                    self._set_heal_status(f"🔍 หาแถบ{'/'.join(miss)}ไม่เจอ — เปิดเกมให้เห็น (ลองใหม่ทุก 5 วิ)", ORANGE)
                    self._sleep_unless_stopped(self.heal_running, 0.3)
                    continue
                pressed = []
                for r in rows:
                    pct = pcts.get(r["bar"])
                    if pct is not None and pct < r["pct"] and now >= r["next"]:
                        try:
                            if bg_hwnd:
                                bg_key_press(bg_hwnd, r["key"])
                            else:
                                pydirectinput.press(r["key"])
                        except Exception:
                            pass
                        r["next"] = now + r["cd"]
                        pressed.append(r["key"].upper())
                info = " ".join(f"{'💚' if k=='hp' else '💧'}{v:.0f}%" for k, v in pcts.items())
                if pressed:
                    self._set_heal_status(f"{info} — กด {' + '.join(pressed)}", ORANGE)
                else:
                    self._set_heal_status(f"👀 เฝ้าอยู่ — {info}", GREEN)
                self._sleep_unless_stopped(self.heal_running, 0.15)
        except Exception as e:
            self._set_heal_status(f"⚠️ {str(e) or type(e).__name__}", RED)
        self.heal_running.clear()
        self.after(0, self._update_heal_ui)

    # ---- แท็บ 9: ตั้งค่าปุ่มลัด ----
    # ==================== แท็บ Data: ข้อมูลเกม SpiritVale ====================
    def _build_data_tab(self, tab):
        self._gd_cat = GAME_CATEGORIES[0]   # หมวดปัจจุบัน (tuple)
        self._gd_rows = []                  # ข้อมูลที่โหลดมา
        self._gd_imgs = {}                  # เก็บ ref รูปกันโดน GC

        top = ctk.CTkFrame(tab, fg_color="transparent")
        top.pack(fill="x", padx=8, pady=(8, 2))
        ctk.CTkLabel(top, text="📚 ข้อมูลเกม SpiritVale",
                     font=ctk.CTkFont(size=16, weight="bold")).pack(side="left")
        ctk.CTkLabel(top, text="ไอเทม สกิล มอนเตอร์ — ครบในโปรแกรม",
                     text_color=GRAY).pack(side="left", padx=8)

        ctrl = ctk.CTkFrame(tab, fg_color="transparent")
        ctrl.pack(fill="x", padx=8, pady=2)
        self._gd_cat_menu = ctk.CTkOptionMenu(
            ctrl, values=[c[1] for c in GAME_CATEGORIES], width=140,
            command=self._gd_pick_category)
        self._gd_cat_menu.pack(side="left")
        self._gd_search = ctk.CTkEntry(ctrl, placeholder_text="🔍 ค้นหาชื่อ...", width=170)
        self._gd_search.pack(side="left", padx=6)
        self._gd_search.bind("<KeyRelease>", lambda e: self._gd_render())
        ctk.CTkButton(ctrl, text="↻", width=34, fg_color="#444444",
                      hover_color="#555555",
                      command=lambda: self._gd_load(force=True)).pack(side="left")

        self._gd_status = ctk.CTkLabel(tab, text="", text_color=GRAY, anchor="w")
        self._gd_status.pack(fill="x", padx=12, pady=(2, 0))

        self._gd_list = ctk.CTkScrollableFrame(tab, fg_color="transparent")
        self._gd_list.pack(fill="both", expand=True, padx=4, pady=(2, 6))

        self._gd_load()   # โหลดหมวดแรก

    def _gd_pick_category(self, name):
        for c in GAME_CATEGORIES:
            if c[1] == name:
                self._gd_cat = c
                break
        self._gd_search.delete(0, tk.END)
        self._gd_load()

    def _gd_load(self, force=False):
        cat, label, path, propkey, kind = self._gd_cat
        for w in self._gd_list.winfo_children():
            w.destroy()
        self._gd_status.configure(text=f"⏳ กำลังโหลด {label}...", text_color=ORANGE)

        def work():
            try:
                rows = fetch_game_category(cat, path, propkey,
                                           max_age=0 if force else 86400)
                err = None
            except Exception as e:
                rows, err = [], (str(e) or type(e).__name__)
            self.after(0, lambda: self._gd_loaded(cat, rows, err))

        threading.Thread(target=work, daemon=True).start()

    def _gd_loaded(self, cat, rows, err):
        if cat != self._gd_cat[0]:
            return   # ผู้ใช้เปลี่ยนหมวดไปแล้ว ทิ้งผลเก่า
        if err and not rows:
            self._gd_status.configure(
                text=f"⚠️ โหลดไม่ได้: {err} (เช็คเน็ต แล้วกด ↻)", text_color=RED)
            return
        self._gd_rows = rows
        self._gd_render()

    def _gd_render(self):
        for w in self._gd_list.winfo_children():
            w.destroy()
        self._gd_imgs.clear()
        cat, label, path, propkey, kind = self._gd_cat
        q = self._gd_search.get().strip().lower()
        rows = self._gd_rows
        if q:
            rows = [r for r in rows if q in self._gd_name(r).lower()]
        total = len(rows)
        LIMIT = 60
        shown = rows[:LIMIT]
        extra = f" — พิมพ์ค้นหาเพื่อดูตัวอื่น" if total > LIMIT else ""
        self._gd_status.configure(
            text=f"{label}: แสดง {len(shown)}/{total} รายการ{extra}", text_color=GRAY)
        for r in shown:
            self._gd_add_row(r, kind)

    @staticmethod
    def _gd_name(r):
        return str(r.get("DisplayName") or r.get("name") or r.get("GameId") or "?")

    def _gd_add_row(self, r, kind):
        row = ctk.CTkFrame(self._gd_list)
        row.pack(fill="x", pady=2, padx=2)
        icon_lbl = ctk.CTkLabel(row, text="", width=44, height=44)
        icon_lbl.pack(side="left", padx=4, pady=4)
        txt = ctk.CTkFrame(row, fg_color="transparent")
        txt.pack(side="left", fill="x", expand=True)
        ctk.CTkLabel(txt, text=self._gd_name(r), anchor="w",
                     font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
        sub = self._gd_subtitle(r)
        if sub:
            ctk.CTkLabel(txt, text=sub, text_color=GRAY, anchor="w",
                         font=ctk.CTkFont(size=11)).pack(anchor="w")
        ctk.CTkButton(row, text="ดู", width=44,
                      command=lambda rr=r: self._gd_detail(rr, kind)).pack(
            side="right", padx=6)
        icon = r.get("icon")
        if icon and kind:
            self._gd_lazy_icon(icon_lbl, icon, kind, size=40)

    def _gd_lazy_icon(self, label, icon, kind, size=40):
        def work():
            fp = fetch_game_icon(icon, kind)
            if not fp:
                return
            try:
                from PIL import Image
                im = Image.open(fp).convert("RGBA")
                cim = ctk.CTkImage(light_image=im, dark_image=im, size=(size, size))
            except Exception:
                return

            def apply():
                try:
                    if label.winfo_exists():
                        self._gd_imgs[id(label)] = cim
                        label.configure(image=cim)
                except Exception:
                    pass
            self.after(0, apply)

        threading.Thread(target=work, daemon=True).start()

    def _gd_subtitle(self, r):
        cat = self._gd_cat[0]
        parts = []
        try:
            if cat == "monsters":
                if r.get("Level") is not None:
                    parts.append(f"เลเวล {r['Level']}")
                if r.get("Element"):
                    parts.append("ธาตุ " + ELEMENT_TH.get(r["Element"], r["Element"]))
                if r.get("IsBoss"):
                    parts.append("👑 บอส")
                elif not r.get("IsHostile"):
                    parts.append("😊 ไม่ก้าวร้าว")
            elif cat == "equipment":
                if r.get("typeName") or r.get("Type"):
                    parts.append(str(r.get("typeName") or r.get("Type")))
                if r.get("Element") and r["Element"] != "None":
                    parts.append("ธาตุ " + ELEMENT_TH.get(r["Element"], r["Element"]))
            elif cat == "skills":
                parts.append("ติดตัว (passive)" if r.get("isPassive") else "ใช้งาน (active)")
                if r.get("MaxLv"):
                    parts.append(f"เลเวลสูงสุด {r['MaxLv']}")
            elif cat in ("cards", "gems"):
                if r.get("IsBoss"):
                    parts.append("👑 บอส")
                if r.get("slot") or r.get("Affix"):
                    parts.append(str(r.get("slot") or r.get("Affix")))
            if not parts and r.get("Description"):
                parts.append(str(r["Description"])[:56])
        except Exception:
            pass
        return "   •   ".join(str(p) for p in parts)

    def _gd_detail(self, r, kind):
        win = ctk.CTkToplevel(self)
        win.title(self._gd_name(r))
        win.geometry("470x540")
        win.attributes("-topmost", True)
        win.lift()
        body = ctk.CTkScrollableFrame(win)
        body.pack(fill="both", expand=True, padx=10, pady=10)
        icon = r.get("icon")
        if icon and kind:
            il = ctk.CTkLabel(body, text="")
            il.pack(pady=(4, 6))
            self._gd_lazy_icon(il, icon, kind, size=96)
        ctk.CTkLabel(body, text=self._gd_name(r),
                     font=ctk.CTkFont(size=18, weight="bold"),
                     wraplength=420).pack()
        if r.get("Description"):
            ctk.CTkLabel(body, text=str(r["Description"]), wraplength=410,
                         text_color="#cfcfcf", justify="left").pack(pady=(4, 8))
        for th, val in self._gd_detail_fields(r):
            rf = ctk.CTkFrame(body, fg_color="transparent")
            rf.pack(fill="x", pady=1)
            ctk.CTkLabel(rf, text=th, text_color=GRAY, width=100, anchor="nw",
                         justify="left").pack(side="left", anchor="n")
            ctk.CTkLabel(rf, text=val, anchor="w", justify="left",
                         wraplength=310).pack(side="left", fill="x", expand=True)

    def _gd_detail_fields(self, r):
        """คืน list ของ (ป้ายไทย, ค่า) ที่อ่านง่ายสำหรับหน้ารายละเอียด"""
        cat = self._gd_cat[0]
        out = []

        def add(label, val):
            if val not in (None, "", [], {}):
                out.append((label, str(val)))

        try:
            if cat == "monsters":
                add("เลเวล", r.get("Level"))
                el = r.get("Element")
                add("ธาตุ", ELEMENT_TH.get(el, el) if el else None)
                add("ประเภท", "👑 บอส" if r.get("IsBoss") else
                    ("ก้าวร้าว (โจมตีก่อน)" if r.get("IsHostile") else "ไม่ก้าวร้าว"))
                sk = r.get("skillList") or []
                names = [s.get("DisplayName") or s.get("Id") for s in sk if isinstance(s, dict)]
                add("สกิล", ", ".join(str(n) for n in names if n) if names else None)
                drops = self._gd_drop_names(r.get("drops"))
                add("ดรอปไอเทม", drops)
            elif cat == "equipment":
                add("ประเภท", r.get("typeName") or r.get("Type"))
                el = r.get("Element")
                add("ธาตุ", ELEMENT_TH.get(el, el) if el and el != "None" else None)
                add("ค่าพลังหลัก", self._gd_stat_lines(r.get("statsPrimary")))
                add("ค่าพลังรอง", self._gd_stat_lines(r.get("statsSecondary")))
                if r.get("Slots"):
                    add("ช่องเจ็ม", r.get("Slots"))
                if r.get("Set"):
                    add("เซ็ต", r.get("Set"))
                add("ดรอปจาก", self._gd_drop_names(r.get("drops")))
            elif cat == "skills":
                add("ชนิด", "ติดตัว (passive)" if r.get("isPassive") else "ใช้งาน (active)")
                add("เลเวลสูงสุด", r.get("MaxLv"))
                el = r.get("Element")
                add("ธาตุ", ELEMENT_TH.get(el, el) if el else None)
                reqs = r.get("Requirements") or []
                if reqs:
                    add("เงื่อนไข", ", ".join(str(x) for x in reqs))
            elif cat in ("cards", "gems"):
                add("ช่อง", r.get("slot") or r.get("Affix"))
                add("จากบอส", "ใช่" if r.get("IsBoss") else None)
                st = r.get("statsTexts") or r.get("stats")
                if isinstance(st, list) and st:
                    add("ค่าพลัง", "\n".join(str(x) for x in st))
                add("ดรอปจาก", self._gd_drop_names(r.get("drops")))
            elif cat == "materials":
                add("ดรอปจาก", self._gd_drop_names(r.get("drops")))
            elif cat == "consumables":
                add("ประเภท", r.get("Type"))
                add("ใช้ซ้ำได้", "ใช่" if r.get("Reusable") else None)
                add("ค่า", r.get("Value"))
                add("ดรอปจาก", self._gd_drop_names(r.get("drops")))
            elif cat == "artifacts":
                sp = r.get("statsPerPiece") or r.get("statsFullSet")
                if isinstance(sp, list) and sp:
                    add("ค่าพลัง", "\n".join(str(x) for x in sp))
                add("แผนที่", ", ".join(str(x) for x in (r.get("maps") or [])) or None)
                add("ดรอปจาก", self._gd_drop_names(r.get("drops")))
        except Exception:
            pass
        return out

    @staticmethod
    def _gd_stat_lines(stats):
        """แปลง list ค่าพลัง (statsPrimary/Secondary) เป็นข้อความอ่านง่าย"""
        if not isinstance(stats, list) or not stats:
            return None
        lines = []
        for s in stats:
            if isinstance(s, dict):
                t = s.get("text") or s.get("label") or s.get("Name")
                if t:
                    lines.append(str(t))
            elif s:
                lines.append(str(s))
        return "\n".join(lines) if lines else None

    @staticmethod
    def _gd_drop_names(drops, limit=12):
        """ดึงชื่อจากลิสต์ดรอป (โครงสร้างต่างกันไปแต่ละหมวด) — คืนข้อความสั้นๆ"""
        if not isinstance(drops, list) or not drops:
            return None
        names = []
        for d in drops:
            if isinstance(d, dict):
                n = (d.get("DisplayName") or d.get("name") or d.get("GameId")
                     or d.get("monster") or d.get("Slug"))
                if isinstance(n, dict):
                    n = n.get("DisplayName") or n.get("name")
                if n:
                    names.append(str(n))
            elif d:
                names.append(str(d))
        names = names[:limit]
        return ", ".join(names) if names else None

    def _build_hotkey_tab(self, tab):
        box = self._tab_box(tab)

        head = ctk.CTkFrame(box, fg_color="transparent")
        head.pack(fill="x", pady=(4, 10))
        ctk.CTkLabel(head, text="ตั้งปุ่มลัดเปิด/ปิดแต่ละฟังก์ชันเองได้ — กดปุ่มด้านขวาแล้วกดปุ่มที่ต้องการ\n"
                               "ใช้ได้ทั้งคีย์บอร์ด (รวม Numpad, Media, F13-F24) และเม้าส์ (กลาง, X1, X2, เอียง/หมุนล้อ)",
                     text_color="#aaaaaa", justify="left").pack(side="left", anchor="w")
        ctk.CTkButton(head, text="🖱️ ทดสอบปุ่มเม้าส์", width=140,
                      fg_color="#444444", hover_color="#555555",
                      command=self._open_input_tester).pack(side="right", padx=4)

        self.hotkey_btns = {}
        for action, label in HOTKEY_ACTIONS:
            row = ctk.CTkFrame(box)
            row.pack(fill="x", pady=4)
            ctk.CTkLabel(row, text=label, font=ctk.CTkFont(size=14),
                         width=150, anchor="w").pack(side="left", padx=(14, 8), pady=8)
            btn = ctk.CTkButton(row, text="", width=190,
                                fg_color="#444444", hover_color="#555555",
                                command=lambda a=action: self._begin_capture(a))
            btn.pack(side="left", padx=4)
            self.hotkey_btns[action] = btn

        # ---- ปุ่มรวม: เลือกฟังก์ชันที่จะเริ่ม/หยุดพร้อมกันด้วยปุ่มเดียว ----
        combo_row = ctk.CTkFrame(box)
        combo_row.pack(fill="x", pady=(6, 2))
        ctk.CTkLabel(combo_row, text="🎛 ปุ่มรวมสั่งงาน:", font=ctk.CTkFont(size=13)
                     ).pack(side="left", padx=(14, 8), pady=6)
        self.combo_checks = {}
        for action, label in COMBO_CHOICES:
            cb = ctk.CTkCheckBox(combo_row, text=label, width=20,
                                 checkbox_width=18, checkbox_height=18,
                                 font=ctk.CTkFont(size=12),
                                 command=self._save_config)
            cb.pack(side="left", padx=3)
            self.combo_checks[action] = cb
        ctk.CTkLabel(box, text="ติ๊กเลือกแล้วตั้งปุ่มที่แถว 🎛 ปุ่มรวม — กดครั้งแรกเริ่มทุกฟังก์ชันที่เลือกพร้อมกัน กดซ้ำหยุดทั้งชุด",
                     text_color="#888888").pack(anchor="w", padx=14)

        self.hotkey_hint = ctk.CTkLabel(box, text="", text_color="#888888", justify="left")
        self.hotkey_hint.pack(anchor="w", padx=4, pady=(8, 0))

        ctk.CTkButton(box, text="↩️ คืนค่าเริ่มต้น (F6–F12)", height=36,
                      fg_color="#444444", hover_color="#555555",
                      command=self._reset_hotkeys).pack(fill="x", pady=(14, 6))

        # ---- ส่วนอัพเดทออนไลน์ (ล่างสุดของแท็บ) ----
        upd = ctk.CTkFrame(box)
        upd.pack(side="bottom", fill="x", pady=(8, 2))
        ctk.CTkLabel(upd, text=f"🔄 เวอร์ชัน v{APP_VERSION}",
                     font=ctk.CTkFont(size=13)).pack(side="left", padx=(12, 8), pady=8)
        self.update_status = ctk.CTkLabel(upd, text="", text_color="#888888")
        self.update_status.pack(side="left", padx=4)
        self.update_btn = ctk.CTkButton(upd, text="ตรวจสอบอัพเดท", width=130,
                                        fg_color="#444444", hover_color="#555555",
                                        command=self._check_update_clicked)
        self.update_btn.pack(side="right", padx=10, pady=6)
        # เครดิตผู้พัฒนา (นามปากกา)
        ctk.CTkLabel(box, text=f"✍️ {DEV_CREDIT}", font=ctk.CTkFont(size=11),
                     text_color="#888888").pack(side="bottom", pady=(6, 2))
        # 🎲 ปุ่มมุกวันนี้ — ฟีเจอร์ขำๆ ไว้เช็คว่าอัพเดทเวอร์ชันใหม่ลงจริง
        ctk.CTkButton(upd, text="🎲 มุกวันนี้", width=90,
                      fg_color="#3a6ea5", hover_color="#4a7eb5",
                      command=self._tell_joke).pack(side="right", padx=2, pady=6)
        # 🔮 ดวงฟาร์มวันนี้ — สุ่มดวง+คำทำนายฮาๆ (ไร้สาระแต่ม่วน)
        ctk.CTkButton(upd, text="🔮 ดวงวันนี้", width=90,
                      fg_color="#7a4ea5", hover_color="#8a5eb5",
                      command=self._farm_fortune).pack(side="right", padx=2, pady=6)

        # ---- โหมดส่งปุ่มเข้าเกมโดยตรง (อยู่เหนือแถวอัพเดท) ----
        bgf = ctk.CTkFrame(box)
        bgf.pack(side="bottom", fill="x", pady=(8, 2))
        row_a = ctk.CTkFrame(bgf, fg_color="transparent")
        row_a.pack(fill="x", padx=8, pady=(6, 0))
        self.bg_switch = ctk.CTkSwitch(
            row_a, text="🎯 ส่งปุ่มเข้าเกมโดยตรง — กดรัว/บัพ/คลิก ลงเกมอย่างเดียว ใช้เครื่องทำอย่างอื่นได้",
            font=ctk.CTkFont(size=13), command=self._save_config)
        self.bg_switch.pack(side="left", padx=4)
        row_b = ctk.CTkFrame(bgf, fg_color="transparent")
        row_b.pack(fill="x", padx=8, pady=(2, 6))
        ctk.CTkLabel(row_b, text="ชื่อหน้าต่างเกม:", font=ctk.CTkFont(size=13)).pack(side="left", padx=(4, 6))
        self.bg_title = ctk.CTkEntry(row_b, width=160, justify="center")
        self.bg_title.insert(0, "SpiritVale")
        self.bg_title.pack(side="left")
        ctk.CTkButton(row_b, text="🔍 ค้นหา", width=80,
                      fg_color="#444444", hover_color="#555555",
                      command=self._bg_find_clicked).pack(side="left", padx=6)
        self.bg_result = ctk.CTkLabel(row_b, text="", text_color="#888888", anchor="w")
        self.bg_result.pack(side="left", fill="x", expand=True, padx=4)

    def _hk(self, action):
        """ชื่อปุ่มลัดของ action สำหรับแสดงใน UI"""
        return hotkey_display(self.hotkeys.get(action))

    def _hotkey_hint_default(self):
        return ("คลิกปุ่มที่ต้องการเปลี่ยน แล้วกดปุ่มคีย์บอร์ดหรือคลิกปุ่มเม้าส์ที่จะใช้\n"
                "Esc = ยกเลิกการตั้ง  |  ใช้คลิกซ้าย/ขวาเป็นปุ่มลัดไม่ได้ (จะชนกับการเล่นเกม)")

    def _open_input_tester(self):
        """หน้าต่างทดสอบ: กดปุ่มเม้าส์/คีย์บอร์ดแล้วดูว่าโปรแกรมมองเห็นเป็นปุ่มอะไร

        ไว้ไล่เช็คเม้าส์ที่มีปุ่มพิเศษหลายปุ่ม — ปุ่มไหนขึ้นชื่อ = ผูกปุ่มลัดได้เลย
        ปุ่มไหนเงียบ = Windows มองไม่เห็น ต้องให้โปรแกรมของเม้าส์แปลงเป็น F13-F24 ก่อน"""
        if self._capturing:
            return
        win = ctk.CTkToplevel(self)
        win.title("🖱️ ทดสอบปุ่มเม้าส์/คีย์บอร์ด")
        win.geometry("560x400")
        win.attributes("-topmost", True)
        self._capturing = "tester"   # พักปุ่มลัดจริงชั่วคราว กันเผลอสั่งงานระหว่างทดสอบ
        ctk.CTkLabel(win, text="กดปุ่มเม้าส์ทีละปุ่ม (ไล่ให้ครบทุกปุ่ม) หรือปุ่มคีย์บอร์ด — ชื่อที่ขึ้น = ใช้ตั้งปุ่มลัดได้\n"
                              "ปุ่มไหนกดแล้วไม่ขึ้นอะไรเลย = Windows มองไม่เห็น ให้เปิดโปรแกรมของเม้าส์\n"
                              "(Logitech G HUB / Razer Synapse / อื่นๆ) ตั้งปุ่มนั้นให้ยิงเป็น F13-F24 แล้วมาทดสอบใหม่",
                     justify="left", text_color="#aaaaaa").pack(anchor="w", padx=12, pady=(10, 4))
        logbox = ctk.CTkTextbox(win, font=ctk.CTkFont(size=14))
        logbox.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        logbox.configure(state="disabled")

        def log(line):
            def _do():
                try:
                    logbox.configure(state="normal")
                    logbox.insert("1.0", line + "\n")   # ล่าสุดอยู่บนสุด
                    logbox.configure(state="disabled")
                except Exception:
                    pass
            self.after(0, _do)

        def on_press(key, injected=False):
            if injected:
                return
            hid = key_to_id(key)
            if hid:
                log(f"⌨️ {hotkey_display(hid)}")

        def on_click(x, y, button, pressed, injected=False):
            if injected or not pressed:
                return
            note = "  ← ปุ่มนี้ตั้งเป็นปุ่มลัดไม่ได้" if button in (Button.left, Button.right) else "  ✓ ใช้ได้"
            log(f"🖱️ {hotkey_display(button_to_id(button))}{note}")

        def on_scroll(x, y, dx, dy, injected=False):
            if injected:
                return
            hid = scroll_to_id(dx, dy)
            if hid:
                log(f"🖱️ {hotkey_display(hid)}  ✓ ใช้ได้")

        kl = keyboard.Listener(on_press=on_press)
        ml = mouse.Listener(on_click=on_click, on_scroll=on_scroll)
        kl.start()
        ml.start()

        def on_close():
            kl.stop()
            ml.stop()
            self._capturing = None
            win.destroy()
        win.protocol("WM_DELETE_WINDOW", on_close)

    def _begin_capture(self, action):
        if self._capturing:
            return
        self._capturing = action
        self.hotkey_btns[action].configure(text="⌨️ กดปุ่มเลย...", fg_color=ORANGE,
                                           hover_color="#c78a2e")
        self.hotkey_hint.configure(
            text="👉 กดปุ่มคีย์บอร์ด / คลิกปุ่มเม้าส์ (กลาง, X1, X2) / เอียง-หมุนล้อเม้าส์ ที่ต้องการ  |  Esc = ยกเลิก",
            text_color=ORANGE)

        def on_press(key, injected=False):
            if injected:
                return
            if key == Key.esc:
                self.after(0, self._finish_capture, None)
                return False
            hid = key_to_id(key)
            if hid:
                self.after(0, self._finish_capture, hid)
                return False

        def on_click(x, y, button, pressed, injected=False):
            if injected or not pressed:
                return
            if button in (Button.left, Button.right):
                self.after(0, lambda: self.hotkey_hint.configure(
                    text="⚠️ ใช้คลิกซ้าย/ขวาไม่ได้ — ลองปุ่มกลาง ปุ่มข้าง X1/X2 หรือปุ่มคีย์บอร์ด",
                    text_color=ORANGE))
                return
            self.after(0, self._finish_capture, button_to_id(button))
            return False

        def on_scroll(x, y, dx, dy, injected=False):
            if injected:
                return
            hid = scroll_to_id(dx, dy)
            if hid:
                self.after(0, self._finish_capture, hid)
                return False

        kl = keyboard.Listener(on_press=on_press)
        ml = mouse.Listener(on_click=on_click, on_scroll=on_scroll)
        kl.start(); ml.start()
        self._capture_listeners = [kl, ml]

    def _finish_capture(self, hid):
        for lis in self._capture_listeners:
            lis.stop()
        self._capture_listeners = []
        action, self._capturing = self._capturing, None
        if action is None:
            return
        swapped = None
        if hid:
            # ถ้าปุ่มนี้ถูกใช้กับฟังก์ชันอื่นอยู่ ให้สลับปุ่มกัน จะได้ไม่ซ้ำ
            for other, oid in self.hotkeys.items():
                if oid == hid and other != action:
                    self.hotkeys[other] = self.hotkeys[action]
                    swapped = other
            self.hotkeys[action] = hid
            self._save_config()
        self._refresh_hotkey_ui()
        if swapped:
            labels = dict(HOTKEY_ACTIONS)
            self.hotkey_hint.configure(
                text=f"🔁 ปุ่มนี้เคยใช้กับ {labels[swapped]} อยู่ เลยสลับปุ่มให้ทั้งสองฟังก์ชัน",
                text_color=ORANGE)

    def _reset_hotkeys(self):
        if self._capturing:
            return
        self.hotkeys = dict(DEFAULT_HOTKEYS)
        self._save_config()
        self._refresh_hotkey_ui()

    def _refresh_hotkey_ui(self):
        """อัปเดตข้อความปุ่ม/แถบล่างทุกจุดให้ตรงกับปุ่มลัดที่ตั้งไว้"""
        for action, _ in HOTKEY_ACTIONS:
            self.hotkey_btns[action].configure(text=self._hk(action),
                                               fg_color="#444444", hover_color="#555555")
        self.hotkey_hint.configure(text=self._hotkey_hint_default(), text_color="#888888")
        self._update_clicker_ui()
        self._update_spammer_ui()
        self._update_buff_ui()
        self._update_walk_ui()
        self._update_anchor_ui()
        self._update_aim_ui()
        self._update_point_ui()
        self._update_revive_ui()
        self._update_heal_ui()
        self._update_play_ui()
        self._update_record_btn()
        labels = {"clicker": "ออโต้คลิก", "spammer": "กดปุ่มรัว", "record": "อัดมาโคร",
                  "play": "เล่นมาโคร", "buff": "กดบัพ", "walk": "เดินออโต้",
                  "anchor": "จุดยืน", "aim": "ฟาร์มมอน", "point": "เล็งมอน",
                  "revive": "ตายเกิดใหม่", "heal": "ฮีลเลือด", "combo": "ปุ่มรวม"}
        # แถบล่างโชว์เฉพาะปุ่มที่ตั้งไว้แล้ว (ปุ่มรวมยังไม่ตั้งก็ไม่ต้องโชว์)
        self.footer_label.configure(text="ปุ่มลัด:  " + "  |  ".join(
            f"{self._hk(a)} {labels[a]}" for a, _ in HOTKEY_ACTIONS if self.hotkeys.get(a)))

    # ----------------------------------------------------------- สถานะ ----
    def _set_status(self, text, color):
        self.status_label.configure(text=f"●  {text}", text_color=color)

    def _active_functions(self):
        """รายชื่อฟังก์ชันที่กำลังทำงานอยู่ตอนนี้ (เรียงตามความสำคัญ)"""
        checks = [("เล่นมาโคร", self.macro_playing),
                  ("ออโต้คลิก", self.clicker_running),
                  ("กดปุ่มรัว", self.spammer_running),
                  ("กดบัพ", self.buff_running),
                  ("เดินออโต้", self.walk_running),
                  ("เฝ้าจุดยืน", self.anchor_running),
                  ("ฟาร์มมอน", self.aim_running),
                  ("เล็งมอน", self.point_running),
                  ("ตายเกิดใหม่", self.revive_running),
                  ("ฮีลเลือด", self.heal_running)]
        return [name for name, ev in checks if ev.is_set()]

    def _refresh_status(self):
        active = self._active_functions()
        if self.recording:
            self._set_status(f"กำลังบันทึกมาโคร... (กด {self._hk('record')} เพื่อหยุด)", RED)
        elif active:
            # แสดงครบทุกฟังก์ชันที่ทำงานพร้อมกัน เช่น "ทำงานอยู่: ออโต้คลิก + กดบัพ"
            self._set_status("ทำงานอยู่: " + " + ".join(active), GREEN)
        else:
            self._set_status("พร้อมใช้งาน", GRAY)
        self._refresh_mini()

    # ------------------------------------------------------ ออโต้คลิก ----
    def _on_click_mode(self, value):
        self.pick_pos_btn.configure(state="normal" if value == "จุดที่กำหนด" else "disabled")

    def _pick_position(self):
        def countdown(n):
            if n > 0:
                self.pos_label.configure(text=f"เอาเม้าส์ไปชี้จุดที่ต้องการ... {n}")
                self.after(1000, countdown, n - 1)
            else:
                self.click_pos = tuple(self.mouse_ctl.position)
                self.pos_label.configure(text=f"✅ เลือกจุดแล้ว: X={self.click_pos[0]}, Y={self.click_pos[1]}")
        countdown(3)

    def toggle_clicker(self):
        if self.clicker_running.is_set():
            self.clicker_running.clear()
        else:
            try:
                interval = max(10, int(self.click_interval.get())) / 1000.0
            except ValueError:
                self.pos_label.configure(text="⚠️ กรุณาใส่ตัวเลขมิลลิวินาทีให้ถูกต้อง")
                return
            button = Button.left if self.click_button.get() == "ซ้าย" else Button.right
            fixed = self.click_pos if self.click_mode.get() == "จุดที่กำหนด" else None
            if self.click_mode.get() == "จุดที่กำหนด" and fixed is None:
                self.pos_label.configure(text="⚠️ ยังไม่ได้เลือกจุด — กดปุ่ม 'เลือกจุด' ก่อน")
                return
            bg_hwnd = None
            if self.bg_switch.get():
                if fixed is None:
                    self.pos_label.configure(
                        text="⚠️ โหมดส่งเข้าเกมโดยตรงต้องใช้ 'จุดที่กำหนด' — เลือกจุดในเกมก่อน")
                    return
                bg_hwnd = self._bg_target()
                if not bg_hwnd:
                    return
            self.clicker_running.set()
            threading.Thread(target=self._clicker_loop,
                             args=(interval, button, fixed, bg_hwnd), daemon=True).start()
        self._update_clicker_ui()

    @staticmethod
    def _sleep_unless_stopped(flag, seconds):
        """หลับเป็นช่วงสั้นๆ — พอถูกสั่งหยุดจะตื่นทันที ไม่ต้องรอจนครบเวลา"""
        deadline = time.time() + seconds
        while flag.is_set():
            remain = deadline - time.time()
            if remain <= 0:
                return
            time.sleep(min(remain, 0.05))

    def _clicker_loop(self, interval, button, fixed, bg_hwnd=None):
        while self.clicker_running.is_set():
            if bg_hwnd:
                if not _user32.IsWindow(bg_hwnd):
                    break   # หน้าต่างเกมถูกปิดไปแล้ว — หยุดเอง
                bg_click(bg_hwnd, fixed[0], fixed[1],
                         "left" if button == Button.left else "right")
            else:
                if fixed:
                    self.mouse_ctl.position = fixed
                self.mouse_ctl.click(button)
            self._sleep_unless_stopped(self.clicker_running, interval)
        self.clicker_running.clear()
        self.after(0, self._update_clicker_ui)

    def _update_clicker_ui(self):
        hk = self._hk("clicker")
        if self.clicker_running.is_set():
            self.clicker_btn.configure(text=f"⏹  หยุดออโต้คลิก  ({hk})", fg_color=RED, hover_color="#c04545")
        else:
            self.clicker_btn.configure(text=f"▶  เริ่มออโต้คลิก  ({hk})", fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    # ------------------------------------------------------ กดปุ่มรัว ----
    def toggle_spammer(self):
        if self.spammer_running.is_set():
            self.spammer_running.clear()
        else:
            keys = [k.strip().lower() for k in self.spam_keys.get().split(",") if k.strip()]
            if not keys:
                return
            try:
                interval = max(20, int(self.spam_interval.get())) / 1000.0
            except ValueError:
                return
            bg_hwnd = None
            if self.bg_switch.get():
                bg_hwnd = self._bg_target()
                if not bg_hwnd:
                    return
            self.spammer_running.set()
            threading.Thread(target=self._spammer_loop,
                             args=(keys, interval, bg_hwnd), daemon=True).start()
        self._update_spammer_ui()

    def _spammer_loop(self, keys, interval, bg_hwnd=None):
        i = 0
        while self.spammer_running.is_set():
            try:
                if bg_hwnd:
                    if not _user32.IsWindow(bg_hwnd):
                        break   # หน้าต่างเกมถูกปิดไปแล้ว — หยุดเอง
                    bg_key_press(bg_hwnd, keys[i % len(keys)])
                else:
                    pydirectinput.press(keys[i % len(keys)])
            except Exception:
                pass  # ปุ่มที่พิมพ์มาไม่รู้จัก — ข้ามไป
            i += 1
            self._sleep_unless_stopped(self.spammer_running, interval)
        self.spammer_running.clear()
        self.after(0, self._update_spammer_ui)

    def _update_spammer_ui(self):
        hk = self._hk("spammer")
        if self.spammer_running.is_set():
            self.spammer_btn.configure(text=f"⏹  หยุดกดปุ่มรัว  ({hk})", fg_color=RED, hover_color="#c04545")
        else:
            self.spammer_btn.configure(text=f"▶  เริ่มกดปุ่มรัว  ({hk})", fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    # -------------------------------------------------- บันทึกมาโคร ----
    def toggle_record(self):
        if self.recording:
            self._stop_record()
        else:
            self._start_record()

    def _start_record(self):
        if self.macro_playing.is_set():
            return
        self.recording = True
        self.macro_events = []
        self._record_start = time.time()
        rec_moves = bool(self.record_moves.get())

        def t():
            return round(time.time() - self._record_start, 4)

        bound = set(self.hotkeys.values())   # ปุ่มลัดที่ตั้งไว้ — ไม่อัดลงมาโคร

        def on_press(key):
            if key_to_id(key) in bound:
                return
            name = pynput_to_name(key)
            if name:
                self.macro_events.append([t(), "kd", name])

        def on_release(key):
            if key_to_id(key) in bound:
                return
            name = pynput_to_name(key)
            if name:
                self.macro_events.append([t(), "ku", name])

        def on_click(x, y, button, pressed):
            if button_to_id(button) in bound:
                return
            self.macro_events.append([t(), "mc", x, y, button.name, pressed])

        def on_scroll(x, y, dx, dy):
            self.macro_events.append([t(), "ms", x, y, dx, dy])

        def on_move(x, y):
            if rec_moves:
                self.macro_events.append([t(), "mm", x, y])

        kl = keyboard.Listener(on_press=on_press, on_release=on_release)
        ml = mouse.Listener(on_click=on_click, on_scroll=on_scroll, on_move=on_move)
        kl.start(); ml.start()
        self._rec_listeners = [kl, ml]

        self._update_record_btn()
        self.macro_info.configure(text="🔴 กำลังบันทึก... ไปกดปุ่ม/คลิกในเกมได้เลย")
        self._refresh_status()

    def _stop_record(self):
        self.recording = False
        for lis in self._rec_listeners:
            lis.stop()
        self._rec_listeners = []
        self._save_macro_file()
        self._update_record_btn()
        dur = self.macro_events[-1][0] if self.macro_events else 0
        self.macro_info.configure(
            text=f"✅ บันทึกแล้ว {len(self.macro_events)} เหตุการณ์  ยาว {dur:.1f} วินาที")
        self._refresh_status()

    # ---------------------------------------------------- เล่นมาโคร ----
    def _stop_all_actions(self):
        """หยุดทุกการทำงานพร้อมกันทันที: ออโต้คลิก กดปุ่มรัว กดบัพ เล่นมาโคร และการอัด"""
        self.clicker_running.clear()
        self.spammer_running.clear()
        self.buff_running.clear()
        self.walk_running.clear()
        self.anchor_running.clear()
        self.aim_running.clear()
        self.point_running.clear()
        self.revive_running.clear()
        self.heal_running.clear()
        self.walk_paused.clear()
        self.macro_playing.clear()
        if self.recording:
            self._stop_record()
        self._update_clicker_ui()
        self._update_spammer_ui()
        self._update_buff_ui()
        self._update_walk_ui()
        self._update_anchor_ui()
        self._update_aim_ui()
        self._update_point_ui()
        self._update_revive_ui()
        self._update_heal_ui()
        self._update_play_ui()

    def toggle_play(self):
        if self.macro_playing.is_set():
            # กดหยุดเล่นมาโคร = ปุ่มหยุดฉุกเฉิน หยุดทุกอย่างที่กำลังทำงานทันที
            self._stop_all_actions()
        else:
            if self.recording or not self.macro_events:
                self.macro_info.configure(
                    text=f"⚠️ ยังไม่มีมาโคร — กด {self._hk('record')} เพื่อบันทึกก่อน")
                return
            try:
                loops = max(0, int(self.macro_loops.get()))
            except ValueError:
                loops = 1
            # เพิ่มเลขรุ่นทุกครั้งที่เริ่มเล่น — เธรดเก่าที่ยังค้างอยู่จะเห็นเลขไม่ตรงแล้วจบตัวเองทันที
            self._play_gen += 1
            self.macro_playing.set()
            threading.Thread(target=self._play_loop,
                             args=(loops, self._play_gen), daemon=True).start()
        self._update_play_ui()

    def _play_loop(self, loops, gen):
        rounds = 0
        btn_map = {"left": Button.left, "right": Button.right, "middle": Button.middle}
        keys_down = set()    # ปุ่มที่กดค้างอยู่ — ต้องปล่อยให้หมดตอนหยุด จะได้ไม่ค้างในเกม
        btns_down = set()

        def active():
            return self.macro_playing.is_set() and gen == self._play_gen

        while active() and (loops == 0 or rounds < loops):
            last_t = 0.0
            for ev in self.macro_events:
                # รอแบบแบ่งช่วงสั้นๆ กดหยุดเมื่อไหร่ก็หยุดได้ทันที ไม่ต้องรอจนครบเวลา
                deadline = time.time() + (ev[0] - last_t)
                while active():
                    remain = deadline - time.time()
                    if remain <= 0:
                        break
                    time.sleep(min(remain, 0.05))
                if not active():
                    break
                last_t = ev[0]
                kind = ev[1]
                try:
                    if kind == "kd":
                        pydirectinput.keyDown(ev[2])
                        keys_down.add(ev[2])
                    elif kind == "ku":
                        pydirectinput.keyUp(ev[2])
                        keys_down.discard(ev[2])
                    elif kind == "mc":
                        _, _, x, y, bname, pressed = ev
                        self.mouse_ctl.position = (x, y)
                        b = btn_map.get(bname, Button.left)
                        if pressed:
                            self.mouse_ctl.press(b)
                            btns_down.add(b)
                        else:
                            self.mouse_ctl.release(b)
                            btns_down.discard(b)
                    elif kind == "ms":
                        self.mouse_ctl.position = (ev[2], ev[3])
                        self.mouse_ctl.scroll(ev[4], ev[5])
                    elif kind == "mm":
                        self.mouse_ctl.position = (ev[2], ev[3])
                except Exception:
                    pass
            else:
                rounds += 1
                continue
            break   # ออกจาก for ด้วย break = ถูกสั่งหยุด

        # ปล่อยปุ่ม/เม้าส์ที่ยังกดค้างอยู่ทั้งหมดก่อนจบ
        for k in keys_down:
            try:
                pydirectinput.keyUp(k)
            except Exception:
                pass
        for b in btns_down:
            try:
                self.mouse_ctl.release(b)
            except Exception:
                pass
        if gen == self._play_gen:
            self.macro_playing.clear()
        self.after(0, self._update_play_ui)

    def _update_play_ui(self):
        hk = self._hk("play")
        if self.macro_playing.is_set():
            self.play_btn.configure(text=f"⏹  หยุดเล่น  ({hk})", fg_color=RED, hover_color="#c04545")
        else:
            self.play_btn.configure(text=f"▶  เล่นมาโคร  ({hk})", fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    def _update_record_btn(self):
        hk = self._hk("record")
        if self.recording:
            self.record_btn.configure(text=f"⏹  หยุดบันทึก  ({hk})", fg_color=ORANGE, hover_color="#c78a2e")
        else:
            self.record_btn.configure(text=f"⏺  เริ่มบันทึก  ({hk})", fg_color=RED, hover_color="#c04545")

    # -------------------------------------- ส่งปุ่มเข้าเกมโดยตรง ----
    def _bg_find_clicked(self):
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        if wins:
            extra = f"  (+อีก {len(wins) - 1})" if len(wins) > 1 else ""
            self.bg_result.configure(text=f"✅ เจอ: {wins[0][1][:40]}{extra}", text_color=GREEN)
        else:
            self.bg_result.configure(text="⚠️ ไม่เจอหน้าต่างชื่อนี้ — เปิดเกมก่อน แล้วเช็คชื่อบนหัวหน้าต่าง",
                                     text_color=ORANGE)

    def _bg_target(self):
        """คืน hwnd ของหน้าต่างเกม ถ้าเปิดโหมดส่งตรงอยู่ (None = โหมดปกติ/หาไม่เจอ)"""
        if not self.bg_switch.get():
            return None
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        if not wins:
            self.bg_result.configure(text="⚠️ ไม่เจอหน้าต่างเกม — จะไม่เริ่มทำงาน (กันปุ่มหลุดไปโดนโปรแกรมอื่น)",
                                     text_color=ORANGE)
            return None
        self.bg_result.configure(text=f"🎯 กำลังส่งปุ่มเข้า: {wins[0][1][:40]}", text_color=GREEN)
        return wins[0][0]

    # ------------------------------------------------------ ปุ่มรวม ----
    def toggle_combo(self):
        """เริ่ม/หยุดทุกฟังก์ชันที่ติ๊กเลือกไว้พร้อมกันด้วยปุ่มเดียว"""
        selected = [a for a, cb in self.combo_checks.items() if cb.get()]
        if not selected:
            self.hotkey_hint.configure(
                text="⚠️ ปุ่มรวมยังไม่ได้เลือกฟังก์ชัน — ติ๊กเลือกที่แถว 🎛 ปุ่มรวมสั่งงาน ก่อน",
                text_color=ORANGE)
            return
        running = {"clicker": self.clicker_running, "spammer": self.spammer_running,
                   "buff": self.buff_running, "play": self.macro_playing,
                   "walk": self.walk_running, "anchor": self.anchor_running,
                   "aim": self.aim_running, "point": self.point_running,
                   "revive": self.revive_running, "heal": self.heal_running}
        handlers = {"clicker": self.toggle_clicker, "spammer": self.toggle_spammer,
                    "buff": self.toggle_buff, "play": self.toggle_play,
                    "walk": self.toggle_walk, "anchor": self.toggle_anchor,
                    "aim": self.toggle_aim, "point": self.toggle_point,
                    "revive": self.toggle_revive, "heal": self.toggle_heal}
        if any(running[a].is_set() for a in selected):
            # มีตัวไหนในชุดทำงานอยู่ = กดเพื่อหยุด — หยุดเฉพาะตัวที่กำลังทำงาน
            for a in selected:
                if running[a].is_set():
                    handlers[a]()
        else:
            # ยังไม่มีตัวไหนทำงาน = กดเพื่อเริ่มทั้งชุด
            for a in selected:
                handlers[a]()

    # ------------------------------------------------------ ปุ่มลัด ----
    def _dispatch_hotkey(self, hid):
        """สั่งงานฟังก์ชันที่ผูกกับปุ่มลัดนี้ (ถ้ามี) — เรียกจากเธรดของ listener"""
        handlers = {"clicker": self.toggle_clicker, "spammer": self.toggle_spammer,
                    "record": self.toggle_record, "play": self.toggle_play,
                    "buff": self.toggle_buff, "walk": self.toggle_walk,
                    "anchor": self.toggle_anchor, "aim": self.toggle_aim,
                    "point": self.toggle_point, "revive": self.toggle_revive,
                    "heal": self.toggle_heal, "combo": self.toggle_combo}
        for action, bound in self.hotkeys.items():
            if bound == hid:
                self.after(0, handlers[action])
                return

    # injected=True คือ event ที่โปรแกรม (เรา/มาโคร) ยิงเอง — ไม่นับเป็นการกดปุ่มลัด
    def _on_hotkey_press(self, key, injected=False):
        if injected or self._capturing:
            return
        hid = key_to_id(key)
        # กดค้าง = Windows ยิงสัญญาณกดซ้ำรัวๆ — นับเฉพาะครั้งแรก ต้องปล่อยก่อนถึงกดใหม่ได้
        if not hid or hid in self._held_hotkeys:
            return
        if hid in self.hotkeys.values():
            self._held_hotkeys.add(hid)
            self._dispatch_hotkey(hid)

    def _on_hotkey_release(self, key, injected=False):
        if injected:
            return
        self._held_hotkeys.discard(key_to_id(key))

    def _on_hotkey_click(self, x, y, button, pressed, injected=False):
        if injected or self._capturing:
            return
        hid = button_to_id(button)
        if pressed:
            if hid in self._held_hotkeys:
                return
            if hid in self.hotkeys.values():
                self._held_hotkeys.add(hid)
                self._dispatch_hotkey(hid)
        else:
            self._held_hotkeys.discard(hid)

    def _on_hotkey_scroll(self, x, y, dx, dy, injected=False):
        if injected or self._capturing:
            return
        hid = scroll_to_id(dx, dy)
        if hid is None or hid not in self.hotkeys.values():
            return
        # หมุนล้อทีเดียวยิงหลาย event ติดกัน — กันเปิดๆ ปิดๆ รัว ให้นับครั้งเดียวใน 0.6 วิ
        now = time.time()
        if now - self._last_scroll_hk.get(hid, 0) < 0.6:
            return
        self._last_scroll_hk[hid] = now
        self._dispatch_hotkey(hid)

    def _start_hotkey_listener(self):
        self._last_scroll_hk = {}
        self._hotkeys_kb = keyboard.Listener(on_press=self._on_hotkey_press,
                                             on_release=self._on_hotkey_release)
        self._hotkeys_ms = mouse.Listener(on_click=self._on_hotkey_click,
                                          on_scroll=self._on_hotkey_scroll)
        self._hotkeys_kb.start()
        self._hotkeys_ms.start()

    # ------------------------------------- ลอยบนสุด + โหมดย่อ ----
    def _toggle_topmost(self):
        self.topmost_on = not self.topmost_on
        self._apply_topmost()
        self._save_config()

    def _apply_topmost(self):
        self.attributes("-topmost", self.topmost_on)
        if self.topmost_on:
            self.pin_btn.configure(text="📌 บนสุด", fg_color=GREEN, hover_color="#268c60")
        else:
            self.pin_btn.configure(text="📌 ปกติ", fg_color="#444444", hover_color="#555555")

    # ปุ่มในแถบย่อ: action -> ไอคอน (เรียงตามที่ใช้บ่อย)
    MINI_ACTIONS = [("clicker", "🖱️"), ("spammer", "⌨️"), ("buff", "⏰"),
                    ("play", "▶"), ("walk", "🚶"), ("anchor", "📍"),
                    ("aim", "🌾"), ("point", "🎯"), ("revive", "☠️"), ("heal", "💚")]
    # ชื่อสั้นไว้โชว์สถานะในแถบย่อ ว่าตอนนี้ฟังก์ชันไหนทำงานอยู่
    MINI_NAMES = {"clicker": "คลิก", "spammer": "กดรัว", "buff": "บัพ",
                  "play": "มาโคร", "walk": "เดิน", "anchor": "จุดยืน",
                  "aim": "ฟาร์ม", "point": "เล็ง", "revive": "เกิดใหม่", "heal": "ฮีล"}

    def _toggle_mini(self):
        if self._mini:
            self._exit_mini()
        else:
            self._enter_mini()

    def _enter_mini(self):
        """ยุบเป็นแถบเล็กลอยมุมจอ: ไม่มีขอบหน้าต่าง ลากย้ายได้ อยู่บนสุดเสมอ"""
        if self._mini:
            return
        self._mini = True
        self._prev_geo = self.geometry()
        self._header.pack_forget()
        self.tabs.pack_forget()
        self._footer.pack_forget()
        if self._mini_frame is None:
            self._build_mini_frame()
        self._mini_frame.pack(fill="both", expand=True)
        self.overrideredirect(True)
        self.attributes("-topmost", True)   # โหมดย่ออยู่บนสุดเสมอ ไม่งั้นหาไม่เจอ
        self.minsize(1, 1)
        w, h = 424, 92   # กว้างขึ้นรับ 10 ปุ่ม + ข้อความสถานะชื่อฟังก์ชันที่ทำงานอยู่
        if self._mini_pos:
            x, y = self._mini_pos
        else:   # ครั้งแรก: มุมขวาล่าง เหนือ taskbar
            x = self.winfo_screenwidth() - w - 16
            y = self.winfo_screenheight() - h - 90
        # กันแถบหลุดออกนอกจอ (เช่น เคยจำตำแหน่งไว้ตอนต่อจอเสริม)
        x = max(0, min(x, self.winfo_screenwidth() - w))
        y = max(0, min(y, self.winfo_screenheight() - h))
        self.geometry(f"{w}x{h}+{x}+{y}")
        self._refresh_status()

    def _exit_mini(self):
        if not self._mini:
            return
        self._mini = False
        self._mini_frame.pack_forget()
        self.overrideredirect(False)
        # กระตุ้นหน้าต่างใหม่ให้ขอบ/taskbar กลับมาครบ
        self.withdraw()
        self.deiconify()
        self.minsize(560, 420)
        self._header.pack(fill="x")
        self._footer.pack(fill="x", side="bottom")
        self.tabs.pack(fill="both", expand=True, padx=12, pady=(6, 0))
        self.geometry(self._prev_geo)
        self._apply_topmost()
        self._save_config()

    def _build_mini_frame(self):
        f = ctk.CTkFrame(self, corner_radius=12, fg_color="#1a1a1a",
                         border_width=1, border_color="#3a3a3a")
        self._mini_frame = f

        top = ctk.CTkFrame(f, fg_color="transparent", height=26)
        top.pack(fill="x", padx=8, pady=(6, 0))
        self.mini_status = ctk.CTkLabel(top, text="●  EasyMacro", anchor="w",
                                        font=ctk.CTkFont(size=12, weight="bold"),
                                        text_color=GRAY)
        self.mini_status.pack(side="left", padx=2)
        ctk.CTkButton(top, text="⤢", width=28, height=22,
                      fg_color="#333333", hover_color="#444444",
                      command=self._exit_mini).pack(side="right", padx=(3, 0))
        ctk.CTkButton(top, text="⛶", width=28, height=22,
                      fg_color="#333333", hover_color="#444444",
                      command=self._snap_corner).pack(side="right", padx=3)
        ctk.CTkButton(top, text="📄", width=28, height=22,
                      fg_color="#333333", hover_color="#444444",
                      command=self._open_log_popup).pack(side="right", padx=3)

        row = ctk.CTkFrame(f, fg_color="transparent")
        row.pack(fill="both", expand=True, padx=8, pady=(3, 7))
        handlers = {"clicker": self.toggle_clicker, "spammer": self.toggle_spammer,
                    "buff": self.toggle_buff, "play": self.toggle_play,
                    "walk": self.toggle_walk, "anchor": self.toggle_anchor,
                    "aim": self.toggle_aim, "point": self.toggle_point,
                    "revive": self.toggle_revive, "heal": self.toggle_heal}
        labels = dict(HOTKEY_ACTIONS)
        self.mini_btns = {}
        for action, icon in self.MINI_ACTIONS:
            b = ctk.CTkButton(row, text=icon, width=36, height=34,
                              font=ctk.CTkFont(size=16),
                              fg_color="#333333", hover_color="#444444",
                              command=handlers[action])
            b.pack(side="left", padx=2, expand=True, fill="x")
            self.mini_btns[action] = b

        # log เล็กๆ 3 บรรทัดล่าสุด — เห็นบอทกำลังทำอะไร (เดิน/ตี/ติดกำแพง/ปรับเอง) ตอนย่อ
        self.mini_log = ctk.CTkLabel(
            f, text="", anchor="w", justify="left",
            font=ctk.CTkFont(size=10), text_color="#9a9a9a", wraplength=250)
        self.mini_log.pack(fill="x", padx=10, pady=(0, 6))
        if getattr(self, "_log_full", None):
            self.mini_log.configure(text="\n".join(self._log_full[-3:]))

        # ลากย้ายแถบได้ด้วยการจับพื้นที่ว่าง/แถบชื่อ
        for w in (f, top, self.mini_status, row):
            w.bind("<Button-1>", self._mini_drag_start)
            w.bind("<B1-Motion>", self._mini_drag_move)

    def _mini_drag_start(self, e):
        self._drag_off = (e.x_root - self.winfo_x(), e.y_root - self.winfo_y())

    def _mini_drag_move(self, e):
        x = e.x_root - self._drag_off[0]
        y = e.y_root - self._drag_off[1]
        self.geometry(f"+{x}+{y}")
        self._mini_pos = [x, y]

    def _snap_corner(self):
        """กดวนสลับ 4 มุมจอ: ขวาบน -> ขวาล่าง -> ซ้ายล่าง -> ซ้ายบน"""
        self.update_idletasks()
        w, h = self.winfo_width(), self.winfo_height()
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        m = 14
        corners = [(sw - w - m, m), (sw - w - m, sh - h - 90),
                   (m, sh - h - 90), (m, m)]
        self._corner_i = (getattr(self, "_corner_i", -1) + 1) % 4
        x, y = corners[self._corner_i]
        self.geometry(f"+{x}+{y}")
        self._mini_pos = [x, y]

    def _refresh_mini(self):
        """อัปเดตสี/สถานะของแถบย่อให้ตรงกับการทำงานจริง"""
        if not (self._mini and self._mini_frame):
            return
        states = {"clicker": self.clicker_running.is_set(),
                  "spammer": self.spammer_running.is_set(),
                  "buff": self.buff_running.is_set(),
                  "play": self.macro_playing.is_set(),
                  "walk": self.walk_running.is_set(),
                  "anchor": self.anchor_running.is_set(),
                  "aim": self.aim_running.is_set(),
                  "point": self.point_running.is_set(),
                  "revive": self.revive_running.is_set(),
                  "heal": self.heal_running.is_set()}
        for action, btn in self.mini_btns.items():
            if states[action]:
                btn.configure(fg_color=GREEN, hover_color="#268c60")
            else:
                btn.configure(fg_color="#333333", hover_color="#444444")
        if self.recording:
            self.mini_status.configure(text="●  อัดมาโคร...", text_color=RED)
        elif any(states.values()):
            # บอกชื่อฟังก์ชันที่ทำงานอยู่ตรงๆ — เห็นแวบเดียวรู้เลยว่าเปิดอะไรค้างไว้
            names = " + ".join(self.MINI_NAMES[a] for a, _ in self.MINI_ACTIONS
                               if states[a])
            self.mini_status.configure(text=f"●  {names}", text_color=GREEN)
        else:
            self.mini_status.configure(text="●  พร้อม", text_color=GRAY)

    # ---------------------------------------------- มุกวันนี้ (ขำๆ) ----
    def _tell_joke(self):
        jokes = [
            "ตีมอนไปเรื่อยๆ เดี๋ยวมอนก็เหนื่อยเอง 🗡️",
            "บอทฟาร์มแทน เราฟาร์มความสุข 😎",
            "เลเวลไม่ขึ้น แต่ค่าไฟขึ้น 💸",
            "มอนหนีเข้ากำแพง = มอนก็กลัวเราเหมือนกัน 🧱",
            "HP น้อยไม่กลัว กลัวเน็ตหลุด 📶",
            "วันนี้ดวงดี ดรอปของหายาก... หายไปเลย 🎁",
            "กดสกิลรัวจนคีย์บอร์ดขอลาออก ⌨️",
            "ตายแล้วเกิดใหม่ ชีวิตจริงทำไม่ได้แบบนี้ ☠️",
            "บอสมา — เดินหนีอย่างมีเกียรติ 🏃",
            "เล่นเกมเก่งไม่เท่าปล่อยบอทเก่ง 🤖",
        ]
        try:
            from tkinter import messagebox
            messagebox.showinfo("🎲 มุกวันนี้", random.choice(jokes))
        except Exception:
            pass

    def _farm_fortune(self):
        luck = random.randint(1, 100)
        stars = "⭐" * max(1, round(luck / 20)) + "☆" * (5 - max(1, round(luck / 20)))
        if luck >= 90:
            grade, omen = "โคตรเฮง 🍀", "วันนี้ดรอปไอเทมหายากรัวๆ อย่าลืมเก็บของให้ทัน!"
        elif luck >= 70:
            grade, omen = "ดวงดี 😎", "มอนเดินเข้าหาเองเหมือนรู้ใจ ฟาร์มลื่นทั้งวัน"
        elif luck >= 45:
            grade, omen = "กลางๆ 🙂", "ไม่รวยไม่จน แต่บอทขยันแทนเราได้อยู่"
        elif luck >= 25:
            grade, omen = "ระวังหน่อย 😬", "มีเกณฑ์เดินชนกำแพง เปิดโหมดปักหลักจุดเริ่มไว้ดีกว่า"
        else:
            grade, omen = "ซวยเบาๆ 💀", "ระวังบอสโผล่! เจอเมื่อไหร่เดินหนีอย่างมีสติ"
        tips = [
            "เคล็ดลับ: ตั้งกล้อง top-down + ซูมมินิแมพใกล้สุด เล็งแม่นขึ้นเยอะ",
            "เคล็ดลับ: เปิดเฝ้า MP ไว้ จะได้ไม่หมดมานากลางดง",
            "เคล็ดลับ: เลข 7 คือเลขนำโชค กด F7 กดปุ่มรัวสิ (อันนี้มโนเอง)",
            "เคล็ดลับ: พักสายตาบ้าง ปล่อยบอทฟาร์ม เราไปหาอะไรกินก่อน 🍜",
        ]
        msg = (f"ดวงฟาร์มวันนี้: {grade}\n"
               f"{stars}  ({luck}/100)\n\n"
               f"{omen}\n\n"
               f"{random.choice(tips)}")
        try:
            from tkinter import messagebox
            messagebox.showinfo("🔮 ดวงฟาร์มวันนี้", msg)
        except Exception:
            pass

    # ---------------------------------------------- อัพเดทออนไลน์ ----
    def _check_update_clicked(self):
        self.update_btn.configure(state="disabled")
        self.header_upd_btn.configure(state="disabled", text="🔄 กำลังเช็ค...")
        self.update_status.configure(text="กำลังตรวจสอบ...", text_color=GRAY)
        threading.Thread(target=self._check_update_worker, args=(True,), daemon=True).start()

    def _auto_check_update(self):
        threading.Thread(target=self._check_update_worker, args=(False,), daemon=True).start()

    def _schedule_update_check(self):
        """เช็คอัพเดทเบื้องหลัง แล้วตั้งเวลาเช็คซ้ำเป็นระยะ — เจอเวอร์ชันใหม่แจ้งเตือนไว"""
        self._auto_check_update()
        try:
            self.after(self._update_check_interval_ms, self._schedule_update_check)
        except Exception:
            pass

    def _check_update_worker(self, manual):
        try:
            info = fetch_update_info()
        except Exception:
            info = "error"
        self.after(0, self._check_update_done, info, manual)

    def _check_update_done(self, info, manual):
        self.update_btn.configure(state="normal")
        if info == "error":
            # เช็คอัตโนมัติแล้วเน็ตมีปัญหา — เงียบไว้ ไม่ต้องกวนผู้ใช้
            self.header_upd_btn.configure(state="normal", text=f"🔄 v{APP_VERSION}")
            if manual:
                self.update_status.configure(text="⚠️ เชื่อมต่อไม่ได้ ลองใหม่อีกครั้ง",
                                             text_color=ORANGE)
                self._set_status("เช็คอัพเดทไม่สำเร็จ — เน็ตมีปัญหา ลองใหม่อีกที", ORANGE)
            return
        if info is None:
            self.header_upd_btn.configure(state="normal", text=f"🔄 v{APP_VERSION}",
                                          fg_color="#333333", hover_color="#444444")
            if manual:
                self.update_status.configure(text="✅ เป็นเวอร์ชันล่าสุดแล้ว", text_color=GREEN)
                self._set_status(f"เป็นเวอร์ชันล่าสุดแล้ว (v{APP_VERSION})", GREEN)
            return
        # เจอเวอร์ชันใหม่ — ไฮไลต์ปุ่มบนหัวให้เห็นชัด (คงไว้จนกดอัพเดท)
        ver = info.get("version", "?")
        self.header_upd_btn.configure(state="normal", text=f"🆕 อัพเดท v{ver}!",
                                      fg_color=ORANGE, hover_color="#d18f2a")
        self.update_status.configure(text=f"🆕 มีเวอร์ชันใหม่ v{ver}", text_color=ORANGE)
        self._set_status(f"🆕 มีเวอร์ชันใหม่ v{ver} — กดปุ่มอัพเดทมุมขวาบน", ORANGE)
        # เด้งกล่องแจ้งเตือนครั้งเดียวต่อเวอร์ชัน (เช็คซ้ำทุก 30 นาทีจะไม่เด้งกวน)
        if self._notified_version != ver:
            self._notified_version = ver
            self._show_update_dialog(info)

    def _show_update_dialog(self, info):
        if getattr(self, "_update_win", None) and self._update_win.winfo_exists():
            return
        win = ctk.CTkToplevel(self)
        self._update_win = win
        win.title("มีอัพเดทใหม่")
        win.geometry("440x330")
        win.attributes("-topmost", True)
        win.lift()
        ctk.CTkLabel(win, text=f"🆕 EasyMacro v{info['version']} มาแล้ว!",
                     font=ctk.CTkFont(size=18, weight="bold")).pack(pady=(18, 2))
        ctk.CTkLabel(win, text=f"เวอร์ชันที่ใช้อยู่ v{APP_VERSION}",
                     text_color=GRAY).pack()
        notes = info.get("notes", "")
        if notes:
            nb = ctk.CTkTextbox(win, height=110)
            nb.pack(fill="both", expand=True, padx=16, pady=10)
            nb.insert("1.0", notes)
            nb.configure(state="disabled")
        self._upd_progress = ctk.CTkLabel(win, text="")
        self._upd_progress.pack(pady=2)
        rowb = ctk.CTkFrame(win, fg_color="transparent")
        rowb.pack(fill="x", padx=16, pady=(4, 14))
        self._upd_go_btn = ctk.CTkButton(
            rowb, text="⬇️ อัพเดทเลย", height=40, fg_color=GREEN, hover_color="#268c60",
            font=ctk.CTkFont(size=15, weight="bold"),
            command=lambda: self._start_update(info))
        self._upd_go_btn.pack(side="left", expand=True, fill="x", padx=(0, 6))
        ctk.CTkButton(rowb, text="ไว้ทีหลัง", height=40,
                      fg_color="#444444", hover_color="#555555",
                      command=win.destroy).pack(side="left", expand=True, fill="x", padx=(6, 0))

    def _start_update(self, info):
        self._stop_all_actions()   # หยุดทุกฟังก์ชันก่อนอัพเดท
        self._upd_go_btn.configure(state="disabled")
        self._upd_progress.configure(text="⬇️ กำลังดาวน์โหลด... อย่าเพิ่งปิดโปรแกรม",
                                     text_color=ORANGE)
        threading.Thread(target=self._update_worker, args=(info,), daemon=True).start()

    def _update_worker(self, info):
        try:
            if getattr(sys, "frozen", False):
                self._update_exe(info)
            else:
                self._update_source(info)
        except Exception as e:
            msg = str(e) or type(e).__name__
            self.after(0, lambda: self._upd_progress.configure(
                text=f"⚠️ อัพเดทไม่สำเร็จ: {msg}", text_color=RED))
            self.after(0, lambda: self._upd_go_btn.configure(state="normal"))

    def _update_source(self, info):
        """โหมดรันจากซอร์ส: ดาวน์โหลดไฟล์ .py ใหม่มาทับ แล้วเปิดโปรแกรมใหม่"""
        # แบบใหม่ (Google Drive): ลิงก์รายไฟล์ใน source_urls
        # แบบเก่า (GitHub): source_base + ชื่อไฟล์ — เผื่อไว้ให้ update.json เก่ายังใช้ได้
        urls = dict(info.get("source_urls") or {})
        if not urls:
            base = info.get("source_base", "").rstrip("/") + "/"
            urls = {name: base + name
                    for name in info.get("source_files", ["main.py"])}
        downloaded = []
        for name in urls:
            data = _http_get(urls[name], timeout=120)
            if name == "main.py" and len(data) < 50000:
                # กันพลาด: บน Drive มีไฟล์จองที่ไว้ — ถ้ายังไม่ได้อัปตัวจริงห้ามเอามาทับ
                raise RuntimeError("ไฟล์ main.py จากช่องทางอัพเดทเล็กผิดปกติ — ยกเลิกไว้ก่อน")
            if name.endswith(".py"):
                # เช็คว่าโค้ดที่โหลดมาไม่พัง ก่อนเอาไปทับของเดิม
                compile(data.decode("utf-8"), name, "exec")
            tmp = os.path.join(APP_DIR, name + ".new")
            with open(tmp, "wb") as f:
                f.write(data)
            downloaded.append((tmp, os.path.join(APP_DIR, name)))
        # โหลดครบทุกไฟล์แล้วค่อยทับ — ถ้าพังกลางทางไฟล์เดิมยังอยู่ครบ
        for tmp, dst in downloaded:
            os.replace(tmp, dst)
        # ถ้าเวอร์ชันใหม่ต้องใช้ไลบรารีเพิ่ม ให้ลงจาก requirements.txt ให้ด้วย
        if "requirements.txt" in urls:
            try:
                subprocess.run(
                    [sys.executable, "-m", "pip", "install", "-q", "-r",
                     os.path.join(APP_DIR, "requirements.txt")],
                    creationflags=subprocess.CREATE_NO_WINDOW, timeout=600)
            except Exception:
                pass
        self.after(0, self._restart_after_update)

    def _restart_after_update(self):
        self._save_config()
        subprocess.Popen([sys.executable, os.path.join(APP_DIR, "main.py")], cwd=APP_DIR)
        self.destroy()

    def _update_exe(self, info):
        """โหมด .exe: ดาวน์โหลด exe ใหม่ไว้ที่ %TEMP% (เขียนได้เสมอ ไม่ติดสิทธิ์
        โฟลเดอร์ดาวน์โหลด/OneDrive) ทดสอบรันก่อน แล้วให้สคริปต์สลับไฟล์หลังแอปปิด

        จุดสำคัญ: ทุกขั้นที่เสี่ยงเรื่องสิทธิ์ (เขียนทับ exe ตัวเก่า) ยกไปทำในสคริปต์ .bat
        ที่รันหลังแอปปิด + ลองซ้ำหลายรอบ + ถ้าไม่สำเร็จจริงๆ เปิดตัวเดิมคืนให้
        ฝั่ง Python จึงไม่มีการเขียนลงโฟลเดอร์โปรแกรมเลย = ไม่เด้ง [Errno 13] อีก
        """
        url = info.get("exe_url")
        if not url:
            raise RuntimeError("ไม่พบลิงก์ไฟล์โปรแกรมใน update.json")
        data = _http_get(url, timeout=600)
        if len(data) < 1_000_000:
            # กันพลาด: ไฟล์จองที่/หน้า error ไม่ใช่โปรแกรมจริง (exe จริงใหญ่หลายสิบ MB)
            raise RuntimeError("ไฟล์โปรแกรมที่โหลดมาเล็กผิดปกติ — ช่องทางอัพเดทยังไม่พร้อม")
        exe_path = os.path.abspath(sys.executable)
        exe_dir = os.path.dirname(exe_path)
        exe_name = os.path.basename(exe_path)
        pid = os.getpid()
        tmp = tempfile.gettempdir()
        # ล้างไฟล์อัพเดทค้างเก่าใน TEMP (จากรอบก่อนที่อาจค้าง)
        try:
            for n in os.listdir(tmp):
                if n.startswith("EasyMacro.update.") and n.lower().endswith(".exe"):
                    try:
                        os.remove(os.path.join(tmp, n))
                    except OSError:
                        pass
        except OSError:
            pass
        # เขียนไฟล์ใหม่ไว้ที่ %TEMP% — โฟลเดอร์นี้เขียนได้เสมอ
        staging = os.path.join(tmp, f"EasyMacro.update.{pid}.exe")
        with open(staging, "wb") as f:
            f.write(data)
        # ทดสอบรันไฟล์ใหม่ (--selftest) ก่อนค่อยสลับทับ — ไม่ผ่านคงเวอร์ชันเดิมไว้
        # เครื่องบางเครื่องขาดไลบรารีของ Windows/โดนแอนตี้ไวรัสกวน — รันไม่ผ่านก็คง
        # เวอร์ชันเดิมไว้ ผู้ใช้ยังใช้งานต่อได้ ไม่กลายเป็นโปรแกรมเปิดไม่ขึ้น
        try:
            r = subprocess.run([staging, "--selftest"], timeout=120,
                               creationflags=subprocess.CREATE_NO_WINDOW,
                               capture_output=True)
            ok = r.returncode == 0
        except Exception:
            ok = False
        if not ok:
            try:
                os.remove(staging)
            except OSError:
                pass
            raise RuntimeError("เวอร์ชันใหม่ทดสอบรันบนเครื่องนี้ไม่ผ่าน — คงเวอร์ชันเดิมไว้ "
                               "(ลองรันไฟล์ แก้เปิดไม่ขึ้น.bat แล้วอัพเดทใหม่)")
        # สคริปต์สลับไฟล์: รอแอปปิด -> ก็อปตัวใหม่ทับ (ลองซ้ำ 10 รอบ) -> เปิดใหม่
        # ก็อปไม่สำเร็จจริงๆ (โฟลเดอร์ถูกล็อกถาวร) = เปิดตัวเดิมคืน ผู้ใช้ไม่ค้าง/ไม่หาย
        bat = os.path.join(tmp, f"_easymacro_update_{pid}.bat")
        log = os.path.join(tmp, "easymacro_update.log")
        with open(bat, "w", encoding="utf-8") as f:
            f.write(f"""@echo off
echo ==== EasyMacro update {pid} ==== >> "{log}"
:wait
timeout /t 1 /nobreak >nul
tasklist /fi "PID eq {pid}" 2>nul | find "{pid}" >nul
if not errorlevel 1 goto wait
taskkill /f /im "{exe_name}" >nul 2>nul
timeout /t 2 /nobreak >nul
attrib -r "{exe_path}" >nul 2>nul
set /a tries=0
:swap
copy /y "{staging}" "{exe_path}" >nul 2>nul
if not errorlevel 1 goto ok
set /a tries+=1
echo copy failed try %tries% >> "{log}"
if %tries% geq 10 goto fail
timeout /t 2 /nobreak >nul
goto swap
:ok
echo copy ok >> "{log}"
goto launch
:fail
echo GIVE UP - relaunch old exe >> "{log}"
:launch
del "{staging}" >nul 2>nul
start "" /d "{exe_dir}" "{exe_path}"
(goto) 2>nul & del "%~f0"
""")
        subprocess.Popen(["cmd", "/c", bat],
                         creationflags=subprocess.CREATE_NO_WINDOW)
        self.after(0, self._on_close)

    # ---------------------------------------------- บันทึก/โหลดค่า ----
    def _load_config(self):
        try:
            with open(CONFIG_FILE, encoding="utf-8") as f:
                cfg = json.load(f)
            for entry, key in ((self.click_interval, "click_interval"),
                               (self.spam_keys, "spam_keys"),
                               (self.spam_interval, "spam_interval"),
                               (self.buff_gap, "buff_gap"),
                               (self.macro_loops, "macro_loops"),
                               (self.walk_step, "walk_step"),
                               (self.walk_pause, "walk_pause"),
                               (self.anchor_interval, "anchor_interval"),
                               (self.anchor_tol, "anchor_tol"),
                               (self.bg_title, "bg_title"),
                               (self.attack_keys, "attack_keys"),
                               (self.attack_secs, "attack_secs"),
                               (self.walk_step_secs, "walk_step_secs"),
                               (self.reach_px, "reach_px"),
                               (self.avoid_px, "avoid_px"),
                               (self.point_reach, "point_reach"),
                               (self.revive_walk_secs, "revive_walk_secs"),
                               (self.flee_hp_pct, "flee_hp_pct"),
                               (self.leash_r, "leash_r"),
                               (self.farm_max_mins, "farm_max_mins"),
                               (self.notify_url, "notify_url"),
                               (self.channel_secs, "channel_secs")):
                if key in cfg:
                    entry.delete(0, tk.END)
                    entry.insert(0, str(cfg[key]))
            self.click_button.set(cfg.get("click_button", "ซ้าย"))
            self.click_mode.set(cfg.get("click_mode", "ตามเม้าส์"))
            if cfg.get("walk_pattern") in WALK_PATTERNS:
                self.walk_pattern.set(cfg["walk_pattern"])
            reg = cfg.get("anchor_region")
            if (isinstance(reg, list) and len(reg) == 4
                    and all(isinstance(v, int) for v in reg)
                    and reg[2] - reg[0] >= 40 and reg[3] - reg[1] >= 40):
                self.anchor_region = reg
            areg = cfg.get("aim_region")
            if (isinstance(areg, list) and len(areg) == 4
                    and all(isinstance(v, int) for v in areg)
                    and areg[2] - areg[0] >= 60 and areg[3] - areg[1] >= 60):
                self.aim_region = areg
            saved_heal = cfg.get("heal_rows")
            if not saved_heal and cfg.get("heal_key"):
                # ย้ายค่าจากเวอร์ชันเก่า (ฮีลเคยอยู่แท็บฟาร์ม แถวเดียว) มาเป็นชุดแรก
                saved_heal = [{"enabled": bool(cfg.get("heal_on")),
                               "pct": cfg.get("heal_pct", "40"),
                               "key": cfg.get("heal_key", ""), "cd": "0.5"}]
            for row, saved in zip(self.heal_rows, saved_heal or []):
                for field in ("pct", "key", "cd"):
                    if saved.get(field, "") != "":
                        row[field].delete(0, tk.END)
                        row[field].insert(0, str(saved[field]))
                if saved.get("bar") == "mp":
                    row["bar"].set("💧 มานา")
                elif saved.get("bar") == "hp":
                    row["bar"].set("💚 เลือด")
                if saved.get("enabled"):
                    row["enabled"].select()
            rh = cfg.get("revive_home")
            if (isinstance(rh, list) and len(rh) == 2
                    and all(isinstance(v, (int, float)) for v in rh)):
                self._revive_home = (float(rh[0]), float(rh[1]))
                self.revive_home_label.configure(
                    text=f"✅ จุดฟาร์มที่บันทึกไว้ ({rh[0]:.0f},{rh[1]:.0f})", text_color=GREEN)
            if cfg.get("aoe_group"):
                self.aoe_group.select()
            if cfg.get("leash_on"):
                self.leash_on.select()
            if cfg.get("avoid_boss"):
                self.avoid_boss.select()
            if cfg.get("cam_search"):
                self.cam_search.select()
            if cfg.get("flee_hp_on"):
                self.flee_hp_on.select()
            if cfg.get("rebuff_on"):
                self.rebuff_on.select()
            if cfg.get("human_break"):
                self.human_break.select()
            if cfg.get("channel_on"):
                self.channel_on.select()
            if cfg.get("walk_swap_lr"):
                self.walk_swap_lr.select()
            if cfg.get("walk_swap_ud"):
                self.walk_swap_ud.select()
            sens = cfg.get("aim_sens")
            if isinstance(sens, int) and 1 <= sens <= 5:
                self.aim_sens.set(sens)
                self.aim_sens_label.configure(text=f"{sens} ({self.SENS_LABELS[sens]})")
            if cfg.get("skill_mode") in ("AOE วงกว้าง", "เล็งตัว (เม้าส์ชี้มอน)"):
                self.skill_mode.set(cfg["skill_mode"])
            cal = cfg.get("aim_cal")
            if (isinstance(cal, dict)
                    and all(isinstance(cal.get(k), (int, float))
                            for k in ("m00", "m01", "m10", "m11"))
                    and cal_is_valid(cal)):
                self._aim_cal = {k: float(v) for k, v in cal.items()
                                 if isinstance(v, (int, float))}
                self._refresh_cal_label()
            self.topmost_on = bool(cfg.get("topmost", True))
            mp = cfg.get("mini_pos")
            if isinstance(mp, list) and len(mp) == 2 and all(isinstance(v, int) for v in mp):
                self._mini_pos = mp
            for a in cfg.get("combo_funcs", []):
                if a in self.combo_checks:
                    self.combo_checks[a].select()
            if cfg.get("bg_mode"):
                self.bg_switch.select()
            self._on_click_mode(self.click_mode.get())
            if cfg.get("click_pos"):
                self.click_pos = tuple(cfg["click_pos"])
                self.pos_label.configure(
                    text=f"✅ จุดที่บันทึกไว้: X={self.click_pos[0]}, Y={self.click_pos[1]}")
            if cfg.get("record_moves"):
                self.record_moves.select()
            saved_hk = cfg.get("hotkeys", {})
            for action in self.hotkeys:
                hid = saved_hk.get(action)
                if isinstance(hid, str) and hid.partition(":")[0] in ("key", "vk", "mouse"):
                    self.hotkeys[action] = hid
            for row, saved in zip(self.buff_rows, cfg.get("buffs", [])):
                row["key"].delete(0, tk.END)
                row["key"].insert(0, saved.get("key", ""))
                row["secs"].delete(0, tk.END)
                row["secs"].insert(0, saved.get("secs", ""))
                if saved.get("enabled"):
                    row["enabled"].select()
        except (FileNotFoundError, json.JSONDecodeError):
            pass

    def _save_config(self):
        cfg = {
            "click_interval": self.click_interval.get(),
            "click_button": self.click_button.get(),
            "click_mode": self.click_mode.get(),
            "click_pos": self.click_pos,
            "spam_keys": self.spam_keys.get(),
            "spam_interval": self.spam_interval.get(),
            "buff_gap": self.buff_gap.get(),
            "macro_loops": self.macro_loops.get(),
            "record_moves": bool(self.record_moves.get()),
            "walk_pattern": self.walk_pattern.get(),
            "walk_step": self.walk_step.get(),
            "walk_pause": self.walk_pause.get(),
            "anchor_region": self.anchor_region,
            "anchor_interval": self.anchor_interval.get(),
            "anchor_tol": self.anchor_tol.get(),
            "aim_region": self.aim_region,
            "attack_keys": self.attack_keys.get(),
            "attack_secs": self.attack_secs.get(),
            "walk_step_secs": self.walk_step_secs.get(),
            "reach_px": self.reach_px.get(),
            "avoid_px": self.avoid_px.get(),
            "point_reach": self.point_reach.get(),
            "revive_walk_secs": self.revive_walk_secs.get(),
            "revive_home": list(self._revive_home) if self._revive_home else None,
            "heal_rows": [{"enabled": bool(r["enabled"].get()),
                           "bar": "mp" if "มานา" in r["bar"].get() else "hp",
                           "pct": r["pct"].get(), "key": r["key"].get(),
                           "cd": r["cd"].get()} for r in self.heal_rows],
            "aim_cal": self._aim_cal,
            "skill_mode": self.skill_mode.get(),
            "aoe_group": bool(self.aoe_group.get()),
            "leash_on": bool(self.leash_on.get()),
            "leash_r": self.leash_r.get(),
            "avoid_boss": bool(self.avoid_boss.get()),
            "cam_search": bool(self.cam_search.get()),
            "flee_hp_on": bool(self.flee_hp_on.get()),
            "flee_hp_pct": self.flee_hp_pct.get(),
            "rebuff_on": bool(self.rebuff_on.get()),
            "farm_max_mins": self.farm_max_mins.get(),
            "human_break": bool(self.human_break.get()),
            "notify_url": self.notify_url.get(),
            "channel_on": bool(self.channel_on.get()),
            "channel_secs": self.channel_secs.get(),
            "walk_swap_lr": bool(self.walk_swap_lr.get()),
            "walk_swap_ud": bool(self.walk_swap_ud.get()),
            "aim_sens": int(round(self.aim_sens.get())),
            "topmost": self.topmost_on,
            "mini_pos": self._mini_pos,
            "combo_funcs": [a for a, cb in self.combo_checks.items() if cb.get()],
            "bg_mode": bool(self.bg_switch.get()),
            "hotkeys": self.hotkeys,
            "buffs": [{"enabled": bool(r["enabled"].get()),
                       "key": r["key"].get(),
                       "secs": r["secs"].get()} for r in self.buff_rows],
        }
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False, indent=2)

    def _load_macro_file(self):
        try:
            with open(MACRO_FILE, encoding="utf-8") as f:
                self.macro_events = json.load(f)
            if self.macro_events:
                dur = self.macro_events[-1][0]
                self.macro_info.configure(
                    text=f"📂 โหลดมาโครเดิม: {len(self.macro_events)} เหตุการณ์  ยาว {dur:.1f} วินาที")
        except (FileNotFoundError, json.JSONDecodeError):
            pass

    def _save_macro_file(self):
        with open(MACRO_FILE, "w", encoding="utf-8") as f:
            json.dump(self.macro_events, f)

    def _on_close(self):
        self.aim_preview_running.clear()
        self._stop_all_actions()
        self._save_config()
        self.destroy()


if __name__ == "__main__":
    # ปิดกล่อง error ของ Windows เวลา process ลูกโหลด DLL ไม่ทัน (PyInstaller แตกไฟล์
    # ชั่วคราว _MEIxxxx ตอนอัพเดท/relaunch แล้วชนกันชั่วขณะ) — ลูกที่ spawn ต่อจะสืบทอด
    # error mode นี้ ไม่เด้ง popup 'Failed to load Python DLL' กวนใจ (อัพเดทยังสำเร็จปกติ)
    try:
        ctypes.windll.kernel32.SetErrorMode(0x0001 | 0x0002)  # SEM_FAILCRITICALERRORS|NOGPFAULT
    except Exception:
        pass
    if "--selftest" in sys.argv:
        # โหมดเช็คตัวเอง — ตัวอัพเดทเรียกทดสอบไฟล์ใหม่ก่อนสลับทับ: บูตมาถึงบรรทัดนี้ได้
        # แปลว่าไลบรารีทุกตัวโหลดผ่านบนเครื่องนี้จริง (import ทั้งหมดอยู่หัวไฟล์)
        print("selftest-ok")
        sys.exit(0)
    app = EasyMacroApp()
    app.mainloop()
