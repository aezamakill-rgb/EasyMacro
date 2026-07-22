# -*- coding: utf-8 -*-
"""
EasyMacro — โปรแกรมมาโครช่วยเล่นเกม
ควบคุมคีย์บอร์ดและเม้าส์อัตโนมัติ UI ภาษาไทย ตั้งค่าง่าย

ปุ่มลัด (ใช้ได้ทุกที่ แม้อยู่ในเกม) — ตั้งเองได้ที่แท็บ ⚙️ ปุ่มลัด:
  ค่าเริ่มต้น  F6 = ออโต้คลิก, F7 = กดปุ่มรัว, F8 = บันทึกมาโคร,
              F9 = เล่นมาโคร, F10 = กดบัพ, F11 = เดินออโต้ (WASD),
              F12 = เฝ้าจุดยืน (มาร์คจุดจากแผนที่ในเกม เดินกลับจุดเดิมอัตโนมัติ)
  🎯 เล็งมอน = เม้าส์จำลองไปชี้มอนอัตโนมัติ (จากจุดแดงบนแผนที่ หรือจับภาพมอน)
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
import subprocess
import sys
import threading
import time
import tkinter as tk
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

# ================================ ระบบอัพเดทออนไลน์ ================================
APP_VERSION = "1.8.0"
# ที่อยู่ไฟล์ข้อมูลเวอร์ชันล่าสุดบนอินเทอร์เน็ต — แก้ให้ตรงกับ GitHub ของเรา
UPDATE_URL = "https://raw.githubusercontent.com/aezamakill-rgb/EasyMacro/main/update.json"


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
        return resp.read()


def fetch_update_info():
    """อ่าน update.json จากเน็ต — ถ้ามีเวอร์ชันใหม่กว่าคืนข้อมูลมา ไม่มีคืน None"""
    info = json.loads(_http_get(UPDATE_URL, timeout=15).decode("utf-8"))
    if _version_tuple(info.get("version", "0")) > _version_tuple(APP_VERSION):
        return info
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
    ("aim", "🎯 เล็งมอน"),
    ("combo", "🎛 ปุ่มรวม"),
]
DEFAULT_HOTKEYS = {"clicker": "key:f6", "spammer": "key:f7", "record": "key:f8",
                   "play": "key:f9", "buff": "key:f10", "walk": "key:f11",
                   "anchor": "key:f12", "aim": None, "combo": None}

# ฟังก์ชันที่ปุ่มรวมเลือกควบคุมได้ (action -> ชื่อสั้นบนช่องติ๊ก)
COMBO_CHOICES = [("clicker", "คลิก"), ("spammer", "กดรัว"), ("buff", "บัพ"),
                 ("play", "มาโคร"), ("walk", "เดิน"), ("anchor", "จุดยืน"),
                 ("aim", "เล็งมอน")]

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
}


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


def find_red_dots(minimap_bgr, min_area=2, center_ignore=8):
    """หาจุดสีแดง (มอน) บนภาพแผนที่ย่อ -> [(x, y, area), ...] (พิกัดในภาพแผนที่)

    จุดแดงบน minimap = มอนรอบตัว, กลางแผนที่ = ตัวเรา (เว้นวงกลางไว้กันจับไอคอนตัวเอง)
    """
    import cv2
    import numpy as np
    hsv = cv2.cvtColor(minimap_bgr, cv2.COLOR_BGR2HSV)
    # สีแดงคร่อมปลายวง Hue สองช่วง (0-10 และ 170-180)
    mask = cv2.inRange(hsv, (0, 110, 110), (10, 255, 255)) | \
        cv2.inRange(hsv, (170, 110, 110), (180, 255, 255))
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
}

# รหัส vk ของปุ่มที่อ่านชื่อไม่ได้จาก char -> ชื่อที่แสดง
VK_DISPLAY = {
    **{96 + i: f"Num {i}" for i in range(10)},
    106: "Num *", 107: "Num +", 109: "Num -", 110: "Num .", 111: "Num /",
    186: ";", 187: "=", 188: ",", 189: "-", 190: ".", 191: "/",
    192: "`", 219: "[", 220: "\\", 221: "]", 222: "'",
}

MOUSE_DISPLAY = {
    "middle": "เม้าส์กลาง", "x1": "เม้าส์ข้าง X1", "x2": "เม้าส์ข้าง X2",
    "left": "เม้าส์ซ้าย", "right": "เม้าส์ขวา",
}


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


class EasyMacroApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(f"EasyMacro v{APP_VERSION} — มาโครช่วยเล่นเกม")
        self.geometry("780x660")
        self.minsize(700, 620)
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
        self.macro_playing = threading.Event()
        self.monster_templates = []               # รูปมอนต้นแบบ (BGR numpy) ไว้เทียบหา
        sw0 = self.winfo_screenwidth()
        sh0 = self.winfo_screenheight()
        self.aim_region = [sw0 - 270, 20, sw0 - 20, 270]   # กรอบแผนที่/ค้นหา (เริ่มต้น: มุมขวาบน)
        self.char_point = [sw0 // 2, sh0 // 2]    # จุดตัวละครบนจอ (เริ่มต้น: กลางจอ)
        # ประสานงานเดินออโต้กับระบบเฝ้าจุดยืน ไม่ให้แย่งปุ่ม WASD กัน
        self.walk_paused = threading.Event()      # ตั้ง = ขอให้เดินออโต้พักชั่วคราว
        self._walk_at_rest = threading.Event()    # ตั้ง = เดินออโต้ไม่ได้กดปุ่มค้างอยู่
        self._walk_at_rest.set()
        self._anchor_img = None                   # ภาพแผนที่อ้างอิงของจุดยืนที่มาร์คไว้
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
        self._load_monsters()
        self._refresh_anchor_region_label()
        self._refresh_hotkey_ui()
        self._apply_topmost()
        self._start_hotkey_listener()
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        # เช็คอัพเดทอัตโนมัติหลังเปิดโปรแกรม 3 วินาที (ทำเงียบๆ เบื้องหลัง)
        self.after(3000, self._auto_check_update)

    # ---------------------------------------------------------------- UI ----
    def _build_ui(self):
        # ===== แถบหัวโปรแกรม =====
        header = ctk.CTkFrame(self, corner_radius=0, fg_color="#1a1a1a")
        header.pack(fill="x")
        self._header = header
        ctk.CTkLabel(header, text="🎮 EasyMacro",
                     font=ctk.CTkFont(size=24, weight="bold")).pack(side="left", padx=16, pady=10)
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

        # ===== แท็บหลัก =====
        self.tabs = ctk.CTkTabview(self, corner_radius=10)
        self.tabs.pack(fill="both", expand=True, padx=12, pady=(6, 0))
        tab_click = self.tabs.add("🖱️ ออโต้คลิก")
        tab_spam = self.tabs.add("⌨️ กดปุ่มรัว")
        tab_buff = self.tabs.add("⏰ กดบัพ")
        tab_macro = self.tabs.add("🎬 บันทึกมาโคร")
        tab_walk = self.tabs.add("🚶 เดินออโต้")
        tab_anchor = self.tabs.add("📍 จุดยืน")
        tab_aim = self.tabs.add("🎯 เล็งมอน")
        tab_hotkey = self.tabs.add("⚙️ ปุ่มลัด")
        self._build_clicker_tab(tab_click)
        self._build_spammer_tab(tab_spam)
        self._build_buff_tab(tab_buff)
        self._build_macro_tab(tab_macro)
        self._build_walk_tab(tab_walk)
        self._build_anchor_tab(tab_anchor)
        self._build_aim_tab(tab_aim)
        self._build_hotkey_tab(tab_hotkey)

        # ===== แถบปุ่มลัดด้านล่าง =====
        footer = ctk.CTkFrame(self, corner_radius=0, fg_color="#1a1a1a")
        footer.pack(fill="x", side="bottom")
        self._footer = footer
        self.footer_label = ctk.CTkLabel(
            footer, text="", font=ctk.CTkFont(size=13), text_color="#bbbbbb")
        self.footer_label.pack(pady=8)

    # ---- แท็บ 1: ออโต้คลิก ----
    def _build_clicker_tab(self, tab):
        box = ctk.CTkFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=8, pady=4)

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
        box = ctk.CTkFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=8, pady=4)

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
        box = ctk.CTkFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=8, pady=4)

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

        ctk.CTkLabel(box, text="ติ๊ก ✔ เฉพาะช่องที่จะใช้  เริ่มทำงานแล้วจะกดทันที 1 ครั้งก่อน แล้วนับเวลารอรอบถัดไป",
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
            self.buff_running.set()
            threading.Thread(target=self._buff_loop, args=(buffs, bg_hwnd), daemon=True).start()
        self._update_buff_ui()

    def _buff_loop(self, buffs, bg_hwnd=None):
        # กดทุกบัพทันที 1 รอบแรก แล้วตั้งเวลารอบถัดไปของแต่ละปุ่ม
        now = time.time()
        for b in buffs:
            b["next"] = now
        while self.buff_running.is_set():
            if bg_hwnd and not _user32.IsWindow(bg_hwnd):
                self.buff_running.clear()   # หน้าต่างเกมถูกปิด — หยุดเอง
                break
            now = time.time()
            for b in buffs:
                if now >= b["next"]:
                    try:
                        if bg_hwnd:
                            bg_key_press(bg_hwnd, b["key"])
                        else:
                            pydirectinput.press(b["key"])
                    except Exception:
                        pass
                    b["next"] = now + b["secs"]
                remain = max(0, int(b["next"] - now))
                self.after(0, self._set_buff_status, b["idx"],
                           f"✅ อีก {remain} วิ กดอีกครั้ง", GREEN)
            time.sleep(0.2)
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
        box = ctk.CTkFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=8, pady=4)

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
        box = ctk.CTkFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=8, pady=4)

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
                              "➕ บวก = เดินออกทีละแขน บน/ขวา/ล่าง/ซ้าย แล้วกลับจุดกึ่งกลางทุกครั้ง",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(4, 0))

        self.walk_btn = ctk.CTkButton(
            box, text="▶  เริ่มเดินออโต้  (F11)", height=52,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_walk)
        self.walk_btn.pack(fill="x", pady=(16, 6))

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
                for keys in seq:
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
    def _build_anchor_tab(self, tab):
        box = ctk.CTkFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=8, pady=4)

        ctk.CTkLabel(box, text="มาร์คจุดที่ยืนจากแผนที่มุมขวาบนของเกม (เช่น SpiritVale) แล้วเฝ้าไว้ตลอด\n"
                              "ถ้าตัวละครหลุดจากจุด โปรแกรมจะมองแผนที่แล้วเดิน WASD กลับมายืนจุดกึ่งกลางเดิมให้เอง",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 8))

        row1 = ctk.CTkFrame(box)
        row1.pack(fill="x", pady=5)
        ctk.CTkLabel(row1, text="🗺️ กรอบแผนที่", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 8), pady=10)
        ctk.CTkButton(row1, text="เลือกกรอบ (ชี้มุม 2 ครั้ง)", width=170,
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
                              "ใช้คู่กับ 🚶 เดินออโต้ได้ — ระหว่างเดินกลับจุดยืน เดินออโต้จะพักรอให้เสร็จก่อน",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(2, 4))

        rowb = ctk.CTkFrame(box, fg_color="transparent")
        rowb.pack(fill="x", pady=(6, 0))
        ctk.CTkButton(rowb, text="📸 มาร์คจุดยืนใหม่เดี๋ยวนี้", height=36, width=190,
                      fg_color="#444444", hover_color="#555555",
                      command=self._mark_anchor).pack(side="left", padx=(0, 8))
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
        """ตั้งกรอบแผนที่: นับถอยหลังให้เอาเม้าส์ชี้มุมซ้ายบน แล้วชี้มุมขวาล่าง"""
        if self.anchor_running.is_set():
            return

        def countdown(n, step, p1=None):
            which = "ซ้ายบน" if step == 1 else "ขวาล่าง"
            if n > 0:
                self.anchor_region_label.configure(
                    text=f"👉 เอาเม้าส์ชี้มุม{which}ของแผนที่ในเกม... {n}", text_color=ORANGE)
                self.after(1000, countdown, n - 1, step, p1)
                return
            x, y = self.mouse_ctl.position
            if step == 1:
                countdown(3, 2, (int(x), int(y)))
                return
            x1, x2 = sorted((p1[0], int(x)))
            y1, y2 = sorted((p1[1], int(y)))
            if x2 - x1 < 40 or y2 - y1 < 40:
                self.anchor_region_label.configure(
                    text="⚠️ กรอบเล็กเกินไป (ต้องกว้างอย่างน้อย 40px) ลองใหม่อีกครั้ง",
                    text_color=ORANGE)
                return
            self.anchor_region = [x1, y1, x2, y2]
            self._anchor_img = None   # เปลี่ยนกรอบแล้ว ภาพจุดยืนเดิมใช้ไม่ได้ ต้องมาร์คใหม่
            self._save_config()
            self._refresh_anchor_region_label()
            self.anchor_status.configure(text="✅ ตั้งกรอบแผนที่แล้ว — กดเริ่มเฝ้าจุดยืนได้เลย",
                                         text_color=GREEN)

        countdown(3, 1)

    def _grab_minimap(self):
        from PIL import ImageGrab
        x1, y1, x2, y2 = self.anchor_region
        return ImageGrab.grab(bbox=(x1, y1, x2, y2)).convert("L")

    def _mark_anchor(self):
        """แคปแผนที่ตอนนี้เก็บเป็นภาพจุดยืนอ้างอิง + บันทึกลง anchor.png"""
        try:
            img = self._grab_minimap()
        except Exception as e:
            self.anchor_status.configure(text=f"⚠️ แคปหน้าจอไม่ได้: {e}", text_color=RED)
            return False
        self._anchor_img = img
        try:
            img.save(os.path.join(APP_DIR, "anchor.png"))
        except Exception:
            pass
        self.anchor_status.configure(text="📸 มาร์คจุดยืนแล้ว (ภาพอยู่ที่ anchor.png)",
                                     text_color=GREEN)
        return True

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
            self.anchor_running.set()
            threading.Thread(target=self._anchor_loop, args=(interval, tol),
                             daemon=True).start()
        self._update_anchor_ui()

    def _anchor_loop(self, interval, tol):
        while self.anchor_running.is_set():
            self._sleep_unless_stopped(self.anchor_running, interval)
            if not self.anchor_running.is_set():
                break
            self._correct_position(tol)
        self.after(0, self._update_anchor_ui)

    def _set_anchor_status(self, text, color):
        self.after(0, lambda: self.anchor_status.configure(text=text, text_color=color))

    def _correct_position(self, tol):
        """เทียบแผนที่กับภาพจุดยืน ถ้าหลุดจุดให้เดิน WASD กลับ เช็คซ้ำทุกก้าวจนตรง"""
        self.walk_paused.set()               # ขอให้เดินออโต้พัก จะได้ไม่แย่งปุ่มกัน
        self._walk_at_rest.wait(timeout=3)
        held = []
        try:
            for _ in range(60):              # กันลูปค้าง: แก้ได้มากสุด ~60 ก้าวต่อรอบ
                if not self.anchor_running.is_set():
                    return
                dx, dy = _minimap_shift(self._anchor_img, self._grab_minimap())
                if abs(dx) <= tol and abs(dy) <= tol:
                    self._set_anchor_status(
                        f"✅ อยู่ตรงจุดยืน (เพี้ยน {abs(dx)},{abs(dy)} px)", GREEN)
                    return
                self._set_anchor_status(f"🚶 เดินกลับจุดยืน... (ห่าง {dx},{dy} px)", ORANGE)
                # ทิศที่พื้นหลังแผนที่เลื่อน = ทิศที่ต้องเดินกลับ (ดูคำอธิบายใน _minimap_shift)
                keys = []
                if abs(dx) > tol:
                    keys.append("d" if dx > 0 else "a")
                if abs(dy) > tol:
                    keys.append("s" if dy > 0 else "w")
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

    # ---- แท็บ 7: เล็งมอน (เม้าส์จำลองไปชี้มอนอัตโนมัติ) ----
    def _build_aim_tab(self, tab):
        box = ctk.CTkFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=8, pady=4)

        ctk.CTkLabel(box, text="เม้าส์จำลองไปชี้มอนที่ใกล้ตัวสุดให้อัตโนมัติ (ชี้เฉยๆ ไม่คลิก)\n"
                              "เปิดสวิตช์ 🎯 ส่งปุ่มเข้าเกมโดยตรง (แท็บ ⚙️) ด้วย เม้าส์จริงจะไม่ขยับเลย",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 6))

        mode_row = ctk.CTkFrame(box)
        mode_row.pack(fill="x", pady=4)
        ctk.CTkLabel(mode_row, text="วิธีหามอน", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 10), pady=8)
        self.aim_mode = ctk.CTkSegmentedButton(
            mode_row, values=["🔴 จุดแดงบนแผนที่", "📸 จับภาพมอน"],
            command=lambda _=None: self._on_aim_mode())
        self.aim_mode.set("🔴 จุดแดงบนแผนที่")
        self.aim_mode.pack(side="left")

        # ===== โหมด 🔴 จุดแดงบนแผนที่ =====
        self.aim_red_frame = ctk.CTkFrame(box, fg_color="transparent")
        rr1 = ctk.CTkFrame(self.aim_red_frame)
        rr1.pack(fill="x", pady=4)
        ctk.CTkButton(rr1, text="🗺️ ตั้งกรอบแผนที่ (2 มุม)", width=180,
                      fg_color="#444444", hover_color="#555555",
                      command=self._pick_aim_region).pack(side="left", padx=(12, 8), pady=8)
        ctk.CTkButton(rr1, text="🧍 ตั้งจุดตัวละครบนจอ", width=170,
                      fg_color="#444444", hover_color="#555555",
                      command=self._pick_char_point).pack(side="left", padx=4)
        rr2 = ctk.CTkFrame(self.aim_red_frame)
        rr2.pack(fill="x", pady=4)
        ctk.CTkLabel(rr2, text="🔭 ระยะซูม", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.aim_scale = ctk.CTkEntry(rr2, width=70, justify="center")
        self.aim_scale.insert(0, "6.0")
        self.aim_scale.pack(side="left")
        ctk.CTkLabel(rr2, text="แผนที่ 1px = ในเกมกี่ px  (ปรับให้เม้าส์ชี้ตรงมอน)").pack(side="left", padx=8)
        ctk.CTkLabel(self.aim_red_frame,
                     text="ตั้งกรอบให้ครอบเฉพาะแผนที่ย่อมุมขวาบน — จุดสีแดง = มอน, กลางแผนที่ = ตัวเรา\n"
                          "ถ้าเม้าส์ชี้เลยหรือไม่ถึงมอน ปรับ 'ระยะซูม' ขึ้น/ลงให้พอดี",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(2, 0))

        # ===== โหมด 📸 จับภาพมอน =====
        self.aim_tpl_frame = ctk.CTkFrame(box, fg_color="transparent")
        tr1 = ctk.CTkFrame(self.aim_tpl_frame)
        tr1.pack(fill="x", pady=4)
        ctk.CTkButton(tr1, text="📸 จับภาพมอน (ชี้กลางตัวมอน 3 วิ)", width=250,
                      fg_color="#444444", hover_color="#555555",
                      command=self._capture_monster).pack(side="left", padx=(12, 8), pady=8)
        ctk.CTkButton(tr1, text="🗑 ล้าง", width=64,
                      fg_color="#444444", hover_color="#555555",
                      command=self._clear_monsters).pack(side="left", padx=4)
        self.aim_count_label = ctk.CTkLabel(tr1, text="", text_color="#888888")
        self.aim_count_label.pack(side="left", padx=8)
        tr2 = ctk.CTkFrame(self.aim_tpl_frame)
        tr2.pack(fill="x", pady=4)
        ctk.CTkLabel(tr2, text="📐 ขนาดภาพ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.aim_cropsize = ctk.CTkEntry(tr2, width=60, justify="center")
        self.aim_cropsize.insert(0, "70")
        self.aim_cropsize.pack(side="left")
        ctk.CTkLabel(tr2, text="px").pack(side="left", padx=(4, 14))
        ctk.CTkLabel(tr2, text="🎯 ความแม่น", font=ctk.CTkFont(size=14)).pack(side="left", padx=(0, 6))
        self.aim_thresh = ctk.CTkEntry(tr2, width=56, justify="center")
        self.aim_thresh.insert(0, "75")
        self.aim_thresh.pack(side="left")
        ctk.CTkLabel(tr2, text="%").pack(side="left", padx=(4, 14))
        ctk.CTkButton(tr2, text="🗺️ กรอบค้นหา", width=120,
                      fg_color="#444444", hover_color="#555555",
                      command=self._pick_aim_region).pack(side="left", padx=4)

        # ===== ร่วมกันทั้งสองโหมด =====
        row_iv = ctk.CTkFrame(box)
        row_iv.pack(fill="x", pady=(6, 4))
        ctk.CTkLabel(row_iv, text="⏱️ เล็งใหม่ทุกๆ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.aim_interval = ctk.CTkEntry(row_iv, width=80, justify="center")
        self.aim_interval.insert(0, "400")
        self.aim_interval.pack(side="left")
        ctk.CTkLabel(row_iv, text="มิลลิวินาที").pack(side="left", padx=8)

        self.aim_status = ctk.CTkLabel(box, text="เลือกวิธีหามอนแล้วกดเริ่ม", text_color=ORANGE, anchor="w")
        self.aim_status.pack(anchor="w", padx=12, pady=(4, 0))

        self.aim_btn = ctk.CTkButton(
            box, text="▶  เริ่มเล็งมอน", height=52,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_aim)
        self.aim_btn.pack(fill="x", pady=(12, 6))
        self._show_aim_mode_frame()

    def _show_aim_mode_frame(self):
        red = self.aim_mode.get().startswith("🔴")
        self.aim_tpl_frame.pack_forget()
        self.aim_red_frame.pack_forget()
        (self.aim_red_frame if red else self.aim_tpl_frame).pack(
            fill="x", after=self.aim_mode.master, pady=(2, 2))

    def _on_aim_mode(self):
        self._show_aim_mode_frame()
        self._save_config()

    def _pick_char_point(self):
        """ตั้งจุดที่ตัวละครยืนบนจอเกม (ใช้เป็นจุดอ้างอิงยิงเม้าส์ไปหามอน)"""
        if self.aim_running.is_set():
            return

        def countdown(n):
            if n > 0:
                self.aim_status.configure(text=f"👉 เอาเม้าส์ไปชี้ที่ตัวละครของคุณบนจอ... {n}",
                                          text_color=ORANGE)
                self.after(1000, countdown, n - 1)
                return
            self.char_point = list(self.mouse_ctl.position)
            self._save_config()
            self.aim_status.configure(
                text=f"✅ ตั้งจุดตัวละครแล้ว: ({self.char_point[0]},{self.char_point[1]})",
                text_color=GREEN)

        countdown(3)

    def _refresh_monster_count(self):
        n = len(self.monster_templates)
        self.aim_count_label.configure(
            text=f"มีภาพมอน {n} แบบ" if n else "ยังไม่มีภาพมอน",
            text_color=GREEN if n else "#888888")

    def _capture_monster(self):
        if self.aim_running.is_set():
            return
        try:
            size = max(20, min(200, int(self.aim_cropsize.get())))
        except ValueError:
            size = 70

        def countdown(n):
            if n > 0:
                self.aim_status.configure(text=f"👉 เอาเม้าส์ไปชี้กลางตัวมอนในเกม... {n}",
                                          text_color=ORANGE)
                self.after(1000, countdown, n - 1)
                return
            x, y = self.mouse_ctl.position
            h = size // 2
            bbox = (x - h, y - h, x + h, y + h)
            try:
                tpl = grab_bgr(bbox)
            except Exception as e:
                self.aim_status.configure(text=f"⚠️ แคปภาพไม่ได้: {e}", text_color=RED)
                return
            self.monster_templates.append(tpl)
            idx = len(self.monster_templates)
            try:
                import cv2
                cv2.imwrite(os.path.join(APP_DIR, f"{MONSTER_FILE_PREFIX}{idx}.png"), tpl)
            except Exception:
                pass
            self._refresh_monster_count()
            self.aim_status.configure(
                text=f"📸 เก็บภาพมอนแบบที่ {idx} แล้ว — จับเพิ่มได้ หรือกดเริ่มเล็งมอนเลย",
                text_color=GREEN)

        countdown(3)

    def _clear_monsters(self):
        if self.aim_running.is_set():
            return
        self.monster_templates = []
        import glob
        for f in glob.glob(os.path.join(APP_DIR, f"{MONSTER_FILE_PREFIX}*.png")):
            try:
                os.remove(f)
            except OSError:
                pass
        self._refresh_monster_count()
        self.aim_status.configure(text="🗑 ล้างภาพมอนทั้งหมดแล้ว", text_color="#888888")

    def _load_monsters(self):
        import glob
        try:
            import cv2
        except ImportError:
            return
        files = sorted(glob.glob(os.path.join(APP_DIR, f"{MONSTER_FILE_PREFIX}*.png")))
        for f in files:
            img = cv2.imread(f, cv2.IMREAD_COLOR)
            if img is not None:
                self.monster_templates.append(img)
        self._refresh_monster_count()
        if self.monster_templates:
            self.aim_status.configure(
                text=f"📂 โหลดภาพมอนเดิม {len(self.monster_templates)} แบบ", text_color="#888888")

    def _pick_aim_region(self):
        if self.aim_running.is_set():
            return

        def countdown(n, step, p1=None):
            which = "ซ้ายบน" if step == 1 else "ขวาล่าง"
            if n > 0:
                self.aim_status.configure(text=f"👉 เอาเม้าส์ชี้มุม{which}ของกรอบค้นหา... {n}",
                                          text_color=ORANGE)
                self.after(1000, countdown, n - 1, step, p1)
                return
            x, y = self.mouse_ctl.position
            if step == 1:
                countdown(3, 2, (int(x), int(y)))
                return
            x1, x2 = sorted((p1[0], int(x)))
            y1, y2 = sorted((p1[1], int(y)))
            if x2 - x1 < 60 or y2 - y1 < 60:
                self.aim_status.configure(text="⚠️ กรอบเล็กไป ลองใหม่", text_color=ORANGE)
                return
            self.aim_region = [x1, y1, x2, y2]
            self._save_config()
            self.aim_status.configure(
                text=f"✅ ตั้งกรอบค้นหาแล้ว {x2 - x1}×{y2 - y1} px", text_color=GREEN)

        countdown(3, 1)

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
            try:
                interval = max(100, int(self.aim_interval.get())) / 1000.0
            except ValueError:
                interval = 0.4
            red_mode = self.aim_mode.get().startswith("🔴")
            if red_mode:
                try:
                    scale = max(0.5, float(self.aim_scale.get()))
                except ValueError:
                    scale = 6.0
                params = ("red", scale)
            else:
                if not self.monster_templates:
                    self.aim_status.configure(text="⚠️ ยังไม่มีภาพมอน — กด 📸 จับภาพมอน ก่อน",
                                              text_color=ORANGE)
                    return
                try:
                    thr = max(30, min(99, int(self.aim_thresh.get()))) / 100.0
                except ValueError:
                    thr = 0.75
                params = ("tpl", thr)
            bg_hwnd = self._bg_target() if self.bg_switch.get() else None
            self.aim_running.set()
            threading.Thread(target=self._aim_loop,
                             args=(interval, params, list(self.aim_region),
                                   list(self.char_point), bg_hwnd),
                             daemon=True).start()
        self._update_aim_ui()

    def _set_aim_status(self, text, color):
        self.after(0, lambda: self.aim_status.configure(text=text, text_color=color))

    def _aim_loop(self, interval, params, region, char_point, bg_hwnd):
        kind = params[0]
        rw = region[2] - region[0]
        rh = region[3] - region[1]
        rcx, rcy = region[0] + rw / 2, region[1] + rh / 2   # กลางกรอบ (พิกัดจอ)
        while self.aim_running.is_set():
            try:
                frame = grab_bgr(region)
                if kind == "red":
                    scale = params[1]
                    dots = find_red_dots(frame)
                    if dots:
                        # จุดแดงใกล้กลางแผนที่(ตัวเรา)สุด = มอนใกล้สุด
                        best = min(dots, key=lambda d: (d[0] - rw / 2) ** 2 + (d[1] - rh / 2) ** 2)
                        # แปลงระยะบนแผนที่ย่อ -> ระยะจริงบนจอ แล้วยิงจากจุดตัวละคร
                        tx = int(char_point[0] + (best[0] - rw / 2) * scale)
                        ty = int(char_point[1] + (best[1] - rh / 2) * scale)
                        self._aim_point(tx, ty, bg_hwnd, f"🎯 เล็งมอน (จุดแดง) ที่ ({tx},{ty})")
                    else:
                        self._set_aim_status("👀 ไม่เจอจุดแดง(มอน)บนแผนที่...", ORANGE)
                else:
                    hits = find_monsters(frame, self.monster_templates, params[1])
                    if hits:
                        best = min(hits, key=lambda h: (h[0] + region[0] - rcx) ** 2
                                   + (h[1] + region[1] - rcy) ** 2)
                        tx, ty = int(best[0] + region[0]), int(best[1] + region[1])
                        self._aim_point(tx, ty, bg_hwnd,
                                        f"🎯 เล็งมอนที่ ({tx},{ty})  แม่น {best[2] * 100:.0f}%")
                    else:
                        self._set_aim_status("👀 ไม่เจอมอนในกรอบ...", ORANGE)
            except _AimStop:
                break
            except Exception as e:
                self._set_aim_status(f"⚠️ {str(e) or type(e).__name__}", RED)
            self._sleep_unless_stopped(self.aim_running, interval)
        self.aim_running.clear()
        self.after(0, self._update_aim_ui)

    def _aim_point(self, tx, ty, bg_hwnd, msg):
        """เอาเม้าส์ (จำลองถ้าเปิดโหมดส่งตรง / จริงถ้าไม่) ไปชี้ที่พิกัดจอ"""
        if bg_hwnd:
            if not _user32.IsWindow(bg_hwnd):
                raise _AimStop
            bg_mouse_move(bg_hwnd, tx, ty)
        else:
            self.mouse_ctl.position = (tx, ty)
        self._set_aim_status(msg, GREEN)

    def _update_aim_ui(self):
        hk = self._hk("aim")
        suffix = f"  ({hk})" if hk and hk != "ยังไม่ตั้ง" else ""
        if self.aim_running.is_set():
            self.aim_btn.configure(text=f"⏹  หยุดเล็งมอน{suffix}", fg_color=RED, hover_color="#c04545")
        else:
            self.aim_btn.configure(text=f"▶  เริ่มเล็งมอน{suffix}", fg_color=GREEN, hover_color="#268c60")
        self._refresh_status()

    # ---- แท็บ 8: ตั้งค่าปุ่มลัด ----
    def _build_hotkey_tab(self, tab):
        box = ctk.CTkFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=8, pady=4)

        ctk.CTkLabel(box, text="ตั้งปุ่มลัดเปิด/ปิดแต่ละฟังก์ชันเองได้ — กดปุ่มด้านขวาแล้วกดปุ่มที่ต้องการ\n"
                              "ใช้ได้ทั้งปุ่มคีย์บอร์ด (รวม Numpad, ปุ่ม Media) และปุ่มเม้าส์ (กลาง / ข้าง X1, X2)",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 10))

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

    def _begin_capture(self, action):
        if self._capturing:
            return
        self._capturing = action
        self.hotkey_btns[action].configure(text="⌨️ กดปุ่มเลย...", fg_color=ORANGE,
                                           hover_color="#c78a2e")
        self.hotkey_hint.configure(
            text="👉 กดปุ่มคีย์บอร์ด หรือคลิกปุ่มเม้าส์ (กลาง/X1/X2) ที่ต้องการ  |  Esc = ยกเลิก",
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

        kl = keyboard.Listener(on_press=on_press)
        ml = mouse.Listener(on_click=on_click)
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
        self._update_play_ui()
        self._update_record_btn()
        labels = {"clicker": "ออโต้คลิก", "spammer": "กดปุ่มรัว", "record": "อัดมาโคร",
                  "play": "เล่นมาโคร", "buff": "กดบัพ", "walk": "เดินออโต้",
                  "anchor": "จุดยืน", "aim": "เล็งมอน", "combo": "ปุ่มรวม"}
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
                  ("เล็งมอน", self.aim_running)]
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
                   "aim": self.aim_running}
        handlers = {"clicker": self.toggle_clicker, "spammer": self.toggle_spammer,
                    "buff": self.toggle_buff, "play": self.toggle_play,
                    "walk": self.toggle_walk, "anchor": self.toggle_anchor,
                    "aim": self.toggle_aim}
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
                    "combo": self.toggle_combo}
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

    def _start_hotkey_listener(self):
        self._hotkeys_kb = keyboard.Listener(on_press=self._on_hotkey_press,
                                             on_release=self._on_hotkey_release)
        self._hotkeys_ms = mouse.Listener(on_click=self._on_hotkey_click)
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
                    ("play", "▶"), ("walk", "🚶"), ("anchor", "📍")]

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
        w, h = 268, 92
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
        self.minsize(700, 620)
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

        row = ctk.CTkFrame(f, fg_color="transparent")
        row.pack(fill="both", expand=True, padx=8, pady=(3, 7))
        handlers = {"clicker": self.toggle_clicker, "spammer": self.toggle_spammer,
                    "buff": self.toggle_buff, "play": self.toggle_play,
                    "walk": self.toggle_walk, "anchor": self.toggle_anchor}
        labels = dict(HOTKEY_ACTIONS)
        self.mini_btns = {}
        for action, icon in self.MINI_ACTIONS:
            b = ctk.CTkButton(row, text=icon, width=36, height=34,
                              font=ctk.CTkFont(size=16),
                              fg_color="#333333", hover_color="#444444",
                              command=handlers[action])
            b.pack(side="left", padx=2, expand=True, fill="x")
            self.mini_btns[action] = b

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
                  "anchor": self.anchor_running.is_set()}
        for action, btn in self.mini_btns.items():
            if states[action]:
                btn.configure(fg_color=GREEN, hover_color="#268c60")
            else:
                btn.configure(fg_color="#333333", hover_color="#444444")
        if self.recording:
            self.mini_status.configure(text="●  อัดมาโคร...", text_color=RED)
        elif any(states.values()):
            icons = " ".join(icon for a, icon in self.MINI_ACTIONS if states[a])
            self.mini_status.configure(text=f"●  {icons}", text_color=GREEN)
        else:
            self.mini_status.configure(text="●  พร้อม", text_color=GRAY)

    # ---------------------------------------------- อัพเดทออนไลน์ ----
    def _check_update_clicked(self):
        self.update_btn.configure(state="disabled")
        self.update_status.configure(text="กำลังตรวจสอบ...", text_color=GRAY)
        threading.Thread(target=self._check_update_worker, args=(True,), daemon=True).start()

    def _auto_check_update(self):
        threading.Thread(target=self._check_update_worker, args=(False,), daemon=True).start()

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
            if manual:
                self.update_status.configure(text="⚠️ เชื่อมต่อไม่ได้ ลองใหม่อีกครั้ง",
                                             text_color=ORANGE)
            return
        if info is None:
            if manual:
                self.update_status.configure(text="✅ เป็นเวอร์ชันล่าสุดแล้ว", text_color=GREEN)
            return
        self.update_status.configure(text=f"🆕 มีเวอร์ชันใหม่ v{info['version']}",
                                     text_color=ORANGE)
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
        base = info.get("source_base", "").rstrip("/") + "/"
        files = info.get("source_files", ["main.py"])
        downloaded = []
        for name in files:
            data = _http_get(base + name, timeout=120)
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
        if "requirements.txt" in files:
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
        """โหมด .exe: ดาวน์โหลด exe ใหม่ แล้วให้สคริปต์สลับไฟล์หลังโปรแกรมปิด"""
        url = info.get("exe_url")
        if not url:
            raise RuntimeError("ไม่พบลิงก์ไฟล์โปรแกรมใน update.json")
        data = _http_get(url, timeout=600)
        exe_name = os.path.basename(sys.executable)
        new_name = exe_name + ".new"
        with open(os.path.join(APP_DIR, new_name), "wb") as f:
            f.write(data)
        # สคริปต์รอโปรแกรมปิดก่อน แล้วค่อยเอาไฟล์ใหม่ทับ เสร็จแล้วเปิดโปรแกรมขึ้นมาใหม่
        bat = os.path.join(APP_DIR, "_easymacro_update.bat")
        pid = os.getpid()
        with open(bat, "w", encoding="utf-8") as f:
            f.write(f"""@echo off
cd /d "%~dp0"
:wait
timeout /t 1 /nobreak >nul
tasklist /fi "PID eq {pid}" 2>nul | find "{pid}" >nul
if not errorlevel 1 goto wait
move /y "{new_name}" "{exe_name}" >nul
start "" "{exe_name}"
(goto) 2>nul & del "%~f0"
""")
        subprocess.Popen(["cmd", "/c", bat], cwd=APP_DIR,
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
                               (self.macro_loops, "macro_loops"),
                               (self.walk_step, "walk_step"),
                               (self.walk_pause, "walk_pause"),
                               (self.anchor_interval, "anchor_interval"),
                               (self.anchor_tol, "anchor_tol"),
                               (self.bg_title, "bg_title"),
                               (self.aim_cropsize, "aim_cropsize"),
                               (self.aim_thresh, "aim_thresh"),
                               (self.aim_interval, "aim_interval"),
                               (self.aim_scale, "aim_scale")):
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
            cp = cfg.get("char_point")
            if isinstance(cp, list) and len(cp) == 2 and all(isinstance(v, int) for v in cp):
                self.char_point = cp
            if cfg.get("aim_mode") in ("🔴 จุดแดงบนแผนที่", "📸 จับภาพมอน"):
                self.aim_mode.set(cfg["aim_mode"])
                self._show_aim_mode_frame()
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
            "macro_loops": self.macro_loops.get(),
            "record_moves": bool(self.record_moves.get()),
            "walk_pattern": self.walk_pattern.get(),
            "walk_step": self.walk_step.get(),
            "walk_pause": self.walk_pause.get(),
            "anchor_region": self.anchor_region,
            "anchor_interval": self.anchor_interval.get(),
            "anchor_tol": self.anchor_tol.get(),
            "aim_region": self.aim_region,
            "char_point": self.char_point,
            "aim_mode": self.aim_mode.get(),
            "aim_scale": self.aim_scale.get(),
            "aim_cropsize": self.aim_cropsize.get(),
            "aim_thresh": self.aim_thresh.get(),
            "aim_interval": self.aim_interval.get(),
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
        self._stop_all_actions()
        self._save_config()
        self.destroy()


if __name__ == "__main__":
    app = EasyMacroApp()
    app.mainloop()
