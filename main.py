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
              🔁 โหมดออกเกมเข้าใหม่: ตายแล้วไม่กดเกิดใหม่ — ออกเกมแล้วล็อกอินกลับ
              → เกิดจุดเดิมเลือดเต็ม บัพแล้วฟาร์มต่อ  เลือกวิธีออกได้ 2 แบบ:
              🚪 ออกจากระบบในเกม (ใหม่ แนะนำ): Esc → ออกจากระบบ → เซิฟ SEA → ตัวละคร
              → เล่นตัวละคร — หาปุ่มจากภาพจอเองทุกขั้น ไม่ต้องอัดมาโคร และสแกนรายชื่อ
              ตัวละครทั้งหมดมาให้เลือกล็อคได้ว่าจะเข้าตัวไหน
              🔌 ปิดเกมเปิดใหม่ (แบบเดิม): ฆ่าโปรเซสเกมแล้วเปิดใหม่ เล่นมาโครที่อัดไว้
              🚀 เกมหาย/หลุดเซิฟ: เปิดเกมใหม่ผ่าน Steam แล้วล็อกอินกลับเอง (แนวโปรเจกต์
              fARMER) — กลับเข้าเกมแล้วเปิดฟังก์ชันที่ติ๊กไว้ต่อให้ (บัพ/กดรัว/เดิน)
              หมายเหตุสำคัญ: ต้องถอยถึง "หน้าเลือกเซิร์ฟเวอร์" แล้วเชื่อมต่อกลับเสมอ
              ถึงจะเกิดจุดเดิมเลือดเต็ม (แค่ออกมาหน้าเลือกตัวละครไม่พอ เซิฟยังถือเซสชันเดิม)

รองรับทุกขนาดหน้าจอ: ค่าที่วัดเป็นพิกเซลทั้งหมด (ขนาดปุ่ม/ไอคอน/แถบเลือด/ระยะบนแผนที่ย่อ)
วัดจากจอ 2560x1440 แล้วย่อ-ขยายตามจอเครื่องที่รันด้วย ui_scale()/scale_len()/scale_area()
ส่วนระยะบน "พิกัดแผนที่ย่อ" ใช้ map_scale(rw) เทียบกรอบมาตรฐาน 320px — จอเล็กแผนที่เล็กตาม
ภาพปุ่มเมนู (cue) เทียบแบบหลายสเกลใน find_cue() และประกาศ DPI-aware ก่อนสร้างหน้าต่าง
(โน้ตบุ๊กตั้งขยายจอ 125-150% ไม่งั้นภาพที่เห็นกับพิกัดที่คลิกคนละระบบกัน)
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

import base64
import ctypes
import ctypes.wintypes
import json
import glob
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


def _make_dpi_aware():
    """บอก Windows ว่าโปรแกรมนี้คิดพิกัดจอเป็น "พิกเซลจริง" — ต้องเรียกก่อนสร้างหน้าต่าง

    สำคัญมากกับโน้ตบุ๊ก: Windows ตั้งขยายจอ (scaling) 125-150% เป็นค่าเริ่มต้นบนจอละเอียดสูง
    โปรแกรมที่ไม่ประกาศบรรทัดนี้จะถูกหลอกว่าจอเล็กกว่าจริง — ภาพที่แคปมาถูกย่อ/เบลอ
    แต่การคลิกเม้าส์ใช้พิกัดจริง = คำนวณจากภาพแล้วคลิกไม่ตรงจุดทั้งหมด (บอทกดมั่ว)
    """
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)   # per-monitor (Win 8.1+)
        return
    except Exception:
        pass
    try:
        ctypes.windll.user32.SetProcessDPIAware()        # Vista+ (ระบบเดียวทั้งจอ)
    except Exception:
        pass


_make_dpi_aware()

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
PROFILE_DIR = os.path.join(APP_DIR, "profiles")   # โปรไฟล์ตั้งค่าแยกตามตัวละคร
MACRO_FILE = os.path.join(APP_DIR, "macro.json")
WARP_MACRO_FILE = os.path.join(APP_DIR, "warp_macro.json")   # มาโครวาร์ปกลับจุดฟาร์ม
CHANNEL_MACRO_FILE = os.path.join(APP_DIR, "channel_macro.json")   # มาโครเปลี่ยนห้อง/แชนแนล
RELOG_MACRO_FILE = os.path.join(APP_DIR, "relog_macro.json")   # มาโครล็อกอิน (เลือกเซิฟ+ตัวละคร)
MONEY_DIGITS_DIR = os.path.join(APP_DIR, "money_digits")   # ต้นแบบเลขเงิน (ที่สอนเพิ่มเอง ทับของที่ติดมา)

# ต้นแบบเลขเงินที่ติดมากับโปรแกรม — สกัดจากภาพ PNG ไม่บีบอัดของจอจริง 3 เครื่อง
# (2026-08-07) ครบ 0-9 และเก็บ "หลายแบบต่อเลข" เพราะแต่ละเครื่องความละเอียดต่างกัน
# ตัวเลขในเกมสูงแค่ ~10-14 พิกเซล เทียบแบบเดียวไม่พอ ต้องมีตัวอย่างของทุกเครื่อง
# ตรวจกับภาพจริงแล้ว: อ่านถูกทั้ง 3 เครื่อง ไม่มีอ่านผิดเลย
MONEY_TPL_B64 = {
    "0": [
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAeElEQVQoFVXBgQ3CMAAEMd/+Qz9EAVW18zPkys+QK1/zCPmaR4h5S8xbmiPXkObINaQ5cg1pjlxDmiPXHM2Ra46G/M3RkL85GvI3R0P+5miOXHM0R645miPXkObINaQ5cg1pjlxDYt4S85Z8zSPkax4hP0Ou/Ay5Pi6TLBW321IeAAAAAElFTkSuQmCC",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAA1ElEQVQoFV3BoXXDAAxF0SfUDcLCbNYJuoHEukRgNyjKBh1G2qATlNnMrBsUqT9HxCf3GiwbZ+uOwbJxtu4YLBtn7wcGy8YTg2Xjid243DmK4VfEGqlgpCPWSAUjHbFGKhjpiDVSwUhHrJEKRjpijVQw0hFrpIKRjlgjFYx0xBqpYKQj1kgFIx2xRioY6Yg1UsFIR6yRCkY6Yo1UMNIRa6SCkY5YIxWMdMRuXO4cxfArn78YLBtn647BsnG27hi8vPL2xfj45ucP48GTEYUYD56MKOQfHSJLo78vk/wAAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAd0lEQVQoFVXBgQnDAAwDMPn/o72ZFEqleBRx4lHEib96BfFXryDUV4T6ilDEKSIUcYpITZya1MSpSU2cmtTEqUlNnJrUxKlJTZya1MSpSU2cmtTEqUlNnJrUxKkJRZwiQhGniFBfEeor4q9eQfzVK4hHESceRZwfIh0sERZAKUUAAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAd0lEQVQoFVXBgQ3CMAAEMd/+Qz9EAVW18zPkys+QK1/zCPmaR4h5S8xbYsg1JIZcQ5oj15DmyDWkIX9zNORvjubINUdz5JqjOXLN0Ry55mjI3xwN+ZujOXINaY5cQ2LINSSGXENi3hLzlnzNI+RrHiE/Q678DLk+JpssFcM3LG4AAAAASUVORK5CYII=",
    ],
    "1": [
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAgElEQVQoFWXBUQ3CAABDwVcfGJmQ4gNbRQhG8DHSj5ES7sTXyUV8nVwEPA7KXATE/JLhcfBLJ/908k9AzPNOxZSAmOediikBx433i4opsWJKrJgSK6bEiimxYkqsmBIrpsSKKbFiSqyYEiumxIopsWJKrJgSK6bEiimxYkqsmPoAs6kiAbC0dX8AAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAfElEQVQoFWXBUQ0CUQADwa0shBQf2CpCMIKPR/pxpIQZ8XW4iK/DRcDjRpmLgJhfMjxu/NLhnw7/dKjnnYopHep5p2JKpt4vKqbEiimxYkqsmBIrpsSKKbFiSqyYEiumxIopsWJKrJgSK6bEiimxYkqsmBIrpsSKKbFi6gO7aCIBXD3F5wAAAABJRU5ErkJggg==",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAfElEQVQoFWXBUQ0CUQADwa0shBQf2CpCMIKPR/pxpIQZ8XW4iK/DRcDjRpmLgJhfMjxu/NLhnw7/dKjnnYopHep5p2JKpt4vKqbEiimxYkqsmBIrpsSKKbFiSqyYEiumxIopsWJKrJgSK6bEiimxYkqsmBIrpsSKKbFi6gO7aCIBXD3F5wAAAABJRU5ErkJggg==",
    ],
    "2": [
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAABAUlEQVQoFWXBIUtDUQCG4ffTYDLMODaw2cRg2YEFDSbRdKagzV/gsGoRDAYXV7QZ9CwJJsuCsFPVP7Bwx5IgY9FwvOfesV28zyMy1hG1ekQiYx1Rq0ckeNqC1SrReAofxwgGDYq8QS80KxR5gwL/eIMC8PpO7mQTxo8oAO0OOWeJ9AA8v5FzlkgUOUskipyF6ReiyFnwBrFQWb4/BG8QC0mNlDeIhaRGyhvETPWTtSXoXv1OEDO1hKjTBkRm53plG7jsj4eAyFhH1OoRidTR3voucPHTHxKJ1N05UX1ETnBa3W/CtMvNhJxg0CA1qjOnA243SH2fMadAmQJlCpQpUPYHhOlCsX/7cc8AAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAA/klEQVQoFWXBIUsDcRzH4c9Xg8mg8biBYLCJwXIDgwaTaPqfgmu+AsUkaBEMBo1XrIL870UsCLdiUN/AwsaSMMeiwnm/29gO73lEyXlMnGJEyXlMnGIEL1uwHGAGY3g/QZBFVHWaCLKIquErgiziH0EWwecz5nQTI8giSGOMdxjB1Tq8JRjvMKLKO4yo8g4jqrzDiLmVxacj+P1GzPVCCp0mYq4XUug0EVPBB6sLkNz8jBBTYQ/zeAGI0u7t0jZw3R50AVFyHhOnGFE43l/bAy6H7S5GFB7OMY0+E4JWcLAD44S7EROCLKLQbzCjQ+43KHydMaOcOuXUKadOOXV/mN4+/F88lgwAAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAA80lEQVQoFWXBPUoDURSG4fcDSxdgwCLCPQtIGTBgO+myhCxgprdJYaGVCDMLyAIs7JLeDWQB94ABCy3cw3jCDfkhzyNImVPmCFLmlDmClDlljr65uiEsFzzNCeaop+ga2ppgjnqKrqGtCeZoTPGzZTjgdYw54syqwhxxZlVhjjiaV9wPMEcctTXBHHHU1gRzxN5kxsOIYI7Yq1sKc8Re3VKYI3aGMyYzwseW5z/ETrWimK4JYqdaUUzXBMF1xeiRsHFeNgRByhRNRyFImaLpKAQpE36/eHunEKRM6BoOBCkTuoYD3XL3SVguOFDPJfVcUs+lf7CMQzYGuH6+AAAAAElFTkSuQmCC",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAA/ElEQVQoFWXBIU4DQRiG4fdLkBwAgUDsHKAS0QTbcRUER8IBZj0GgUGSzEpEffEdyREqIdlJIKlBkIBA4IZ/M5ut6PMImp6JTxhB0zPxCSNoeiY+YbTj6ISXa8z9DV9/zD9QwSSPiQHjMiqY5DExYFxGhd0V32+YGDAuo0J2VDFgXEaF7KhiwLiMLvlNVDFgXEbsxYBxGbEXA8ZlxGi+5GLG0yurH8QoRIxPGDEKEeMTRgzOlsyXGJ8wYrDYUPmEEYPFhsonjOB4wewWs808bDGCpqdqOypB01O1HZXOOV1jPt95fKZSoepaJipUXctEhWp1x0SFQyocUuHQP76eTTYiWz8SAAAAAElFTkSuQmCC",
    ],
    "3": [
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAA50lEQVQoFV3BoXnDMBSF0f9OEBZmJk1QFhj2vICnsFlhUDdQUEfoAhIrzARlFgvzBkHp8yfgOOcIwsyrWBGEmVexIggzbrnTHXGxIggz7jqRRlysCMKMu06kERcrguMX7veH4Yx1XBbETjac2MmGE5vhjHVcFsQmjbhYEZs04mJFrE4J1x2Zbvw9ECvLNH3BiZVlmr7gxCaNNGKTRhqx+RwIB5zYyYYTO9lwgsPAvdBkwwnCTOlpsuEEYab0NNlw+uYwcC801nFZ0JM3saInb2JFH7hToplu/D0QK8s0fcGJlWWavuD+AQ14Q0WHAzaqAAAAAElFTkSuQmCC",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAq0lEQVQoFWXBARHCMBBFwfd9YCTn4+ojFZL6uPpohCCk5MowDbArLh6kZSeJiwdp2UmCozDrhuAozLqhkx/d0MmPbgiOsm68hZMER1k33sJJYhYO3RCzcOiGuD0fDN0Qt+eDoRtiaJWPbQXE0Cof2wqIoVVu3RBDq9y6IWbhJDELJ4lvtQHiW22AmIWTxCycpJN/OvknOAqzbgiOwqwb4uJBWnaSuHiQlp30AnOxMhNVU6W1AAAAAElFTkSuQmCC",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAqklEQVQoFWXBARGDQAxFwfd9FCHER+qDCgEfqQ8iBHxQ7hhmwnRXdB7AsHMRnQcw7FwE60iVhmAdqdLQQfN9A9uLUxo6aL5vYHtxSkNU4ZCGqMIhDVGF04gqnEZU4ZCGqMIhDXGaJ27LBxCneeK2fADReXBLQ3Qe3NIQVTiNqMJpxNM0A+JpmgFRhdOIKpxGB/908E+wjlRpCNaRKg3ReQDDzkV0HsCwc/kBWRYyEyKJYrwAAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAeUlEQVQoFWXBAQ4DIRADscnLyb48XZDQQbHFFJrYxBSa2AQenMoIPDiVUXgpvMTBg0UcPFjEwYNFHDxYxMEDKCMOHkAZMYVNNDGFTTQxhU8ZMYVPGXELTdxCE7fQxC00cQtN3EJTeCm8FP6UUfhTRkxhKbOIKSxllh/d6iYPrk5P0gAAAABJRU5ErkJggg==",
    ],
    "4": [
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAuUlEQVQoFWXBAXHbQBQFwH0wEho1jJiGDOO+aARTRSOBcf06z6QaZzd+TC1a/JhatHh6f/PX17ebFk81sJclnmpgL0ucNh931G6J07TsZYnTtOxlidPUHt7ePbQ4TS1qiBanqUUN0cK2+ePz02GUaKEG9kIN0UIN7IUaomVqsdQQLVOLpYZomdrNsm1uWqbfMv2W6cVxyPRiL5le7CWb/z7uHo5DXNQQLS5qiBYXo0SLixqixUUN0f4Bx2g15zugk9YAAAAASUVORK5CYII=",
    ],
    "5": [
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAA3UlEQVQoFV3BMUoDURSG0e+vrFIIVkK2YD8PXIALeNO4ixS6BbFJYWFrYeObyjVI5iGkEgJp0gVbi6kCwpWbQbiTcwR9Q1QTgr4hqglB3xDVhKBviGpC71yfw+qRfz8fyHBdSyDDdS2BDNe1BDLc+pnR5hOQMbFcADIm3p6GL2ScqAkZ7jDgZmewvkGG61pcyTgZrmtxJeN0gTsMuJJxIioZJ6KScSIqGSeiknEiKhmnO4LbK/h+RcaJmpAxsdts75ExsVwA2uJml8DuF14eAHGUCzDfMxJHuQDzPaM/9bFCsht0pa0AAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAA2UlEQVQoFV3BIVIDQRCG0e9X3AC3rsfhcEjcjENxiuQGuURQnAI3c4MoZFyPi4sLDrV0aquo2X1PYM4odQTmjFJHYM4odQTmjFJHYM4odQTmXBr/DlcE5rTCSGBOK4wE5rTC6zvh40wQmNMKuyOhNILAnFbYHQmlEfTNwxO3zuNE8B/eLmhmI3U0s5E6AnNaYVEzQWBOKyxqJgimL057FjUTxErNBLFSM0Gs1EwQKzUTxErNBH0yyhOHK5rZSB3NbKSOngkvRxb7E+dfxF2uLEojiLtcWZRG+APW1kR7hKQveQAAAABJRU5ErkJggg==",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAA5klEQVQoFV3BIU4DQRiG4fdTpKIOQQjlCPiOR3CAWcMlyAq4Am4FAovAMHsBJAlJJyRVJE3WVNFgEaSpIfnJ3zGzfR7BYk4tBwSLObUc0MD5BF5vTt4ockCG65uzL4ockOH6ZnJJ8fOODNc3VGS4vqEiw/UNFRlu+Uix+gBkjHQtIGPk5eH3ExkHckAGbHcU0yNYXiED2o4iRZwMaDuKFHE6BrY7ihRxopYiTtRSxIlaijhRSxEnainidEvl+gK+n5FxIAdkjKxXwx0yRroW0ICbngLrP3i6B8ReTMBsQyH2YgJmG4p/QXJGssoKb5UAAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAs0lEQVQoFVXBIVJDQRBF0ftsZDz7AMsepveAjEei2QPIaUts1pDY2OggQXaqq2am+p8joDcGc5KA3hjMSQJ6YzAn6Qb7HcP9n583ULDlBgq23EBBOr0z3K+gILlRKEhuFAqSG4WC5EahILlRKEjXI8P5GxRsuYGCLTfQJ9OBdPkCsQSTWIJJLB2en0ii6o0kqt5IYnmBj1eSWIJJLMEklhvsd/z9gqh6ww1E1RtuIKrecIMHC383afwheWkAAAAASUVORK5CYII=",
    ],
    "6": [
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAuUlEQVQoFWXBAZHEIBBFwfd9xAj4CD5ACPGR8QFCImRup5LUUnvd4rFdhKMB4rFdhKMB4qNXvmZGfPTK18wIRmI1M4KRWM2MYCSwwkIwElhhISdYYSEnWGEhB9qxn7xmRg60Yz95zYyc/+T8JydYIZw7QU6wQjh3gpxghVvtgJxghVvtgBxoB6/aATnQDl61A3KCFW61A3KCFW61A4KR+CEYiR+CkVjNjGAkVjMjHtsFFCOIx3YBxQh/0BlAEdwPo4UAAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAqUlEQVQoFWXBAQ3DMAxFwfd5lEgKxDwyIB4Q80iBFIhXK5XWZXfitp2U9wsQt+2kvF+AuHjnh7h454dgNBaC0VgIRoMwHgSjQRgPSkoYD0pKGA9KFseOksWxo+Sfkn9KShhTd0BJCWPqDigpYUzdASUljKk7oKSEMXUHlJQwpu6AkhLG1B1QUsKYugOC0VgIRmMhLt75OnbExTtfx464bSdgQRG37QQsKB9WfjgN9el47AAAAABJRU5ErkJggg==",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAcElEQVQoFV3BgW3DMAAEMd7+Q38jKEDskvmaI0e+5siRj3lKPuYpMW+JeUsMeYohTzHkKYY8NW+heQvNf2n+S3PkGtIcuYY0R645miPXHM2Ra47myDVHDLmGxJBrSMxbYt6Sj/kJ+ZifkK8hV76GXH97lSQZlO92pwAAAABJRU5ErkJggg==",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAsElEQVQoFV3BUZWEMBAAsIyQEwI+ipAaqY/iA4ysj7k38LGwSbi0qWy7Ei5tKtuuBMfi6VwFx+LpXAXH4ulcBcfi6VxFKvvmIVLZNw+R6MNLJPrwEulldER6GR2RfpyrSD/OVaSyb8psSqSyb8psSiT6cJtNiUQfbrMpkejDbTYlEn24zaZEog+32ZRI9OE2mxLpx7mK9ONcBcfia3QEx+JrdIRLm/j7uIVLm/j7uP0DlRtAFflsmFAAAAAASUVORK5CYII=",
    ],
    "7": [
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAvElEQVQoFWXBAY1CMRBF0fu88DVgYacW0FA0rIb5GtbC1AMaqgEL7CNpQhrOEW9R2P2kgmMi3qKw+0kFx0S8RWH3kwqOiX6xyw0bD24Xzid68U0vvunFN7GpwMSmAhObCkxsKjCxqcDEpgITmwpMfGTHjon4yI4dE/GRHTsmYrkGP1f+JvlELD2xNjCx9MTawMTSE2sDE0tPrA1MLD2xNjCx9MTawMTSE2sDE0tPrA1MLD2xNjCx9MTawP4BC484k6QBwU0AAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAmUlEQVQoFWXBAW0DUQxEwbd4Qic2nbZ07NAJHld70llfuhkBFZiggk4QUIEJKugEARWYoIJO0C+8X9gfvF98P6DhScOThidxqsDEqQITpwpMnCowcarAxKkCE6cKTKzhJtZwE2u4iTXY9wNiDdYJYg3WCWIN1gliDWRjYg1kY2INZGPi8gr4gWxMXKKwbExcorBsTFyisGzsH2nDMBAHauRnAAAAAElFTkSuQmCC",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAwUlEQVQoFWXBsVHEMBCG0e8PuZRU7gPcAqTrHghxTA8OLydcp/SgHkillBrMrewZa8bvaeNKG1fauNLGlZzOy0AQPTeC6LkRRM+NIHpuBNFzg98vRM8N8og4vT99vkIeEaeSeMgj4lQSD3lEnEqCZQbEqSRYZkAcnu+83WCZAXFIhbDMgDikAuT68w2IQyrAtBLEIRVgWgmiMSdMK0E05oRpJYjGHPj4y5UgGnNgqOxEYw4MlZ1ozIGhshONOTBUdv+FFDNpJGtlHgAAAABJRU5ErkJggg==",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAtklEQVQoFWXBoW1DQRBF0ftgcKhxenANMZ3pwc0k0Dh0hroH41Bj09Sw0Vvpr770z9HgSIMjDY40sPsVu10wDawTq8A0sE6sAtMZ+3tiFZjYq8DEXgUm9iowsVeBib0KTCxf8PnB7w+IZWCdIJaBdYJYBtYJYhlYJ4hlYJ0gptMZCh4vHt8gpigsGxNTFJaNiSkKy8bEFIVlY2KKwrIxAe9vXG7wgusdE1CBiY2ACkxsBFRgYvMPzNo0gtRrafMAAAAASUVORK5CYII=",
    ],
    "8": [
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAdElEQVQoFVXBgQnDMAAEMd3+Q39jXAiR8jfkyt+QK495hTzmFWK+EvOVGHINiSHXkBhyDYkh15CYI8yRmCPMkTzmFfKYV4j5SsxXYsg1JIZcQ5oj1xzNkWuO5sg1R3PkmiPmKzFfyWNeIY95hfwNufI35PoBlqYoGSrmsg0AAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAvUlEQVQoFWXBUZGEAAxEwTcSsIAFLGAhkXAaVgJaEgtowcJKyNVsUcUH3QIqeHSCgAoenaANjp3vha0L5wc0WCdWgWmwTqwC02CdWAWmwTqxCkyDdWIVmAbrxCowDdaJVWAarBOrwLTBsfO9sHXh/ICACh6dIKCCRydoeNPwpsG+F7dlBQ3WyS0KNFgntyjQYJ3YvrL9gQbrxCowDdaJVWAa7DqxfcU0vGl404btB7fzA+InilsniJ8obp3wD4JzR6MZ3gC4AAAAAElFTkSuQmCC",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAxElEQVQoFV3BQZXDIBQAwPk+tkKCDyIEI/ggPoKQxgdbyiF5nQlfueF1WcJXbnhdluDc3GpBcG5utSCGHz2J4UdPYpiO3dQyPYlhOnZTy/QkBkq1tExPYqBUS8v0JIbp2PH+89GTGKZjx/vPR0+Cc3OrBcG5udWC4Nw89SQ4N089iWE6dlPL9CSG6dhNLdOTGCjV0rIpBkq1tGyKgVItLZtioFRLy6YYfvQkhh89Cc7NU0+Cc/PUk/CVG16XJXzlhtdl+Qesx0wZVJZ/XwAAAABJRU5ErkJggg==",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAv0lEQVQoFWXBUZUDIRBE0Vc+1gj4ACEYwUfjA4RESG9q5mNyknvFpQXWFyYuLbC+MMEuPOYABLvwmANQ8uVUlHw5FSW2OhYNTkWJrY5Fg1NRYqtj0eBUlNjqWDQ4FSW2OvD64+1UlNjqwOuPt1MR7MJjDkCwC485AMEufDoVwS58OhUltjoWDVNiq2PRMCUwJrdomBIYk1s0TAmMyS0apgTG5BYNU/JLyS/BLnw6FcEufDoVcWmB9YWJSwusL+wfHllIFYRnFsoAAAAASUVORK5CYII=",
    ],
    "9": [
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAA+UlEQVQoFV3BIU5DQRCA4X8SDlESDMnsIZrQA3QcR+AA+wznQHR7C0xRnQMgkEjEbEITbAUCUVcm2eSJ930CGszMSQIazMxJAhrMzEnyw82K2fnC5oRcWSgdubJQOrLm7pWPZ4aXNaUjoIEbw3FL6Qho4MZw3FI6Ahq4kZ62PNzifwho4EZqlUFAAzdSqwwCGny/8X5gNzEIaJD2E60yCGiQ9hOtMghokN4PPG4YBDRYENBgQUCDBQENFgQ0WBDQ4PeLdL8ifV4Q0MCN1CqpdAQ0cCO1SiodAQ3cSLuJ84XNCQEN3EitYk4S0MCN1CrmJAEN3EitYk76B+QaVoLbm8jfAAAAAElFTkSuQmCC",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAbklEQVQoFV3BgU0EMAADMd/+Q4cvRYJi58eQKz+GXPmYXyEf8yvEvBLzSgy5hsSQa0gMueaIIdcczZFrjubINUfMEeaKOcJcMf/F/JePeeVjXnkMyWNIHkPyGBLzSswrMX+FmL9Cvs2RK9/myPUFexUkE9GIkWcAAAAASUVORK5CYII=",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAAu0lEQVQoFV3BAZWDMBQAsHwfhxDwQX0UIcUH+AAhwwdH1+2NLQlP44Lu0ISncUF3aMKlZB/7IFxK9rEPgq13tw+CrXe3D+JUrUmTC+JUrUmTC+LENHvLBXFimr3lgjhVa9LkgjhVa9LkgjhVa1ItoypO1ZpUy6gKtt6PYOv9CJeSNWnNBeFSsiatuSB8ywXhWy4Id8uoCnfLqAq23t0+CLbe3T4Itt7HPCHYeh/zhPDy99AdmvDy99Admn9nKzwNCaPcgQAAAABJRU5ErkJggg==",
        "iVBORw0KGgoAAAANSUhEUgAAABQAAAAcCAAAAABEscC8AAAA1klEQVQoFV3BoXXDMABF0fcnyARhFgsL8wbSAp3CYYWdoMxBHSEoTFqkzGJlZYVFys/ROYnjewXDwlqoCIaFtVDRkf2VtVBRYyNU1NgIFTXsp9DFPR+/qGEl0eWIqWEl0eWIqWEl0eWIqWEl0eWIqWEl0eWIqWElYe9vDDtMDSsJmyc6NawkbJ7oBMPChmBY2BDsrzwMO0y8yBETL3LExNN4YDpw+UM8zRMWKuJpnrBQ0RcP4wELFTU2QkWNjVDRERtn7POCff8j7mLGTmc6cRczdjrT3QDpMkAP55e/DgAAAABJRU5ErkJggg==",
    ],
}
STEAM_APPID = "3767850"        # SpiritVale บน Steam — เปิดเกมใหม่ผ่าน steam:// ตอนเกมปิด/หลุดเซิฟ
LOGIN_CHAR_FILE = os.path.join(APP_DIR, "login_char.png")   # ภาพชื่อตัวละครที่ล็อคไว้ใช้ล็อกอินกลับ
LOGIN_SERVER_FILE = os.path.join(APP_DIR, "login_server.png")   # ภาพชื่อเซิฟที่ล็อคไว้ใช้ล็อกอินกลับ

# ================================ ระบบอัพเดทออนไลน์ ================================
APP_VERSION = "1.80.0"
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


def clean_mei_leftovers(keep_minutes=10):
    """ลบโฟลเดอร์ _MEIxxxx ที่ค้างใน TEMP -> คืน (จำนวนที่ลบ, ไบต์ที่คืนมา)

    exe แบบไฟล์เดียวจะแตกไฟล์ (~180MB) ลง %TEMP%\\_MEIxxxx ทุกครั้งที่เปิด แล้วลบ
    ตอนปิดโปรแกรมปกติ — แต่ถ้าโดนบังคับปิด (ตัวอัพเดทใช้ taskkill /f) หรือแตกไฟล์
    ไม่สำเร็จ โฟลเดอร์จะค้าง สะสมหลายกิ๊กจนดิสก์เต็ม แล้วรอบต่อไปแตกไฟล์ไม่ครบ
    = "Failed to load Python DLL" (เจอจริงบนโน้ตบุ๊กผู้ใช้ 2026-08-07: ค้าง 43 โฟลเดอร์
    4.2GB และมีหลายอันขนาด 0 = แตกค้างกลางคัน)

    ข้ามโฟลเดอร์ของโปรเซสที่กำลังรันอยู่เสมอ (ของเราเอง + แอปอื่นที่ไฟล์ถูกล็อกจะลบไม่ผ่าน)
    """
    import shutil
    mine = getattr(sys, "_MEIPASS", None)
    tmp = tempfile.gettempdir()
    cut = time.time() - keep_minutes * 60
    freed = n = 0
    try:
        names = os.listdir(tmp)
    except OSError:
        return 0, 0
    for name in names:
        if not name.startswith("_MEI"):
            continue
        p = os.path.join(tmp, name)
        if not os.path.isdir(p) or (mine and os.path.normcase(p) == os.path.normcase(mine)):
            continue
        try:
            if os.path.getmtime(p) > cut:
                continue                  # เพิ่งสร้าง อาจเป็นของโปรเซสที่กำลังเปิดอยู่
            size = sum(os.path.getsize(os.path.join(r, f))
                       for r, _d, fs in os.walk(p) for f in fs)
            shutil.rmtree(p, ignore_errors=True)
            if not os.path.exists(p):
                n += 1
                freed += size
        except OSError:
            continue                      # ถูกล็อกอยู่ = ของที่ใช้งานจริง ปล่อยไว้
    return n, freed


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
    # "record"/"play" (มาโคร) กับ "heal" (ฮีล) ถอดออกตามคำสั่งผู้ใช้ 2026-08-01
    ("buff", "⏰ กดบัพ"),
    ("walk", "🚶 เดินออโต้"),
    # "aim" (🤖 บอท) กับ "grabmon" (เก็บรูปมอน) ถอดออกจากทุกหน้าจอ 2026-08-01
    # ตามคำสั่งผู้ใช้ — ฟีเจอร์บอทใช้จริงไม่ได้ (ดู _dispatch_hotkey ที่กันปุ่มค้างด้วย)
    ("revive", "☠️ ตายเกิดใหม่"),
    ("wasdpad", "🕹 คุมเอง (WASD→จอย)"),
    ("combo", "🎛 ปุ่มรวม"),
]
DEFAULT_HOTKEYS = {"clicker": "key:f6", "spammer": "key:f7", "record": "key:f8",
                   "play": "key:f9", "buff": "key:f10", "walk": "key:f11",
                   "anchor": "key:f12", "aim": None, "point": None, "revive": None,
                   "wasdpad": None,
                   "heal": None, "grabmon": "key:f4", "combo": None}

# ฟังก์ชันที่ปุ่มรวมเลือกควบคุมได้ (action -> ชื่อสั้นบนช่องติ๊ก)
COMBO_CHOICES = [("clicker", "คลิก"), ("spammer", "กดรัว"), ("buff", "บัพ"),
                 ("walk", "เดิน"), ("revive", "เกิดใหม่")]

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
    # เดินเป็นรูปตัวอักษร A-Z: เลือกตัวอักษรได้ในช่อง "ตัวอักษร" (ดู LETTER_WALKS)
    "🔤 ตัวอักษร A-Z": "letter",
    # เดินเข้าหาจุดแดง (มอน) บนแผนที่ แล้วกลับมายืนจุดเดิมเมื่อมอนตาย — ไม่ยุ่งกับการตี
    # ผู้ใช้ขอ 2026-08-01: หามอนแล้วไม่ต้องเดินกลับจุดเดิม — ไล่ต่อไปเรื่อยๆ
    "🎯 หามอนไปเรื่อยๆ": "chase",
    # "🤝 ตามเพื่อน" ถูกถอดออกจากเมนูตามคำขอผู้ใช้ 2026-08-01 (ทดลองจริงแล้ว
    # จุดฟ้าบนแผนที่แยกเพื่อน/มิเนียน/ผู้เล่นอื่นไม่ได้นิ่งพอ) — โค้ดลูป
    # _walk_follow_loop ยังอยู่ครบ ใส่บรรทัดนี้กลับเมื่อไหร่ก็ใช้ได้อีก
}

# วิธีสั่งเดินของแท็บ "เดิน+จุดยืน" — เลือกแยกจากแท็บบอทได้ (ผู้ใช้ขอ 2026-07-28:
# เดิมต้องไปเปิดสวิตช์โหมดจอยที่แท็บบอทอย่างเดียว จะเดินด้วยจอยเฉยๆ ไม่ได้)
WALK_INPUTS = ("⌨️ คีย์บอร์ด", "🎮 จอย")   # ตัวเลือก "ตามแท็บบอท" ถอดพร้อมฟีเจอร์บอท

# เซิฟเวอร์ของ SpiritVale — เหมือนกันทุกคน ทุกเครื่อง (เรียงตามลำดับในหน้าเลือกเซิฟ)
# ใส่ไว้ในโปรแกรมเลย จะได้เลือกได้ทันทีโดยไม่ต้องออกไปสแกนหน้าเลือกเซิฟก่อน
SERVERS = ("Southeast Asia (SEA)", "Oceania (OCE)", "Europe (EU)",
           "North America (NA)", "South America (SA)")
# แชนแนลต่อแมพไม่เท่ากัน (บางแมพ 4 บางแมพมากกว่า) — เผื่อให้เลือกได้ถึง 20
CHANNELS = tuple(str(i) for i in range(1, 21))

# เส้นทางเดินรูปตัวอักษร A-Z — แต่ละช่วงคือปุ่มที่กดค้างพร้อมกัน 1 ก้าว
# ลากเป็นเส้นต่อเนื่องเหมือนเขียนตัวอักษร (ยกปากกาไม่ได้ ตัวที่ต้องยกจะเดินย้อนกลับแทน)
_U, _D, _L, _R = ("w",), ("s",), ("a",), ("d",)
_UR, _UL, _DR, _DL = ("w", "d"), ("w", "a"), ("s", "d"), ("s", "a")
LETTER_WALKS = {
    "A": [_UR, _UR, _DR, _DR, _UL, _L, _R, _DR],
    "B": [_U, _U, _DR, _D, _L, _DR, _D, _L],
    "C": [_UR, _U, _UL, _L, _DL, _D, _DR, _R],
    "D": [_U, _U, _DR, _D, _D, _L, _L],
    "E": [_U, _U, _R, _R, _L, _L, _D, _R, _L, _D, _R, _R],
    "F": [_U, _U, _R, _R, _L, _L, _D, _R, _L, _U],
    "G": [_UR, _U, _UL, _L, _DL, _D, _DR, _R, _U, _L],
    "H": [_U, _U, _D, _R, _R, _U, _D, _D],
    "I": [_R, _R, _L, _U, _U, _L, _R, _R],
    "J": [_R, _R, _L, _D, _D, _DL, _L, _UL],
    "K": [_U, _U, _DR, _DR, _UR, _UR],
    "L": [_U, _U, _D, _D, _R, _R],
    "M": [_U, _U, _DR, _UR, _D, _D],
    "N": [_U, _U, _DR, _DR, _U, _U],
    "O": [_U, _UR, _R, _DR, _D, _DL, _L, _UL],
    "P": [_U, _U, _R, _DR, _DL, _L, _D, _D],
    "Q": [_U, _UR, _R, _DR, _D, _DL, _L, _UL, _R, _DR],
    "R": [_U, _U, _R, _DR, _DL, _L, _DR, _DR],
    "S": [_R, _R, _UL, _UL, _UR, _UR, _L, _L],
    "T": [_R, _R, _L, _U, _U, _D, _D],
    "U": [_U, _U, _D, _D, _R, _R, _U, _U],
    "V": [_U, _U, _DR, _DR, _UR, _UR],
    "W": [_U, _U, _DR, _UR, _DR, _UR],
    "X": [_UR, _UR, _DL, _DL, _R, _R, _UL, _UL],
    "Y": [_UR, _UR, _DL, _UL, _UL],
    "Z": [_R, _R, _DL, _DL, _R, _R],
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


def _minimap_shift_conf(ref, cur):
    """เหมือน _minimap_shift แต่คืน (dx, dy, ความมั่นใจ) ด้วย

    ความมั่นใจ = ความแหลมของยอด correlation (ยอด/ค่าเฉลี่ย) — วัดจากจอจริง 2026-07-30:
    ภาพจุดเดียวกัน ~544, ภาพคนละที่ ~13 แยกกันชัด ใช้ตัดสินได้ว่า "ผลเทียบเชื่อได้ไหม"
    (ตัว _minimap_shift เดิมคืนตำแหน่งยอดเสมอแม้ภาพไม่เกี่ยวกันเลย = ค่าขยะ)"""
    import numpy as np
    a = np.asarray(ref, dtype=float).copy()
    b = np.asarray(cur, dtype=float).copy()
    h, w = a.shape
    m = max(6, min(h, w) // 8)
    cy, cx = h // 2, w // 2
    a[cy - m:cy + m, cx - m:cx + m] = a.mean()
    b[cy - m:cy + m, cx - m:cx + m] = b.mean()
    win = np.outer(np.hanning(h), np.hanning(w))
    fa = np.fft.fft2((a - a.mean()) * win)
    fb = np.fft.fft2((b - b.mean()) * win)
    r = fb * np.conj(fa)
    corr = np.abs(np.fft.ifft2(r / (np.abs(r) + 1e-9)))
    dy, dx = np.unravel_index(int(np.argmax(corr)), corr.shape)
    conf = float(corr.max() / (corr.mean() + 1e-9))
    if dy > h // 2:
        dy -= h
    if dx > w // 2:
        dx -= w
    return int(dx), int(dy), conf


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

# ==================== กันเม้าส์เบิ้ล (เม้าส์สวิตช์เสื่อม) ====================
# เม้าส์ที่เสียจะเด้งคลิกซ้ำเองเร็วมาก (ห่างกันแค่ ~10-60ms) — ดักด้วยฮุคเม้าส์
# ระดับล่างทั้งเครื่อง (WH_MOUSE_LL) แล้วกลืนคลิกที่มาถี่เกินเกณฑ์ทิ้ง
# คลิกที่โปรแกรมยิงเอง (SendInput มีธง injected) ปล่อยผ่านเสมอ — มาโครไม่โดนบล็อก
WH_MOUSE_LL = 14
LLMHF_INJECTED = 0x01
_DEB_DOWN = {0x0201: "left", 0x0204: "right"}   # WM_LBUTTONDOWN / WM_RBUTTONDOWN
_DEB_UP = {0x0202: "left", 0x0205: "right"}     # WM_LBUTTONUP / WM_RBUTTONUP
_LRESULT = ctypes.c_ssize_t
_HOOKPROC = ctypes.WINFUNCTYPE(_LRESULT, ctypes.c_int,
                               ctypes.wintypes.WPARAM, ctypes.wintypes.LPARAM)
# บน 64-bit ห้ามปล่อย restype เป็น int — HHOOK จะโดนตัดเหลือ 32 บิตแล้วปลดฮุคไม่ได้
_user32.SetWindowsHookExW.restype = ctypes.c_void_p
_user32.CallNextHookEx.restype = _LRESULT
_user32.CallNextHookEx.argtypes = [ctypes.c_void_p, ctypes.c_int,
                                   ctypes.wintypes.WPARAM, ctypes.wintypes.LPARAM]
_user32.UnhookWindowsHookEx.argtypes = [ctypes.c_void_p]
_user32.SetTimer.restype = ctypes.c_size_t
_user32.GetForegroundWindow.restype = ctypes.c_void_p


class MSLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [("pt", ctypes.wintypes.POINT),
                ("mouseData", ctypes.wintypes.DWORD),
                ("flags", ctypes.wintypes.DWORD),
                ("time", ctypes.wintypes.DWORD),
                ("dwExtraInfo", ctypes.c_size_t)]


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
    # ขนาด/ระยะแพทช์วัดจากจอ 2560x1440 — ย่อตามจอเครื่องนี้ ไม่งั้นบนโน้ตบุ๊กแพทช์
    # ตกนอกจอ (พิกัดติดลบ) แคปได้ภาพผิด ค่าจูนเล็งเพี้ยนทั้งระบบ
    sw_, sh_ = _user32.GetSystemMetrics(0), _user32.GetSystemMetrics(1)
    s_ = ui_scale(sh_)
    P = max(60, int(170 * s_))
    offs = tuple((int(dx * s_), int(dy * s_))
                 for dx, dy in ((-520, 0), (520, 0), (0, -380)))   # ซ้าย/ขวา/เหนือตัวละคร
    boxes = [(max(0, center[0] + dx - P), max(0, center[1] + dy - P),
              min(sw_, center[0] + dx + P), min(sh_, center[1] + dy + P))
             for dx, dy in offs]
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
                if 6 * s_ <= slen <= 260 * s_ and 1.5 <= slen / mvlen <= 40:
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
                low = buf.value.lower()
                # กันจับหน้าต่างเครื่องมืออื่นที่มีชื่อเกมปนอยู่ (เช่น 'fARMER — SpiritVale
                # Assistant') — ไม่ใช่เกมจริง เผลอส่งคีย์/เช็คว่าเกมยังเปิดผิดตัว
                if (title_part.lower() in low
                        and "assistant" not in low and "farmer" not in low):
                    pid = ctypes.wintypes.DWORD()
                    _user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
                    if pid.value != my_pid:
                        result.append((hwnd, buf.value))
        return True

    _user32.EnumWindows(cb, 0)
    # ชื่อตรงเป๊ะมาก่อนชื่อที่แค่มีคำปน — ให้ [0] เป็นหน้าต่างเกมจริงเสมอ
    result.sort(key=lambda w: 0 if w[1].strip().lower() == title_part.strip().lower() else 1)
    return result


def get_hwnd_exe(hwnd):
    """หา path ไฟล์ .exe ของโปรเซสเจ้าของหน้าต่างนี้ (ไว้เปิดเกมใหม่หลังปิด) หรือ None"""
    pid = ctypes.wintypes.DWORD()
    _user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    if not pid.value:
        return None
    k32 = ctypes.windll.kernel32
    h = k32.OpenProcess(0x1000, False, pid.value)   # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return None
    try:
        buf = ctypes.create_unicode_buffer(1024)
        size = ctypes.wintypes.DWORD(1024)
        if k32.QueryFullProcessImageNameW(h, 0, buf, ctypes.byref(size)):
            return buf.value
        return None
    finally:
        k32.CloseHandle(h)


def kill_hwnd_process(hwnd):
    """ปิดโปรเซสเจ้าของหน้าต่างทันที (force close) — ตัดการเชื่อมต่อเกมก่อนเซิฟบันทึกการตาย"""
    pid = ctypes.wintypes.DWORD()
    _user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
    if not pid.value:
        return False
    k32 = ctypes.windll.kernel32
    h = k32.OpenProcess(0x0001, False, pid.value)   # PROCESS_TERMINATE
    if not h:
        return False
    try:
        return bool(k32.TerminateProcess(h, 0))
    finally:
        k32.CloseHandle(h)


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
    """แคปหน้าจอในกรอบที่กำหนด คืนเป็นภาพ BGR (numpy) สำหรับ OpenCV

    ลองซ้ำเมื่อ Windows ไม่ให้แคปชั่วคราว — เกิดได้จริงตอนฟาร์มยาว: จอล็อก/จอหลับ,
    ไดรเวอร์จอรีเซ็ตตอนเกมสลับ fullscreen, หน้ายืนยันสิทธิ์ของ Windows บังจอ
    (เจอปัญหาจริง: พลาดครั้งเดียวทำให้ลูปเฝ้าตายจบเงียบทั้งคืน)"""
    from PIL import ImageGrab
    import numpy as np
    last = None
    for i in range(3):
        try:
            img = ImageGrab.grab(bbox=tuple(bbox))
            return np.array(img)[:, :, ::-1].copy()   # RGB -> BGR
        except Exception as e:
            last = e
            time.sleep(0.2 * (i + 1))
    raise last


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


FOLLOW_NAME_FILE = os.path.join(APP_DIR, "follow_name.png")   # ภาพชื่อเพื่อนที่เลือกตาม
AUTO_MON_DIR = os.path.join(APP_DIR, "auto_monsters")   # รูปมอนที่บอทเรียนเองระหว่างฟาร์ม
STUCK_SHOT_DIR = os.path.join(APP_DIR, "stuck_shots")   # ภาพจอตอนบอทหาปุ่มไม่เจอ


class PadController:
    """จอย Xbox เสมือน — ให้บอทเล่นเกมแบบ "ใช้จอย" แทนเม้าส์+คีย์บอร์ด

    ทำไมถึงดีกว่า (วัดจากเกมจริง 2026-07-28): SpiritVale มี **auto-aim ในตัว**
    เมื่อเล่นด้วยจอย — เดินเข้าใกล้มอนแล้วกดสกิล เกมเล็งเป้าให้เอง
    ทดสอบแล้ว: หันหน้าหามอนด้วยสติ๊กขวาก่อนกดสกิล = โดนมอน 25/26 ครั้ง (96%)
    เทียบกับระบบเล็งเม้าส์เดิมที่ต้องจูนเมทริกซ์เอง + แย่งเม้าส์กับผู้ใช้

    ต้องมีไดรเวอร์ ViGEmBus ในเครื่อง (ตัวติดตั้งแถมมากับไลบรารี vgamepad)
    ไม่มี = โหมดนี้ปิดตัวเองเงียบๆ ระบบเดิมยังทำงานปกติ
    """

    def __init__(self):
        self.pad = None
        self.err = None
        self._btn = None

    def _open(self):
        import vgamepad as vg
        self.pad = vg.VX360Gamepad()
        self._btn = vg.XUSB_BUTTON
        time.sleep(0.6)   # ให้ Windows/เกมรู้จักจอยใหม่ก่อนใช้งาน

    @staticmethod
    def driver_installer():
        """ไฟล์ติดตั้งไดรเวอร์จอยที่แถมมากับโปรแกรม (อยู่ข้างๆ .exe หรือในตัว .exe)"""
        names = ("ViGEmBusSetup.exe",)
        roots = [APP_DIR, getattr(sys, "_MEIPASS", APP_DIR)]
        for r in roots:
            for n in names:
                p = os.path.join(r, n)
                if os.path.isfile(p):
                    return p
        return None

    def install_driver(self, on_log=None):
        """ติดตั้งไดรเวอร์จอยให้เอง (ไฟล์ติดตั้งแถมมาในโปรแกรมแล้ว)

        Windows บังคับว่าไดรเวอร์ระดับเคอร์เนลต้องติดตั้งจริงและต้องได้รับอนุญาต —
        ฝังไว้ใน .exe แล้วใช้เลยไม่ได้ตามกฎของ Windows แต่ผู้ใช้ไม่ต้องไปหาโหลดเอง
        แค่กด "ใช่" ตอน Windows ถามครั้งเดียว  คืน True ถ้าติดตั้งสำเร็จ"""
        exe = self.driver_installer()
        if not exe:
            self.err = "ไม่พบไฟล์ติดตั้งไดรเวอร์ที่แถมมากับโปรแกรม"
            return False
        if on_log:
            on_log("📦 กำลังติดตั้งไดรเวอร์จอย — กด 'ใช่' ตอน Windows ถามด้วยนะ")
        try:
            import subprocess
            subprocess.run(
                ["powershell", "-NoProfile", "-Command",
                 f"Start-Process -FilePath '{exe}' -ArgumentList '/quiet','/norestart' "
                 f"-Verb RunAs -Wait"],
                check=False, timeout=300,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        except Exception as e:
            self.err = f"ติดตั้งไดรเวอร์ไม่สำเร็จ: {str(e) or type(e).__name__}"
            return False
        for _ in range(10):   # รอ Windows ลงทะเบียนไดรเวอร์เสร็จ
            if os.path.isfile(r"C:\Windows\System32\drivers\ViGEmBus.sys"):
                time.sleep(1.5)
                return True
            time.sleep(1.0)
        self.err = "ติดตั้งไดรเวอร์แล้วแต่ยังไม่เห็นในระบบ (กด 'ใช่' หรือยัง?)"
        return False

    def start(self, auto_install=True, on_log=None):
        """เปิดจอยเสมือน — คืน True ถ้าพร้อมใช้ (ต้องเรียกก่อนสั่งงาน)

        ยังไม่มีไดรเวอร์ = ติดตั้งให้เองจากไฟล์ที่แถมมา แล้วลองเปิดใหม่"""
        if self.pad is not None:
            return True
        try:
            self._open()
            return True
        except Exception as e:
            self.err = str(e) or type(e).__name__
            self.pad = None
        if auto_install and self.install_driver(on_log):
            try:
                self._open()
                return True
            except Exception as e:
                self.err = str(e) or type(e).__name__
                self.pad = None
        return False

    def stop(self):
        if self.pad is not None:
            try:
                self.pad.reset()
                self.pad.update()
            except Exception:
                pass
        self.pad = None

    # ปุ่มที่ผูกสกิลได้ (ชื่อที่โชว์ให้ผู้ใช้เลือก -> ชื่อปุ่มจริงของ XInput)
    BUTTONS = [("RB", "RIGHT_SHOULDER"), ("LB", "LEFT_SHOULDER"),
               ("A", "A"), ("B", "B"), ("X", "X"), ("Y", "Y"),
               ("ลูกศรขึ้น", "DPAD_UP"), ("ลูกศรลง", "DPAD_DOWN"),
               ("ลูกศรซ้าย", "DPAD_LEFT"), ("ลูกศรขวา", "DPAD_RIGHT")]

    def _b(self, name):
        return getattr(self._btn, f"XUSB_GAMEPAD_{name}")

    def press(self, name, hold=0.1):
        """กดปุ่มจอย 1 ครั้ง (ชื่อปุ่มตาม BUTTONS หรือ 'LT'/'RT' = ไกหลัง)"""
        if self.pad is None:
            return
        if name in ("LT", "RT"):
            f = (self.pad.left_trigger_float if name == "LT"
                 else self.pad.right_trigger_float)
            f(value_float=1.0)
            self.pad.update()
            time.sleep(hold)
            f(value_float=0.0)
            self.pad.update()
            return
        b = self._b(name)
        self.pad.press_button(button=b)
        self.pad.update()
        time.sleep(hold)
        self.pad.release_button(button=b)
        self.pad.update()

    def moving(self, within=0.6):
        """สติ๊กเพิ่งถูกดันภายในกี่วิที่ผ่านมาไหม (ไว้บอกว่ากำลังสั่งเดินอยู่จริง)"""
        return self.pad is not None and (time.time() - getattr(self, "last_move_t", 0.0)) < within

    def move(self, dx, dy):
        """สั่งเดินไปทิศ (dx, dy) บนพิกัดแผนที่ — สติ๊กอนาล็อกได้ทุกองศา
        (คีย์บอร์ด WASD ได้แค่ 8 ทิศ) ค่า 0,0 = หยุดเดิน"""
        if self.pad is None:
            return
        n = (dx * dx + dy * dy) ** 0.5
        if n > 0.05:
            self.last_move_t = time.time()
        if n < 1e-6:
            self.pad.left_joystick_float(x_value_float=0.0, y_value_float=0.0)
        else:
            # แกน y ของแผนที่ชี้ลง แต่สติ๊กชี้ขึ้น — กลับด้านให้ตรงกัน
            self.pad.left_joystick_float(x_value_float=max(-1.0, min(1.0, dx / n)),
                                         y_value_float=max(-1.0, min(1.0, -dy / n)))
        self.pad.update()

    def tune_walk_by_map(self, grab_map, secs=1.2):
        """จูนทิศสติ๊กโดยวัดจาก "พื้นหลังแผนที่เลื่อน" — ใช้ได้กับเกมที่ตัวเราอยู่กลางเฟรมเสมอ

        ของเดิม (tune_walk) วัดจากตำแหน่งวงตัวเราบนแผนที่ แต่เกมนี้แผนที่เลื่อนตามตัวเรา
        วงเราจึงอยู่กลางตลอด ขยับ 0px ทุกครั้ง = จูนไม่เคยสำเร็จเลยสักครั้ง
        (เจอต้นตอ 2026-07-30 หลังไล่บั๊ก "เดินผิดทิศ" มาหลายรอบ)"""
        out = {}
        for axis, (sx, sy) in (("x", (1.0, 0.0)), ("y", (0.0, 1.0))):
            h = HomeTracker()
            h.update(grab_map())
            t0 = time.time()
            while time.time() - t0 < secs:
                self.move(sx, sy)
                time.sleep(0.4)
                h.update(grab_map())
            self.move(0, 0)
            time.sleep(0.4)
            h.update(grab_map())
            if h.dist() < 8:
                return None      # ไม่ขยับ (ติดกำแพง/เกมไม่รับจอย) — จูนไม่ได้
            out[axis] = (h.dx, h.dy)
        return {"ex": out["x"], "ey": out["y"]}

    def tune_walk(self, grab_pdot, secs=1.0):
        """จูนทิศสติ๊ก: ดันสติ๊กไปขวา/ลง แล้ววัดว่าตัวละครเลื่อนบนแผนที่ไปทางไหน

        ทิศสติ๊กไม่ตรงกับทิศ WASD (วัดจริง: ใช้ค่าจูนของ WASD กับสติ๊กเพี้ยน 38-71°)
        เพราะสติ๊กเดินอิงมุมกล้อง — ต้องวัดของสติ๊กเอง คืน dict ค่าจูน หรือ None"""
        out = {}
        for axis, (sx, sy) in (("x", (1.0, 0.0)), ("y", (0.0, 1.0))):
            p0 = grab_pdot()
            self.move(sx, sy)
            time.sleep(secs)
            self.move(0, 0)
            time.sleep(0.5)
            p1 = grab_pdot()
            if not p0 or not p1:
                return None
            dx, dy = p1[0] - p0[0], p1[1] - p0[1]
            if (dx * dx + dy * dy) ** 0.5 < 3:
                return None   # แทบไม่ขยับ (ติดกำแพง/เกมไม่รับจอย) — จูนไม่ได้
            out[axis] = (dx, dy)
        return {"ex": out["x"], "ey": out["y"]}

    @staticmethod
    def vec_from_cal(pad_cal, dx, dy):
        """ทิศบนแผนที่ -> แรงดันสติ๊กแต่ละแกน (ฉายลงแกนที่วัดมาจากการจูน)"""
        n = (dx * dx + dy * dy) ** 0.5
        if n < 1e-6:
            return 0.0, 0.0
        ux, uy = dx / n, dy / n
        ex, ey = pad_cal["ex"], pad_cal["ey"]
        em = (ex[0] ** 2 + ex[1] ** 2) ** 0.5 or 1.0
        eym = (ey[0] ** 2 + ey[1] ** 2) ** 0.5 or 1.0
        return ((ex[0] * ux + ex[1] * uy) / em,
                (ey[0] * ux + ey[1] * uy) / eym)

    def face(self, dx, dy, secs=0.18):
        """หันหน้า/เล็งไปทางนั้นด้วยสติ๊กขวา แล้วปล่อย — ตัวช่วยให้ auto-aim ของเกม
        ล็อกเป้าถูกตัว (ทดสอบแล้วช่วยให้อัตราโดนขึ้นจาก 20% เป็น 96%)"""
        if self.pad is None:
            return
        n = (dx * dx + dy * dy) ** 0.5 or 1
        self.pad.right_joystick_float(x_value_float=max(-1.0, min(1.0, dx / n)),
                                      y_value_float=max(-1.0, min(1.0, -dy / n)))
        self.pad.update()
        time.sleep(secs)
        self.pad.right_joystick_float(x_value_float=0.0, y_value_float=0.0)
        self.pad.update()


class MonsterLearner:
    """เรียน 'รูปมอนในแมพนี้' จากจอเองระหว่างฟาร์ม แล้วใช้เล็งให้ตรงตัวมอน

    แนวคิดจากโปรเจกต์ fARMER (เทียบภาพมอนหาตำแหน่งบนจอ) แต่ตรงนั้นต้องครอปรูปมอน
    เองทีละแมพ — ที่นี่ทำอัตโนมัติได้เพราะมี 'ครู' ที่ fARMER ไม่มี: หลอดเลือดมอน
    เป้าหมาย (แถบแดงกลางบนจอ) ขึ้นเมื่อเม้าส์ชี้โดนตัวมอนจริงเท่านั้น จังหวะนั้น
    ภาพรอบเม้าส์คือรูปมอนตัวจริงของแมพนี้ — เก็บไว้เป็นต้นแบบ

    ได้อะไร: จุดที่ฉายจากแผนที่ย่อเป็นแค่ตำแหน่ง 'หยาบ' (กล้อง 3D ซูม/เอียงตลอด)
    เดิมชดเชยด้วยการจับ 'ก้อนที่ขยับ' ซึ่งติดเอฟเฟกต์สกิล/ผู้เล่นอื่นได้ พอมีรูปมอน
    จริงก็เล็งเข้าตัวมอนได้ตรงกว่ามาก  เปลี่ยนแมพ = มอนคนละตัว รูปเก่าเลิกแมตช์
    ระบบทิ้งเองแล้วเรียนใหม่ภายในไม่กี่ครั้งที่ตี (ไม่ต้องตั้งค่าอะไรเลย)
    """

    def __init__(self, max_n=8, ttl=180.0, thresh=0.62):
        self.max_n = max_n        # เก็บรูปพร้อมใช้กี่แบบ (มากไป = เทียบภาพช้า)
        self.ttl = ttl            # รูปที่ไม่ได้ใช้เกินกี่วิ = ของแมพเก่า ทิ้งได้
        self.thresh = thresh      # คะแนนเทียบภาพขั้นต่ำที่ถือว่าเจอตัวมอน
        self.items = []           # [{"img","hits","last","born"}]
        self.learned = 0          # นับรูปที่เรียนมาทั้งหมด (ไว้โชว์ให้ผู้ใช้ดู)
        self.saved = 0            # บันทึกลงไฟล์ไปแล้วกี่รูป

    def size(self):
        return len(self.items)

    def clear(self):
        self.items = []
        self.learned = 0

    def learn(self, frame_bgr, org, pt, half=None, save=False, box=None, manual=False):
        """เก็บภาพรอบจุด pt (พิกัดจอ) จากภาพ frame_bgr ที่มุมซ้ายบนอยู่ที่ org

        box = กรอบตัวมอนในภาพ (x1,y1,x2,y2) ถ้ารู้ — ครอปตามตัวจริงดีกว่ากรอบตายตัว
        เพราะกรอบตายตัวติดพื้นมาเยอะจนไปแมตช์พื้นที่อื่นทั้งแมพ (เจอจากทดสอบจริง)
        เรียกเมื่อ 'ยืนยันแล้วว่ากำลังตีมอนอยู่' เท่านั้น คืน True ถ้าเก็บรูปใหม่จริง"""
        import cv2
        import numpy as np
        h, w = frame_bgr.shape[:2]
        if box is not None:
            bx1, by1, bx2, by2 = (int(v) for v in box)
            bw, bh = bx2 - bx1, by2 - by1
            lo, hi = scale_len(26), scale_len(190)
            if not (lo <= bw <= hi and lo <= bh <= hi):
                return False   # ก้อนเล็ก/ใหญ่ผิดขนาดตัวมอน (เศษเอฟเฟกต์/ฉากทั้งแถบ)
            pad = int(max(bw, bh) * 0.18)
            x1, y1 = max(0, bx1 - pad), max(0, by1 - pad)
            x2, y2 = min(w, bx2 + pad), min(h, by2 + pad)
        else:
            if half is None:
                half = max(24, int(scale_len(48)))
            x = int(pt[0] - org[0])
            y = int(pt[1] - org[1])
            x1, y1 = max(0, x - half), max(0, y - half)
            x2, y2 = min(w, x + half), min(h, y + half)
            if x2 - x1 < half or y2 - y1 < half:
                return False   # ตกขอบภาพ ครอปได้ไม่ครบตัว
        if x2 - x1 < 12 or y2 - y1 < 12:
            return False
        crop = frame_bgr[y1:y2, x1:x2].copy()
        if float(np.std(crop)) < 12:
            return False   # ภาพเรียบเกินไป (พื้น/ฟ้าล้วน) ใช้เป็นต้นแบบไม่ได้
        if float(np.mean(crop)) > 205:
            return False   # สว่างจ้าทั้งภาพ = เอฟเฟกต์สกิลบัง ไม่ใช่ตัวมอน
        now = time.time()
        for it in self.items:   # ซ้ำกับที่มีอยู่แล้วไหม — ซ้ำก็แค่ต่ออายุให้
            t = it["img"]
            if t.shape[0] <= crop.shape[0] and t.shape[1] <= crop.shape[1]:
                r = cv2.matchTemplate(crop, t, cv2.TM_CCOEFF_NORMED)
                if float(r.max()) >= 0.80:
                    it["last"] = now
                    it["hits"] += 1
                    it["manual"] = it.get("manual") or manual
                    return False
        self.items.append({"img": crop, "hits": 1, "last": now, "born": now,
                           "manual": manual})
        self.learned += 1
        if len(self.items) > self.max_n:
            # เต็มแล้ว — ทิ้งตัวที่ไม่ได้ใช้นานสุด (รูปมอนแมพเก่า/ที่จับไม่ค่อยติด)
            # รูปที่ผู้ใช้เก็บเองไว้ท้ายสุด (ถือว่าเชื่อถือได้กว่าที่บอทเดาเอง)
            self.items.sort(key=lambda it: (bool(it.get("manual")), it["last"], it["hits"]))
            self.items.pop(0)
        if save:
            self._save(crop, manual)
        return True

    def _save(self, crop, manual=False):
        """เก็บรูปที่เรียนได้ลงโฟลเดอร์ให้ผู้ใช้เปิดดูได้ว่าบอทเห็นมอนเป็นแบบไหน

        ชื่อไฟล์บอกที่มา: mine_* = ผู้ใช้กดเก็บเอง, auto_* = บอทเรียนเองตอนตีมอน"""
        import cv2
        try:
            os.makedirs(AUTO_MON_DIR, exist_ok=True)
            self.saved += 1
            tag = "mine" if manual else "auto"
            cv2.imwrite(os.path.join(AUTO_MON_DIR, f"{tag}_{self.saved:02d}.png"), crop)
        except Exception:
            pass

    def find(self, frame_bgr, org, near, max_r):
        """หาตัวมอนในภาพนี้ที่ใกล้จุด near (พิกัดจอ) สุด -> (x, y, คะแนน) หรือ None"""
        import cv2
        if not self.items:
            return None
        best = None
        now = time.time()
        fh, fw = frame_bgr.shape[:2]
        for it in self.items:
            t = it["img"]
            th, tw = t.shape[:2]
            if fh < th or fw < tw:
                continue
            res = cv2.matchTemplate(frame_bgr, t, cv2.TM_CCOEFF_NORMED)
            _mn, mx, _ml, ml = cv2.minMaxLoc(res)
            if mx < self.thresh:
                continue
            x = org[0] + ml[0] + tw / 2.0
            y = org[1] + ml[1] + th / 2.0
            d2 = (x - near[0]) ** 2 + (y - near[1]) ** 2
            if d2 > max_r ** 2:
                continue
            # ใกล้จุดที่ฉายจากแผนที่ไว้ก่อน คะแนนเป็นตัวตัดสินรอง
            key = (d2, -mx)
            if best is None or key < best[0]:
                best = (key, x, y, float(mx), it)
        if best is None:
            return None
        best[4]["last"] = now
        best[4]["hits"] += 1
        return (best[1], best[2], best[3])

    def prune(self):
        """ทิ้งรูปที่ใช้ไม่ได้: หมดอายุ (เปลี่ยนแมพ) หรือเรียนมาแล้วไม่เคยเจอซ้ำเลย

        'ไม่เคยเจอซ้ำใน 20 วิแรก' = ไม่ใช่ตัวมอน (เอฟเฟกต์สกิล/ฉากที่หลุดเข้ามา)
        — ตัวคัดกรองชั้นสุดท้าย รูปพวกนี้จะไม่ค้างในคลังจนทำให้เล็งเพี้ยน"""
        now = time.time()
        n = len(self.items)
        self.items = [it for it in self.items
                      if it.get("manual")   # รูปที่ผู้ใช้เก็บเอง = ยืนยันแล้ว ไม่ต้องพิสูจน์
                      or (now - it["last"] <= self.ttl
                          and not (it["hits"] <= 1 and now - it["born"] > 20))]
        return n - len(self.items)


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


def find_boss(minimap_bgr, center, min_area=None, max_area=None):
    """หาบอสแมพ (สัญลักษณ์กะโหลกสีขาว) บนแผนที่เรดาร์ -> (x, y, area) ตัวใกล้ตัวเราสุด หรือ None

    วัดจากเกมจริง 2026-07-24: บอสแมพเป็นกะโหลกขาว — ผู้ใช้ต้องการให้บอทเดินหนีออกห่าง
    (บอสอันตราย ไม่สู้). กะโหลกขาวเป็นก้อนขาวใหญ่กว่าธงตัวเรา และไม่อยู่กลางเป๊ะ
    (ตัวเรา=ธงกลาง) — เว้นก้อนใกล้กลาง (ตัวเรา) แล้วเอาก้อนขาวที่เหลือใกล้ตัวสุด
    """
    import cv2
    import numpy as np
    if min_area is None:      # กะโหลก/ธง เล็กลงตามขนาดแผนที่ย่อบนจอเล็ก
        min_area = scale_area(60)
    if max_area is None:
        max_area = scale_area(800)
    self_r2 = scale_len(18) ** 2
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
        if (x - cx) ** 2 + (y - cy) ** 2 < self_r2:   # ใกล้กลาง = ธงตัวเรา ข้าม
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


def find_blocked_mask(minimap_bgr, ratio=0.5, min_area=None):
    """หาพื้นที่ 'เดินไม่ได้' บนแผนที่ย่อ (หิน/หน้าผา/ขอบแมพ) -> mask 0/255

    วิธี: พื้นที่เดินได้ของแต่ละแมพเป็นสีอุ่น (แดงมากกว่าน้ำเงินชัดเจน — ดิน/หญ้า/ทราย)
    ส่วนหินและหน้าผาเป็นสีเทาจืด — เทียบ 'ความอุ่น' กับสีพื้นเด่นของแมพนั้นๆ เอง
    จึงใช้ได้ทุกแมพโดยไม่ต้องตั้งค่าสีไว้ล่วงหน้า (วัดจริง 2026-07-28: จับหินก้อนกลาง
    และหน้าผาริมแมพได้ตรง ไม่จับจุดมอน/ผู้เล่นที่มีสีจัด)"""
    import cv2
    import numpy as np
    if min_area is None:
        min_area = scale_area(150)
    b = minimap_bgr[:, :, 0].astype(int)
    g = minimap_bgr[:, :, 1].astype(int)
    r = minimap_bgr[:, :, 2].astype(int)
    med = np.median(minimap_bgr.reshape(-1, 3), axis=0)
    warm_ref = float(med[2]) - float(med[0])
    if warm_ref < 12:
        return None   # แมพสีจืดทั้งแผ่น (หิมะ/ถ้ำ) — แยกพื้น/กำแพงด้วยวิธีนี้ไม่ได้
    mx = np.maximum(np.maximum(b, g), r)
    mn = np.minimum(np.minimum(b, g), r)
    ent = (((r > 150) & (r - g > 55))          # จุดมอนสีแดง
           | ((mn > 150) & (mx - mn < 55))     # ธง/ผู้เล่นสีขาว
           | ((b > 120) & (b - r > 50)))       # จุดวาร์ปสีฟ้า
    block = ((r - b) < warm_ref * ratio) & (~ent)
    m = block.astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    # เก็บเฉพาะก้อนใหญ่ (หิน/หน้าผาจริง) ทิ้งเศษเล็กๆ ที่เป็นเงา/ลายพื้น
    num, lab, stats, _c = cv2.connectedComponentsWithStats(m, connectivity=8)
    out = np.zeros_like(m)
    for i in range(1, num):
        if int(stats[i, cv2.CC_STAT_AREA]) >= min_area:
            out[lab == i] = 255
    return out


def path_blocked(mask, pc, dx, dy, dist, half=None):
    """เดินจากจุด pc ไปทิศ (dx,dy) เป็นระยะ dist แล้วจะชนสิ่งกีดขวางไหม

    เดินตรวจทีละก้าวตามแนว + กันชนซ้าย/ขวา (ตัวละครมีความกว้าง) คืนสัดส่วนที่ติด"""
    import numpy as np
    if mask is None:
        return 0.0
    if half is None:
        half = max(2, int(scale_len(5)))
    n = (dx * dx + dy * dy) ** 0.5
    if n < 1e-6:
        return 0.0
    ux, uy = dx / n, dy / n
    px, py = -uy, ux   # แนวตั้งฉาก (กันชนข้าง)
    h, w = mask.shape[:2]
    hit = tot = 0
    steps = max(3, int(dist / 3))
    for i in range(1, steps + 1):
        cx = pc[0] + ux * dist * i / steps
        cy = pc[1] + uy * dist * i / steps
        for s in (-half, 0, half):
            x, y = int(cx + px * s), int(cy + py * s)
            if 0 <= x < w and 0 <= y < h:
                tot += 1
                if mask[y, x]:
                    hit += 1
    return hit / max(1, tot)


def steer_around_blocked(dirs, mask, pc, reach, thresh=0.28):
    """ทิศที่จะเดินติดหิน/หน้าผาไหม — ติดก็เบี่ยงไปทิศข้างเคียงที่โล่งกว่า

    เลี่ยงตั้งแต่ก่อนชน ดีกว่ารอให้ชนแล้วค่อยสะบัดออก (ระบบเดิมทำแบบหลัง)"""
    if mask is None or not dirs:
        return dirs
    vx = sum(DIR_VEC[d][0] for d in dirs)
    vy = sum(DIR_VEC[d][1] for d in dirs)
    if path_blocked(mask, pc, vx, vy, reach) < thresh:
        return dirs
    import math as _mm
    base = _mm.atan2(vy, vx)
    best, best_score = None, None
    for deg in (35, -35, 70, -70, 105, -105, 140, -140):
        a = base + _mm.radians(deg)
        nx, ny = _mm.cos(a), _mm.sin(a)
        sc = path_blocked(mask, pc, nx, ny, reach) + abs(deg) / 1000.0
        if best_score is None or sc < best_score:
            best, best_score = (nx, ny), sc
    if best is None or best_score is None or best_score >= thresh + 0.25:
        return dirs   # โล่งกว่าไม่มีเลย — เดินทิศเดิมไปก่อน (ระบบสะบัดกำแพงจะจัดการต่อ)
    # ขยายเป็นระยะจริงก่อนแปลงเป็นทิศ (farm_direction คิดจากพิกเซล ไม่ใช่เวกเตอร์หน่วย)
    out = farm_direction(best[0] * reach, best[1] * reach, 3.0)
    return out or dirs


class HomeTracker:
    """รู้ว่าตอนนี้ห่างจาก "จุดที่มาร์คไว้" กี่พิกเซล แม้จุดนั้นจะหลุดออกนอกเฟรมแผนที่ไปแล้ว

    เกมนี้แผนที่ย่อเลื่อนตามตัวเรา (ตัวเราอยู่กลางเฟรมเสมอ) จะเทียบ "วงตัวเรา" ไม่ได้เลย
    และการเทียบภาพปัจจุบันกับภาพตอนมาร์ค (ห่างกันเป็นนาที) ก็เพี้ยนเพราะฉากเปลี่ยนหมด
    วิธีนี้จึงวัดทีละก้าว: เทียบภาพเฟรมนี้กับเฟรมก่อนหน้า (ห่างกันเสี้ยววินาที ฉากแทบไม่
    เปลี่ยน) ว่าพื้นหลังเลื่อนไปเท่าไหร่ แล้วบวกสะสมไว้ = ระยะจากจุดมาร์คจริง
    (ผู้ใช้เสนอแนวทางนี้เอง 2026-07-30)"""

    STEP_OK = 18.0     # ขนาดก้าวที่ตัวเทียบภาพจับได้แม่นที่สุด (px ต่อ 1 ครั้งที่วัด)
    STEP_MAX = 30.0    # เกินนี้ = เลื่อนไกลจนจับคู่ผิด ค่าที่ได้เชื่อไม่ได้
    IV_MIN, IV_MAX = 0.05, 0.40

    # จอโล่งจุดเดิม conf~544 / คนละที่~13 แต่ "กลางสนามรบ" มอน+เอฟเฟกต์เต็มแผนที่
    # จุดเดิมได้แค่ ~83 (วัดจริง 2026-07-30) — ใช้เกณฑ์ 70 แต่ต้องผ่าน 2 ครั้งติด
    # และผลทั้งสองครั้งต้องตรงกัน (กันยอดหลอกที่โผล่ครั้งเดียว)
    HOME_CONF = 70.0
    HOME_EVERY = 1.5    # เทียบกับภาพจุดมาร์คทุกกี่วิ

    _win_cache = {}    # Hanning window ต่อขนาดภาพ (คำนวณครั้งเดียวพอ)

    @staticmethod
    def _prep_fft(img):
        """แปลงภาพเป็น FFT ที่พร้อม correlate (ปิดกลาง+ขอบจาง) — cache ได้ต่อภาพ

        เดิมทุกการเทียบแปลงใหม่ทั้งสองภาพ (3 FFT/ครั้ง) ทั้งที่ภาพอ้างอิงเป็นภาพเดิม
        ที่เพิ่งแปลงไปเมื่อรอบก่อน — cache ไว้เหลือ 2 FFT/ครั้ง (วัดจริง 2026-07-30:
        overlay กิน CPU 43.5% ของคอร์ ส่วนใหญ่คืองานนี้)"""
        import numpy as np
        a = np.asarray(img, dtype=float).copy()
        h, w = a.shape
        m = max(6, min(h, w) // 8)
        cy, cx = h // 2, w // 2
        a[cy - m:cy + m, cx - m:cx + m] = a.mean()
        win = HomeTracker._win_cache.get((h, w))
        if win is None:
            win = np.outer(np.hanning(h), np.hanning(w))
            HomeTracker._win_cache[(h, w)] = win
        return np.fft.fft2((a - a.mean()) * win), (h, w)

    @staticmethod
    def _shift_from_fft(fa, fb, shape):
        import numpy as np
        r = fb * np.conj(fa)
        corr = np.abs(np.fft.ifft2(r / (np.abs(r) + 1e-9)))
        dy, dx = np.unravel_index(int(np.argmax(corr)), corr.shape)
        conf = float(corr.max() / (corr.mean() + 1e-9))
        h, w = shape
        if dy > h // 2:
            dy -= h
        if dx > w // 2:
            dx -= w
        return int(dx), int(dy), conf

    def __init__(self, tuned_speed=0.0, gate=None):
        self.tuned = float(tuned_speed or 0.0)   # px มินิแมพต่อวินาที (จากตัวจูน)
        self.gate = gate                         # คืน False = ไม่ได้สั่งเดินอยู่ (หยุดสะสม)
        self.reset()

    def reset(self):
        self.dx = 0.0          # ตอนนี้อยู่ห่างจากจุดมาร์คเท่าไหร่ (พิกัดแผนที่)
        self.dy = 0.0
        self._prev = None      # ภาพแผนที่เฟรมก่อนหน้า (ระดับเทา)
        self._home_img = None
        self._home_fft = None
        self._prev_fft = None
        self._home_next = 0.0
        self._home_cand = None
        # รู้ความเร็วจากตัวจูนแล้ว = ตั้งจังหวะพอดีตั้งแต่ครั้งแรก ไม่ต้องรอปรับตัว
        self._iv = (max(self.IV_MIN, min(self.IV_MAX, self.STEP_OK / self.tuned))
                    if self.tuned > 1 else 0.20)
        self._home_img = None  # ภาพแผนที่ตอนมาร์คจุด (ไว้เทียบตรงๆ ตอนกลับมาใกล้)
        self._next = 0.0
        self.speed = 0.0       # ความเร็วที่วัดได้ (px ของแผนที่ ต่อวินาที)

    def update(self, minimap_bgr, now=None):
        """อัปเดตด้วยภาพแผนที่เฟรมล่าสุด -> (dx, dy) ระยะจากจุดมาร์ค

        เรียกถี่แค่ไหนก็ได้ — ตัวมันเว้นจังหวะเอง และ "ปรับจังหวะตามความเร็วตัวละคร"
        ให้แต่ละครั้งที่วัดตัวละครเลื่อนราว 18px เสมอ (ช่วงที่ตัวเทียบภาพแม่นที่สุด)
        เพราะตัวละครแต่ละตัวเดินเร็วไม่เท่ากัน (ผู้ใช้ชี้ 2026-07-30) ถ้าใช้จังหวะคงที่
        ตัวที่เดินเร็วจะเลื่อนเกินระยะที่จับคู่ได้ วัดไม่ติด แล้วระยะสะสมขาดหายไปเรื่อยๆ"""
        now = now or time.time()
        if now < self._next:
            return self.dx, self.dy
        dt = max(1e-3, self._iv)
        self._next = now + self._iv
        try:
            from PIL import Image
            cur = Image.fromarray(minimap_bgr[:, :, ::-1]).convert("L")
            cur_fft, shp = self._prep_fft(cur)
            if self._home_img is None:
                self._home_img = cur            # ภาพ ณ จุดที่มาร์คไว้
                self._home_fft = (cur_fft, shp)
            # เทียบกับภาพจุดมาร์คตรงๆ เป็นระยะ — เชื่อเฉพาะตอน "ความมั่นใจสูง" เท่านั้น
            # จึงทำได้เสมอไม่ต้องจำกัดระยะ: ยืนอยู่ที่จุดมาร์คแต่ค่าสะสมไหลไปไกลแค่ไหน
            # ก็ดึงกลับมาถูก (ผู้ใช้เจอ 2026-07-30: ยืนที่จุดมาร์คแต่กรอบเลื่อนหนีไปแล้ว
            # ตัวเดิมจำกัด 45px เลยไม่ยอมดึงกลับ)
            if now >= self._home_next:
                self._home_next = now + self.HOME_EVERY
                hx, hy, conf = self._shift_from_fft(self._home_fft[0], cur_fft, shp)
                if conf >= self.HOME_CONF and (hx * hx + hy * hy) ** 0.5 <= 60:
                    cand = (float(-hx), float(-hy))
                    prev_c = self._home_cand
                    self._home_cand = cand
                    # ยืนยันซ้ำ: ครั้งก่อนก็มั่นใจและชี้ตำแหน่งใกล้กัน (<=12px) ค่อยดึงจริง
                    if (prev_c is not None
                            and (cand[0] - prev_c[0]) ** 2
                            + (cand[1] - prev_c[1]) ** 2 <= 12 ** 2):
                        self.dx, self.dy = cand
                else:
                    self._home_cand = None
            if self._prev_fft is not None:
                sx, sy, _c = self._shift_from_fft(self._prev_fft, cur_fft, shp)
                step = (sx * sx + sy * sy) ** 0.5
                # รู้ความเร็วที่จูนไว้ = คาดได้ว่าช่วงนี้ควรเลื่อนราวเท่าไร ค่าที่หลุดจาก
                # นั้นมากๆ คือจับคู่ภาพผิด (มอนบัง/ฉากซ้ำ) ทิ้งดีกว่าเอามาสะสม
                sane = True
                if self.tuned > 1:
                    sane = step <= max(6.0, self.tuned * dt * 2.2)
                # gate ใช้ตัดเฉพาะ "การขยับจิ๋ว" ตอนไม่ได้สั่งเดิน (มอน/เอฟเฟกต์ทำแผนที่
                # สั่นเล็กน้อย) — แต่ก้าวใหญ่ = เดินจริงแน่ ต้องนับเสมอแม้โปรแกรมไม่เห็น
                # คำสั่ง (ผู้ใช้เดินเองด้วยคลิก/จอยจริง — เจอ 2026-07-30: ระบบโชว์ว่ายัง
                # อยู่ในกรอบทั้งที่เดินออกไปแล้ว เพราะ gate เดิมบล็อกการนับทั้งหมด)
                moving = True if self.gate is None else bool(self.gate())
                if step <= self.STEP_MAX and sane and (moving or step >= 6.0):
                    self.dx -= sx
                    self.dy -= sy
                    if step > 1.0:
                        self.speed = step / dt
                        # ก้าวใหญ่ไป = วัดถี่ขึ้น / ก้าวเล็กไป = วัดห่างได้ (ประหยัดซีพียู)
                        want = self.STEP_OK / max(1.0, self.speed)
                        self._iv = max(self.IV_MIN, min(self.IV_MAX,
                                                        self._iv * 0.6 + want * 0.4))
                else:
                    # เลื่อนเกินที่จับคู่ได้ = ตัวละครเร็วกว่าจังหวะที่ตั้งไว้มาก
                    # หั่นจังหวะลงครึ่งหนึ่งทันที รอบหน้าจะจับได้ (ไม่ปล่อยให้ขาดยาว)
                    self._iv = max(self.IV_MIN, self._iv * 0.5)
                    self._next = now + self._iv
            self._prev = cur
            self._prev_fft = cur_fft
        except Exception:
            pass
        return self.dx, self.dy

    def dist(self):
        return (self.dx * self.dx + self.dy * self.dy) ** 0.5


def find_party_rows(screen_bgr):
    """หาแถวสมาชิกปาร์ตี้จากแถบซ้ายมือ -> [(y_กลางแถบเลือด, x1, x2)] เรียงบนลงล่าง

    วัดจากจอจริง 2026-07-30: แถบปาร์ตี้อยู่ซ้ายมือ แต่ละคนมี "แถบเลือดเขียวยาว"
    (ชื่อลอยอยู่เหนือแถบขึ้นไปนิดหน่อย) — จับจากแถบเขียวจะทนกว่าจำตำแหน่งตายตัว
    เพราะแถบปาร์ตี้เลื่อนขึ้นลงตามจำนวนไอคอนบัฟด้านบน"""
    import numpy as np
    h, w = screen_bgr.shape[:2]
    # โซนแถบปาร์ตี้ (ซ้ายมือ) — เอาแค่ช่วงต้นของแถบเลือด เพราะเลือดเพื่อนไม่เต็มก็ได้
    # (เจอจริง 2026-07-30: เลือดเหลือ ~45% ของแถบ ถ้าวัดทั้งแถบจะไม่ผ่านเกณฑ์เลย)
    x0, x1 = int(w * 0.022), int(w * 0.058)
    y0, y1 = int(h * 0.15), int(h * 0.80)
    zone = screen_bgr[y0:y1, x0:x1]
    b, g, r = (zone[:, :, 0].astype(int), zone[:, :, 1].astype(int),
               zone[:, :, 2].astype(int))
    green = (g > 110) & (g - r > 40) & (g - b > 40)
    frac = green.mean(axis=1)
    rows, run = [], []
    for i, v in enumerate(frac):
        if v > 0.55:                           # เขียวเกินครึ่งของช่วงต้นแถบ = แถบเลือดสมาชิก
            run.append(i)
        elif run:
            if len(run) >= 3:
                rows.append((y0 + (run[0] + run[-1]) // 2, x0, x1))
            run = []
    if len(run) >= 3:
        rows.append((y0 + (run[0] + run[-1]) // 2, x0, x1))
    return rows


def party_name_box(row_y, sw, sh):
    """กรอบ 'ชื่อสมาชิก' ที่ลอยอยู่เหนือแถบเลือดของแถวนั้น"""
    s = ui_scale(sh)
    return (int(sw * 0.024), int(row_y - 34 * s), int(sw * 0.088), int(row_y - 8 * s))


def _party_dot_shape(area, bw, bh):
    """ก้อนสีฟ้าที่เป็น 'วงกลมเล็กตัน' = จุดเพื่อนร่วมปาร์ตี้

    วัดจากจอจริง 2026-07-31 (ปาร์ตี้ 3 คนยืนติดกัน): จุดเพื่อน ~10-11px
    area ~85-105 ความตัน ~0.76-0.78 — ส่วนลูกศรตัวเรา 17-23px area ~214-376
    ความตัน ~0.52-0.61 แยกกันขาดทั้งขนาดและความตัน

    ตอนเพื่อนยืนเบียดชิดลูกศรตัวเรา ก้อนจุดเพื่อนโดนขอบลูกศรเฉือน รูปยืด
    เป็น 11x15 ตันเหลือ ~0.62 (เทสต์สด: สถานะกะพริบ 'ไม่เห็นเพื่อน' ถี่ๆ)
    — เกณฑ์ตันจึงต่ำกว่านั้นนิดเดียวพอ และคุมขนาดด้านยาวสุดกันก้อนใหญ่แทน"""
    if bw <= 0 or bh <= 0 or not (scale_area(35) <= area <= scale_area(170)):
        return False
    if max(bw, bh) > scale_len(17):
        return False   # ลูกศรตัวเรา 17x24 / วงวาร์ปใหญ่ 21x22
    return 0.6 <= bw / bh <= 1.7 and area / (bw * bh) >= 0.58


def find_party_dots(minimap_bgr, pc):
    """หาเพื่อนร่วมปาร์ตี้บนแผนที่ย่อ -> [(x, y, area)] เรียงจากใกล้เราไปไกล

    วัดจากจอจริง 2026-07-29: ในปาร์ตี้ เพื่อนขึ้นเป็น "จุดกลมสีฟ้า" บนแผนที่ย่อ
    (ตัวเราเองเป็นลูกศรฟ้าใหญ่ตรงกลาง) — ใช้ตัวจับจุดฟ้าตัวเดียวกับจุดวาร์ป
    แต่คัดด้วยรูปทรง (_party_dot_shape): จุดเพื่อนกลมตันขนาดคงที่เสมอ
    ส่วนชิ้นลูกศร/ธงตัวเรา จุดวาร์ป และเศษ noise รูปร่าง/ขนาดไม่เข้าเกณฑ์

    เดิมคัดทิ้ง "ทุกจุด" ในรัศมี 45px รอบตัวเรา (กันหัวลูกศรที่แตกเป็นก้อนแยก
    ห่างศูนย์กลางได้ถึง 40px) แต่เจอจากจอจริง 2026-07-31: เพื่อนยืนติดตัวเรา
    (ห่าง ~19px ซึ่งเป็นระยะปกติของโหมดตามเพื่อน follow_gap ~15-25px)
    จุดเพื่อนโดนทิ้งไปด้วย บอทเลย "ตาบอดทันทีที่เดินถึงตัวเพื่อน" """
    h, w = minimap_bgr.shape[:2]
    out = []
    # max_area กว้างกว่าค่าปกติ (100): จุดเพื่อนวัดจริง area ~98-100 คาบเส้นพอดี
    # จอ/AA ต่างกันนิดเดียวก็หลุด — เพดาน 170 ยังตัดลูกศรตัวเรา (~310) ได้อยู่
    for x, y, a, bw, bh in find_blue_dots(minimap_bgr, max_area=scale_area(170),
                                          with_size=True):
        if not _party_dot_shape(a, bw, bh):
            continue                      # ชิ้นลูกศรตัวเรา/วาร์ป/noise
        if (x - pc[0]) ** 2 + (y - pc[1]) ** 2 <= scale_len(7) ** 2:
            continue                      # ทับกึ่งกลางตัวเราพอดี = ตัวเราแน่ๆ
        if x > w * 0.66 and y > h * 0.76:
            continue                      # โซนไอคอนมุมขวาล่าง
        out.append((x, y, a))
    out.sort(key=lambda p: (p[0] - pc[0]) ** 2 + (p[1] - pc[1]) ** 2)
    return out


def find_blue_dots(minimap_bgr, min_area=2, max_area=None, center_ignore=0,
                   with_size=False):
    """หาจุดสีฟ้า-น้ำเงิน (วาร์ปไปแมพอื่น) บนแผนที่ย่อ -> [(x, y, area), ...]

    บอทห้ามเดินเข้าจุดพวกนี้เด็ดขาด ไม่งั้นหลุดไปแมพอื่นทั้งที่กำลังฟาร์ม
    max_area กรองไอคอน UI สีฟ้าก้อนใหญ่ (เช่น ปุ่มแผนที่มุมกรอบ ~440px) ออก
    เกณฑ์ครอบทั้งน้ำเงินเข้มและฟ้าสว่าง แต่ไม่ติดสีเขียวอมฟ้าของพื้นน้ำ (B ต้องนำ G)
    """
    import cv2
    if max_area is None:   # ไอคอน UI ฟ้าก้อนใหญ่เล็กลงตามจอ — เกณฑ์ต้องเล็กตามด้วย
        max_area = scale_area(100)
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
            if with_size:   # ขอ w,h ของก้อนด้วย (ใช้แยกจุดกลมเพื่อนจากชิ้นลูกศรตัวเรา)
                dots.append((float(mx), float(my), area,
                             int(stats[i, cv2.CC_STAT_WIDTH]),
                             int(stats[i, cv2.CC_STAT_HEIGHT])))
            else:
                dots.append((float(mx), float(my), area))
    return dots


def find_warp_discs(minimap_bgr):
    """หา 'จุดวาร์ปวงกลมฟ้าใหญ่' บนแผนที่ย่อ -> [(x, y, area)]

    วัดจากจอจริง 2026-07-31 (แมพฟาร์มโครงกระดูก): วาร์ปกลับเมืองขึ้นเป็นวงกลมฟ้า
    ตันใหญ่ 21x22px area ~376 ตัน 0.81 (BGR ~255,200,0) — ใหญ่เกินเพดานของ
    find_blue_dots (~100) เลยไม่เคยถูกจับ ต้องมีตัวจับแยกสำหรับตามเพื่อนเข้าวาร์ป
    แยกจากลูกศรตัวเรา (สีโทนเดียวกัน area ~214-376) ด้วยความตัน:
    ลูกศร ~0.52 / วงวาร์ป ~0.81"""
    import cv2
    b = minimap_bgr[:, :, 0].astype(int)
    g = minimap_bgr[:, :, 1].astype(int)
    r = minimap_bgr[:, :, 2].astype(int)
    mask = ((b > 180) & (b - r > 80)).astype("uint8") * 255
    num, _, stats, cents = cv2.connectedComponentsWithStats(mask, connectivity=8)
    out = []
    for i in range(1, num):
        a = int(stats[i, cv2.CC_STAT_AREA])
        bw = int(stats[i, cv2.CC_STAT_WIDTH])
        bh = int(stats[i, cv2.CC_STAT_HEIGHT])
        if not (scale_area(220) <= a <= scale_area(650)) or bw <= 0 or bh <= 0:
            continue
        if not (0.7 <= bw / bh <= 1.4 and a / (bw * bh) >= 0.7):
            continue
        out.append((float(cents[i][0]), float(cents[i][1]), a))
    return out


def find_hp_bars(screen_bgr):
    """หา 'แถบเลือดเขียว' ที่ลอยใต้ตัวผู้เล่น -> [(x, y)] จุดกลางแถบ (พิกัดในภาพ)

    วัดจากจอจริง 2026-08-01: แถบกว้าง ~90px สูง ~10px ส่วนที่เขียวคือเลือดที่เหลือ
    (เลือดพร่องแถบเขียวสั้นลง — เกณฑ์กว้างขั้นต่ำจึงต่ำ) เขียวจัดกว่าพุ่มไม้/หญ้า
    และเป็นแท่งนอนตัน ใช้เลือกจุดให้เม้าส์ชี้อ่านชื่อตัวละคร"""
    import cv2
    b = screen_bgr[:, :, 0].astype(int)
    g = screen_bgr[:, :, 1].astype(int)
    r = screen_bgr[:, :, 2].astype(int)
    mask = ((g > 150) & (g - r > 70) & (g - b > 70)).astype("uint8") * 255
    num, _, stats, cents = cv2.connectedComponentsWithStats(mask, connectivity=8)
    out = []
    for i in range(1, num):
        w = int(stats[i, cv2.CC_STAT_WIDTH])
        h = int(stats[i, cv2.CC_STAT_HEIGHT])
        a = int(stats[i, cv2.CC_STAT_AREA])
        if (w >= scale_len(22) and scale_len(4) <= h <= scale_len(14)
                and w >= 2.2 * h and a / (w * h) >= 0.55):
            out.append((float(cents[i][0]), float(cents[i][1])))
    return out


def find_respawn_button(screen_bgr, min_area=None):
    """หาปุ่ม 'เกิดใหม่ในเมือง' สีฟ้าสว่างกลางจอตอนตาย -> (x, y) กลางปุ่ม หรือ None

    วัดจากเกมจริง: ตอนตายมีป๊อปอัพ 'คุณตายแล้ว' + ปุ่มฟ้าสว่าง (BGR ~255,198,118)
    เป็นแท่งนอนกว้าง อยู่กลางจอแนวนอนเป๊ะ ค่อนล่างของจอ (y ~0.73 ของจอ)
    เกณฑ์ตำแหน่งเข้มมาก เพราะเอฟเฟกต์สกิล/มอนสีฟ้าหลอกได้ (เจอจากจอจริง: สกิล
    Wizard สีฟ้ากลางจอค่อนบนเคยถูกจับผิด) — ปุ่มจริงต้องกลางจอสุดและอยู่ครึ่งล่าง
    """
    import cv2
    h, w = screen_bgr.shape[:2]
    if min_area is None:   # ปุ่มเล็กลงตามจอ — จอ 1080p ปุ่มเหลือพื้นที่ ~56% ของ 1440p
        min_area = int(scale_area(10000, h))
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


# ==================== ล็อกอินกลับอัตโนมัติ: ออกจากระบบ / เปิดเกมผ่าน Steam ====================
# ปุ่ม/แถวบนหน้าเมนูหาโดยเทียบภาพ cue ที่ครอปจากจอจริง 2560x1440 (แนวโปรเจกต์ fARMER)
# วัดจริง 2026-07-27: หน้าจอถูกต้องคะแนน ~1.00 หน้าอื่นสูงสุด ~0.53 — เกณฑ์ 0.66-0.78 ห่างพอ
# cue ฝังในโค้ดเป็น base64 PNG — ปล่อยอัพเดทเป็นไฟล์ .exe เดียวได้ ไม่ต้องแนบโฟลเดอร์รูป

LOGIN_TPL_B64 = {
    # ไอคอน ⚙️ ตั้งค่า มุมขวาล่างของจอเกม — ทางสำรองเปิดเมนูตอนเกมโหมดจอยเมิน Esc
    # (เมาส์คลิกได้ทุกโหมด) ไอคอนเป็นรูปล้วนไม่มีตัวหนังสือ ไม่ต้องแยกสองภาษา
    "gear": (
        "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"),
    "switch": (
        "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"),
    "ok": (
        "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"),
    "channel": (
        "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"),
    "close_en": (
        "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"
        "AAAASUVORK5CYII="),
    "logout_en": (
        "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"),
    "back_en": (
        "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"
        "UNgPn1wAAAAASUVORK5CYII="),
    "play_en": (
        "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"
        "QmbR/wFc3ybe0yvhJQAAAABJRU5ErkJggg=="),
    "connect_en": (
        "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"),
    "sea_en": (
        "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"
        "Hj0rAAAAAElFTkSuQmCC"),
    "quit": (
        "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"),
    "logout": (
        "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"),
    "back": (
        "iVBORw0KGgoAAAANSUhEUgAAAHoAAAAxCAIAAACapCocAAAFqUlEQVR42u2ae0xTVxzHz6WP21KoLVheYrXNsMrDF4+gm6W0NAaL"
        "UyMuLr7ia4uOEYiWhUzMnE60nUt0Yhxz0QWXTRe0TBESkGxKp0KxUKU8qkGkAvLUi23ZLS37o44oyt3SXdwo5/vfPeeb373nk3vP"
        "/Z3fOYhQGA6g3pS8IAKIG+KGgrghbiiIG+KGuKHGXdQ3cI/p04N37NjO4XBqa+vy87+fzLiR8V5Vrlq1LDf3II1Gc12azWa5PAXH"
        "7XAyIV8rVyar1YdHWAMAQkNDa2q0PJ4/xE2y1qxZoVarEGT0Lby9WceOfQVxkymFQn7gwH4vr9fHnzs3AuIm8d8YcuSImkqljGVw"
        "Op0wMyFHFArl6tVSCoVC4KmqqpqcuClcLo/EcDyeX2VlBYPBIPBgGJaaut5uHyJ3JLuVmStXrWD5eDc2Nk+Kt5vDYZ8//4Ovry+B"
        "x+FwpKWlW6020kciEAri4+MxDJszZ85IY97xExj2zANxIwhy5kw+n88ntqlUaq22ejxGor+tDw4OEUskYPj5jwHH7WcLzv6vcJO2"
        "zDl6VJWSoiD2XLhwUancM67jCQx8aW58/LjbAyeTbds2/C1rk8nkHmsURbds3cjnz6DT6QMDmNHYcP5c4YuG99e9FxYW5uPjiyCg"
        "t6dHW6m9fv3GSO/yd5OHh8HlSyWuS9Hst2bNCgMAXPqlZELijo1dkJWlJPb09/etW7fZjeAJkne2btsSHh7pdDrtdjuDgSZKZTEx"
        "MVnKbJch9/ABsTiBwUAtFguVQkUZaFx8/LTQcz/9+DMAYJli6Wf79tXW6kdwR0VFZmRmdnV1T1TcOTnZxGkfjv+RlpbR29vvRvDU"
        "1NSIiMh6Y0PltV+fPh0QCGdKZfIlYvH2DzZ/m3/6r7TyVmNDQ1dXF4IgUlnSokXxEkmCC7cHZiYCwUxiQ3b2pzdv1rgXfCqPBwCo"
        "NxiuFJeazR0AgMCAIHGCWCAQPM89vs5ztbtEo9EXLlgQEBTksYkgk8kk6C0sLNRo3P9sizSamJhoqTwpJjY2Nzf3dk2dzWYFAFAp"
        "IyXGDqFwRqJUEhwU7M3yRhlMgIBhh9NjcVutNhaLNVbv6tWrtdrfi4pK3QtOo9FEotnOIee9+/du19S9avgo7UOZXM6fzkcQYLPZ"
        "cBxHUdSTlzktLQ8iI4lKTocOHezsfHzrlt6N4AujF4ZMCykuLt67Z9+rvWFhAoVCwfXzv37tN5Pp3sOHrUwmMz09w5NLVPv3f+Fw"
        "OAgMdDqal3fM35/rVhZIBwBYrZbX9s4UCgODgppNTZkZyhN531y+VIrb7S8vYodcn8iLkzuVSv2vamQk4Nbp6lQqNbGHy/UrKPiO"
        "9KcfwnEAwBRftkwuYbN9oqJGL9na2zuePHnK58/4OH3n3HkRsiRJgkRMo9E6Ozsn8DLn1KmC+fPnJScnE3hEIpFK9XlW1l4Sn16n"
        "0zc1N4lmiZTKT6w2S4PROKrWeMdg1FVXSRKl6zdsUKQsR+l09hTf9vb2ivJyMKErgiUlZVLpkoCAQAJPeHi4xYLp9YZ/HtbHh1Vd"
        "XdX6oNXUfN/V4j/VT1dd3fKgpcHYhON4Z0cHQMCQ3W55NtDX3/ewtc2LgvT29V4tr3D5y8sqvFnooG1wcNDa09tz987doiKNRnN5"
        "wm8NczjsixfPEVepHA7Hpk1bbtzQAQB34gEJ9e6ysivENVgMwxYvTrTZBgHcPPuX6u7ui45+mzhRYbPZx49/CeBeJSlyOBwy2VK7"
        "negkSVxcHMRNmtraOnbt2k3wjo+1Qw9xu6ni4vKcnL1jrSYMBgOAW8Pkqr6+0Wxuk8tlCIKMqrGsXbtxPLYrJzVuAEBjY7PZbJZK"
        "E7y8nhfEHz1qF4uTMGwAJoJg3E7AhuzcuZ3L5dTWGk6ePA0APAELBY/TQ9xQEDfEDQVxQ9wQNxTE7SH6E+XqEAA/zhc6AAAAAElF"
        "TkSuQmCC"),
    "sea": (
        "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"),
    "connect": (
        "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"
        "TkSuQmCC"),
    "play": (
        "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"
        "AABJRU5ErkJggg=="),
}

_login_tpl_cache = {}


def login_tpl(name):
    """ถอดรหัสภาพ cue หน้าเมนู/ล็อกอิน (base64 PNG) เป็นภาพ BGR — แคชไว้ใช้ซ้ำ"""
    import base64
    import io
    import numpy as np
    from PIL import Image
    if name not in _login_tpl_cache:
        raw = base64.b64decode(LOGIN_TPL_B64[name])
        img = Image.open(io.BytesIO(raw)).convert("RGB")
        _login_tpl_cache[name] = np.array(img)[:, :, ::-1].copy()
    return _login_tpl_cache[name]


CUE_BASE_H = 1440       # ความสูงจอที่ครอปภาพ cue ที่ฝังมาในโปรแกรม (จอที่ใช้วัดค่าทุกอย่าง)


def ui_scale(frame_h=None):
    """ขนาด UI เกมบนจอนี้ เทียบกับจอที่ใช้วัดค่าคงที่ทั้งหมด (2560x1440) -> เช่น 0.75

    ค่าคงที่ทั้งไฟล์ (ขนาดปุ่ม/ไอคอน/แถบเลือด เป็นพิกเซล) วัดจากจอ 2560x1440 ของผู้พัฒนา
    บนโน้ตบุ๊ก 1920x1080 ของทุกอย่างเล็กลง 0.75 เท่า — ถ้าไม่คูณสเกล จะตรวจไม่เจอ
    ทั้งปุ่มเกิดใหม่/แผนที่/แถบเลือด. ส่งความสูงภาพที่กำลังตรวจมาได้ถ้าเป็นภาพเต็มจอ"""
    h = frame_h or _user32.GetSystemMetrics(1) or CUE_BASE_H
    return max(0.35, min(2.0, h / float(CUE_BASE_H)))


def scale_len(px, frame_h=None):
    """แปลงค่าความยาว/ระยะ (px ที่วัดบนจอ 2560x1440) มาเป็นของจอปัจจุบัน"""
    return px * ui_scale(frame_h)


def scale_area(px2, frame_h=None):
    """แปลงค่าพื้นที่ (px² ที่วัดบนจอ 2560x1440) — พื้นที่ย่อตามสเกลกำลังสอง"""
    return px2 * ui_scale(frame_h) ** 2
_cue_scale_cache = {}   # (สูง,กว้าง ของ cue) -> สเกลที่เพิ่งใช้ได้ผล (ลองอันนี้ก่อน = เร็ว)


def _resize_tpl(tpl_bgr, s):
    import cv2
    if abs(s - 1.0) < 0.02:
        return tpl_bgr
    h, w = tpl_bgr.shape[:2]
    nw, nh = max(6, int(round(w * s))), max(6, int(round(h * s)))
    return cv2.resize(tpl_bgr, (nw, nh),
                      interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)


def cue_scales(frame_h, tpl_shape=None):
    """ชุดสเกลที่ควรลองย่อ/ขยาย cue ก่อนเทียบ — เรียงจากที่น่าจะใช่ที่สุด

    UI เกมย่อ-ขยายตามความสูงจอ ภาพ cue ที่ฝังมาครอปจากจอ 2560x1440 ดังนั้นบนจอ
    1920x1080 ปุ่มจะเล็กลง ~0.75 เท่า เทียบตรงๆ ไม่มีทางเจอ (วัดจริง: คะแนนตกจาก
    1.00 เหลือ 0.32) — ต้องย่อ cue ตามส่วนก่อน แล้วเผื่อสเกลรอบๆ ให้ทนความต่างของ
    UI แต่ละเครื่อง (โน้ตบุ๊กบางรุ่นจอ 16:10 สเกล UI ไม่ตรงสูตรเป๊ะ)"""
    base = frame_h / float(CUE_BASE_H)
    out = []
    cached = _cue_scale_cache.get(tpl_shape)
    for s in ((cached,) if cached else ()) + (base, 1.0, base * 0.94, base * 1.06,
                                              base * 0.88, base * 1.13, base * 0.8):
        if s and 0.3 <= s <= 2.0 and all(abs(s - o) > 0.02 for o in out):
            out.append(s)
    return out


def find_cue(frame_bgr, tpl_bgr, threshold=0.75, multi_scale=True):
    """หาภาพ cue ในภาพจอ -> (x, y, คะแนน) กลาง cue หรือ None ถ้าคะแนนไม่ถึงเกณฑ์

    ลองหลายสเกลเพื่อให้ใช้ได้กับ "ทุกขนาดจอ" (จำสเกลที่ใช้ได้ไว้ รอบต่อไปลองอันนั้น
    ก่อน จึงเร็วเท่าเดิมในทางปฏิบัติ) — เจอคะแนนสูงมากก็หยุดหาเลย ไม่ต้องลองครบ"""
    import cv2
    key = tpl_bgr.shape[:2]
    scales = cue_scales(frame_bgr.shape[0], key) if multi_scale else (1.0,)
    good = min(0.92, threshold + 0.06)   # ได้เท่านี้ = มั่นใจพอ ไม่ต้องลองสเกลที่เหลือ
    best = None
    for s in scales:
        tpl = _resize_tpl(tpl_bgr, s)
        th, tw = tpl.shape[:2]
        if frame_bgr.shape[0] < th or frame_bgr.shape[1] < tw:
            continue
        res = cv2.matchTemplate(frame_bgr, tpl, cv2.TM_CCOEFF_NORMED)
        _, maxv, _, maxloc = cv2.minMaxLoc(res)
        if best is None or maxv > best[0]:
            best = (maxv, maxloc[0] + tw // 2, maxloc[1] + th // 2, s)
        if maxv >= good:
            break
    if best is None or best[0] < threshold:
        return None
    _cue_scale_cache[key] = best[3]
    return (best[1], best[2], float(best[0]))


def screen_changed(a_bgr, b_bgr, thresh=0.02):
    """จอเปลี่ยนไปมากพอจะถือว่า 'มีหน้าต่าง/เมนูเปิดขึ้น' ไหม (เทียบสองภาพแบบหยาบ)"""
    try:
        import cv2
        import numpy as np
        if a_bgr is None or b_bgr is None or a_bgr.shape != b_bgr.shape:
            return True
        a = cv2.resize(a_bgr, (160, 90)).astype(np.int16)
        b = cv2.resize(b_bgr, (160, 90)).astype(np.int16)
        return float(np.mean(np.abs(a - b))) / 255.0 > thresh
    except Exception:
        return True


def find_cue_any(frame_bgr, name, threshold=0.75):
    """หา cue โดยลองทั้งภาษาไทยและอังกฤษ — เกมสลับภาษาได้ ปุ่มเดียวกันคนละหน้าตา

    เจอจริง 2026-07-28: ผู้ใช้เปลี่ยนภาษาเกมเป็นอังกฤษ ปุ่ม "ออกจากระบบ" กลายเป็น
    "Log Out" บอทหาไม่เจอเลยค้างตอนตาย — เก็บภาพไว้ทั้งสองภาษาแล้วลองทีละอัน"""
    best = None
    for key in (name, name + "_en"):
        if key not in LOGIN_TPL_B64:
            continue
        hit = find_cue(frame_bgr, login_tpl(key), threshold)
        if hit and (best is None or hit[2] > best[2]):
            best = hit
    return best


def char_row_box(i, sw, sh):
    """กรอบช่องตัวละครที่ i (0-9) บนหน้าเลือกตัวละคร (สัดส่วนวัดจากจอจริง 2560x1440)

    รายชื่ออยู่แถบซ้ายบน เริ่ม y~159 สูงช่องละ ~92 ห่างกัน ~114 — 10 ช่องเห็นครบไม่ต้องเลื่อน"""
    x1 = int(sw * 92 / 2560)
    x2 = int(sw * 623 / 2560)
    y1 = int(sh * (159 + 114 * i) / 1440)
    return x1, y1, x2, y1 + int(sh * 92 / 1440)


def char_name_box(i, sw, sh):
    """กรอบเฉพาะแถบชื่อของช่องที่ i — เว้นรูปหน้า/เลเวล และหลบกรอบขาวตอนช่องถูกเลือกอยู่"""
    _x1, y1, _x2, _y2 = char_row_box(i, sw, sh)
    return (int(sw * 185 / 2560), y1 + int(sh * 18 / 1440),
            int(sw * 560 / 2560), y1 + int(sh * 52 / 1440))


def char_row_used(name_bgr):
    """ช่องตัวละครนี้มีตัวละครไหม — นับพิกเซลตัวหนังสือสีขาวในแถบชื่อ (ช่องว่างพื้นมืดล้วน)"""
    import numpy as np
    px = name_bgr.astype(int)
    white = (px[:, :, 0] > 170) & (px[:, :, 1] > 170) & (px[:, :, 2] > 170)
    return int(np.count_nonzero(white)) >= 60


def server_row_box(i, sw, sh):
    """แถวเซิฟเวอร์ที่ i (0-4: SEA/OCE/EU/NA/SA) บนหน้าเลือกเซิฟ (สัดส่วนจอจริง 2560x1440)

    รายชื่อเซิฟเป็นตาราง 5 แถวคงที่กลางจอ เริ่มกลางแถวแรก y~685 ห่างกันแถวละ ~87.7"""
    cy = (685 + 87.7 * i) * sh / 1440.0
    return (int(sw * 947 / 2560), int(cy - sh * 31 / 1440),
            int(sw * 1613 / 2560), int(cy + sh * 31 / 1440))


def server_name_box(i, sw, sh):
    """เฉพาะช่วงชื่อภูมิภาคของแถวที่ i — ไม่รวม ping/จำนวนคน (ตัวเลขเปลี่ยนตลอด เทียบภาพไม่ได้)"""
    cy = (685 + 87.7 * i) * sh / 1440.0
    return (int(sw * 977 / 2560), int(cy - sh * 17 / 1440),
            int(sw * 1240 / 2560), int(cy + sh * 17 / 1440))


def _map_icon_color_mask(bgr):
    """หน้ากากสีฟ้าอมเขียวสดของไอคอน UI บนแผนที่ (วัดจากเกมจริง B~192 G~140 R~11)"""
    b = bgr[:, :, 0].astype(int)
    g = bgr[:, :, 1].astype(int)
    r = bgr[:, :, 2].astype(int)
    return ((b > 150) & (b - g > 25) & (g - r > 70)).astype("uint8") * 255


def minimap_visible(minimap_bgr, min_area=None):
    """เช็คว่าภาพที่แคปมายังเป็นแผนที่ย่อจริงไหม — ดูจากไอคอนปุ่มแผนที่ที่ต้องติดมุมกรอบ

    เจอจากการรันจริง: เกมตัดการเชื่อมต่อ (idle นาน) เด้งไปหน้าเมนู แผนที่หายจากจอ
    แต่บอทยังเดิน/กดปุ่มมั่วใส่หน้าเมนูต่อไปเรื่อยๆ — ต้องรู้ตัวว่ามองไม่เห็นแผนที่แล้ว
    """
    import cv2
    if min_area is None:   # ไอคอนเล็กลงตามจอ (จอ 1080p เหลือพื้นที่ ~56% ของ 1440p)
        min_area = int(scale_area(100))
    mask = _map_icon_color_mask(minimap_bgr)
    num, _, stats, _c = cv2.connectedComponentsWithStats(mask, connectivity=8)
    return any(int(stats[i, cv2.CC_STAT_AREA]) >= min_area for i in range(1, num))


def _blob_is_player(area, w, h):
    """ก้อนสีฟ้าที่เป็น 'วงกลมตัน' = วงตัวผู้เล่น (ก้อนสีบนไอคอน UI รูปร่างเบี้ยว/มีลายแทรก)"""
    if not (scale_area(60) <= area <= scale_area(2500)) or w <= 0 or h <= 0:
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
        if not (scale_area(25) <= a <= scale_area(500) and bh >= scale_len(7)):
            continue
        d = (cents[i][0] - cx0) ** 2 + (cents[i][1] - cy0) ** 2
        if d < bestd:
            best, bestd = (float(cents[i][0]), float(cents[i][1])), d
    return best if best else (cx0, cy0)


def mask_ui_icons(minimap_bgr, pad=None, min_area=None):
    """ทาดำไอคอน UI ที่ซ้อนอยู่บนแผนที่ย่อ (ปุ่มแผนที่ ฯลฯ) ก่อนตรวจจับจุดมอน/วาร์ป

    เจอจากจอจริง: รูปไอคอนปุ่มแผนที่มีหมุดสีแดง+น้ำทะเลสีฟ้าในตัว บอทจับเป็น
    มอน/วาร์ปปลอมแล้วพยายามเดินเข้ามุมแผนที่ไม่เลิก ไอคอนพวกนี้มีสีฟ้าอมเขียวสด
    เป็นเอกลักษณ์ (เกณฑ์เดียวกับ find_map_icon) เลยใช้หาตัวไอคอนแล้วทาดำคลุม
    ทั้งก้อนพร้อมขอบรอบๆ — ไอคอนอยู่ตรงไหนของกรอบก็โดนตัดถูกจุด
    (ยกเว้นวงตัวผู้เล่นที่สีโทนเดียวกัน — ดู _blob_is_player)
    """
    import cv2
    if pad is None:            # ไอคอน/ขอบเผื่อ เล็กลงตามจอ ไม่งั้นทาดำกินจุดมอนข้างๆ ไปด้วย
        pad = max(3, int(scale_len(10)))
    if min_area is None:
        min_area = int(scale_area(100))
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


def buff_zone(origin=(0, 0), mp_bar=None):
    """กรอบโซน 'ไอคอนสถานะบัพ' มุมซ้ายบน (แถวใต้แถบมานา) -> [x1,y1,x2,y2]

    วัดจากเกมจริง 2026-07-27: ไอคอนบัพเรียงแนวนอนใต้แถบ MP ขนาดช่องละ ~40px
    ห่างกัน ~43px กรอบไอคอนเป็นเส้นขอบสีขาว — เกาะตำแหน่งจากแถบ MP ที่หาเจอจริง
    (แถบ MP หาไม่เจอ = ใช้ระยะประมาณจากมุมจอ)

    บัพเยอะจนล้นเป็นหลายบรรทัด (เจอจากผู้ใช้ 2026-07-28: สาย Wizard บัพ 5 ตัว
    ขึ้น 2 บรรทัด) — โซนจึงสูงพอครอบ 3 บรรทัด ไม่งั้นนับได้แค่บรรทัดแรก"""
    if mp_bar:
        x1, y1 = mp_bar[0] - int(scale_len(4)), mp_bar[3] + int(scale_len(4))
    else:
        x1, y1 = origin[0] + int(scale_len(16)), origin[1] + int(scale_len(149))
    return [x1, y1, x1 + int(scale_len(464)), y1 + int(scale_len(150))]


def find_buff_icons(zone_bgr):
    """หาไอคอนสถานะบัพในภาพโซนที่ให้มา -> [(x, y, w, h), ...] เรียงจากซ้ายไปขวา

    จับที่ 'กรอบขาว' รอบไอคอน: ขาวจริง (ทุกช่องสีสว่างพอกัน) ต่างจากฉากในเกมที่เป็น
    สีทอง/เขียว/ฟ้า (ช่องสีต่างกันมาก) — วัดจริงแล้วแยกได้สะอาดแม้ฉากหลังสว่างจ้า
    กรอบเป็นเส้นขอบ (กลวง) จึงกรองด้วย fill ต่ำ ตัดก้อนขาวตันข้างในไอคอนออก
    """
    import cv2
    import numpy as np
    b = zone_bgr[:, :, 0].astype(int)
    g = zone_bgr[:, :, 1].astype(int)
    r = zone_bgr[:, :, 2].astype(int)
    mx = np.maximum(np.maximum(b, g), r)
    mn = np.minimum(np.minimum(b, g), r)
    mask = ((mn > 190) & (mx - mn < 40)).astype(np.uint8) * 255
    num, _, stats, _c = cv2.connectedComponentsWithStats(mask, connectivity=8)
    lo, hi = scale_len(24), scale_len(60)
    out = []
    for i in range(1, num):
        x, y, w, h, a = (int(stats[i, k]) for k in range(5))
        if not (lo <= w <= hi and lo <= h <= hi):
            continue
        if not (0.75 <= w / max(1, h) <= 1.35):
            continue
        if a / float(w * h) > 0.35:
            continue   # ตัน = ก้อนขาวในรูปไอคอน ไม่ใช่กรอบ
        out.append((x, y, w, h))
    # เรียงบน→ล่าง แล้วซ้าย→ขวา (บัพเยอะจะขึ้นหลายบรรทัด)
    out.sort(key=lambda t: (t[1] // max(1, int(scale_len(30))), t[0]))
    # ตัดกรอบที่ทับกันเอง (ก้อนเดียวถูกนับซ้ำ) — ต้องเทียบทั้งแกน x และ y
    kept = []
    for it in out:
        if all(abs(it[0] - k[0]) > scale_len(20) or abs(it[1] - k[1]) > scale_len(20)
               for k in kept):
            kept.append(it)
    return kept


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


def find_map_icon(screen_bgr, min_area=None, max_area=None):
    """หาไอคอนปุ่มแผนที่ (สีฟ้าอมเขียวสด อยู่ชิดมุมขวาล่างของแผนที่ย่อในเกม)
    บนภาพหน้าจอ -> (x, y) จุดกึ่งกลางไอคอน หรือ None

    ใช้เป็นหมุดอ้างอิงให้ปุ่ม 'หาแผนที่อัตโนมัติ' — สีวัดจากเกมจริง (B~192 G~140 R~11)
    UI/ฉาก 3D อื่นในเกมก็มีสีคล้าย เลยกรองด้วย**ขนาดไอคอนจริง** (~35×25 px, area 250-700)
    ก่อน แล้วเลือกก้อนที่ "ใกล้มุมขวาบนของจอสุด" — วัดจากจอจริงแยกถูกตัวชัดเจน เสถียรขึ้น
    """
    import cv2
    mask = _map_icon_color_mask(screen_bgr)
    # ภาพที่ส่งเข้ามาคือครึ่งขวาของจอ (สูงเท่าจอ) — ใช้ความสูงคิดสเกลได้ตรง
    s = ui_scale(screen_bgr.shape[0])
    if min_area is None:
        min_area = 250 * s * s
    if max_area is None:
        max_area = 800 * s * s
    num, _, stats, centroids = cv2.connectedComponentsWithStats(mask, connectivity=8)
    w = mask.shape[1]
    best, best_d = None, None
    for i in range(1, num):
        area = int(stats[i, cv2.CC_STAT_AREA])
        bw = int(stats[i, cv2.CC_STAT_WIDTH])
        bh = int(stats[i, cv2.CC_STAT_HEIGHT])
        # ไอคอนปุ่มแผนที่ = แท่งเล็กแนวนอน (กว้างกว่าสูงเล็กน้อย) ขนาดเฉพาะ — กันจับฉาก/UI อื่น
        if not (min_area <= area <= max_area and 22 * s <= bw <= 55 * s
                and 14 * s <= bh <= 40 * s):
            continue
        cx, cy = float(centroids[i][0]), float(centroids[i][1])
        d = (w - cx) ** 2 + cy ** 2   # ระยะถึงมุมขวาบน
        if best_d is None or d < best_d:
            best, best_d = (cx, cy), d
    return best


def _avoid_list(avoid):
    """แปลง avoid ที่รับมาเป็นรายการจุด — รับได้ทั้งจุดเดียว (x, y) และหลายจุด"""
    if not avoid:
        return ()
    if isinstance(avoid[0], (int, float)):
        return (avoid,)
    return tuple(a for a in avoid if a)


def find_moving_box(prev_bgr, cur_bgr, org, near, avoid=None, avoid_r=None,
                    min_area=None, thresh=55):
    """เหมือน find_moving_blob แต่คืนกรอบตัวมอนด้วย -> (x, y, x1, y1, x2, y2) หรือ None

    (x, y) = กลางก้อนบนพิกัดจอ, (x1..y2) = กรอบก้อนในภาพ cur_bgr (พิกัดในภาพ)
    ใช้ตอนเก็บรูปมอน: ครอปตามขนาดตัวจริงที่ขยับ ดีกว่ากรอบตายตัวที่ติดพื้นมาเยอะ"""
    import cv2
    import numpy as np
    if avoid_r is None:
        avoid_r = scale_len(55)
    if min_area is None:
        min_area = scale_area(45)
    d = np.abs(prev_bgr.astype(np.int16) - cur_bgr.astype(np.int16)).sum(axis=2)
    mask = (d > thresh).astype(np.uint8) * 255
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    num, _, stats, cents = cv2.connectedComponentsWithStats(mask, connectivity=8)
    avoids = _avoid_list(avoid)
    best, bestd = None, None
    for i in range(1, num):
        if int(stats[i, cv2.CC_STAT_AREA]) < min_area:
            continue
        x = org[0] + float(cents[i][0])
        y = org[1] + float(cents[i][1])
        if any((x - a[0]) ** 2 + (y - a[1]) ** 2 < avoid_r ** 2 for a in avoids):
            continue
        dd = (x - near[0]) ** 2 + (y - near[1]) ** 2
        if bestd is None or dd < bestd:
            bx, by = int(stats[i, cv2.CC_STAT_LEFT]), int(stats[i, cv2.CC_STAT_TOP])
            bw, bh = int(stats[i, cv2.CC_STAT_WIDTH]), int(stats[i, cv2.CC_STAT_HEIGHT])
            best, bestd = (x, y, bx, by, bx + bw, by + bh), dd
    return best


def find_moving_blob(prev_bgr, cur_bgr, org, near, avoid=None, avoid_r=None,
                     min_area=None, thresh=55):
    """หา 'ก้อนที่ขยับ' ระหว่างภาพจอ 2 เฟรม -> พิกัดจอ (x, y) หรือ None

    ใช้เล็งเม้าส์ให้แม่น: ตำแหน่งที่ฉายจากแผนที่หยาบ (ซูมจอแกว่งตามมุมกล้อง 3D)
    แต่มอนบนจอมีอนิเมชันขยับตลอดเวลาส่วนฉากอยู่นิ่ง — เทียบ 2 เฟรมแล้วเลือกก้อน
    ที่ขยับใกล้จุดเล็ง (near) สุด ก็ได้ตำแหน่งตัวมอนจริง
    org = พิกัดจอมุมซ้ายบนของภาพ, avoid = จุดห้ามเล็ง (ตัวเรากลางจอขยับตลอดเหมือนกัน)
    """
    import cv2
    import numpy as np
    if avoid_r is None:      # ระยะ/ขนาดมอนบนจอ เล็กลงตามความละเอียดจอ
        avoid_r = scale_len(55)
    if min_area is None:
        min_area = scale_area(45)
    d = np.abs(prev_bgr.astype(np.int16) - cur_bgr.astype(np.int16)).sum(axis=2)
    mask = (d > thresh).astype(np.uint8) * 255
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    num, _, stats, cents = cv2.connectedComponentsWithStats(mask, connectivity=8)
    avoids = _avoid_list(avoid)
    best, bestd = None, None
    for i in range(1, num):
        if int(stats[i, cv2.CC_STAT_AREA]) < min_area:
            continue
        x = org[0] + float(cents[i][0])
        y = org[1] + float(cents[i][1])
        if any((x - a[0]) ** 2 + (y - a[1]) ** 2 < avoid_r ** 2 for a in avoids):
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
    s = ui_scale()   # แถบเลือด/โซนค้นหา เล็กลงตามจอ (จอ 1080p = 0.75 เท่า)
    bgr = grab_bgr((origin[0], origin[1],
                    origin[0] + int(600 * s), origin[1] + int(300 * s)))
    m = _hp_green_mask(bgr).astype(np.uint8) * 255
    num, _, stats, _c = cv2.connectedComponentsWithStats(m, connectivity=8)
    # แถบเลือด = แท่งนอนแบนๆ ชิดซ้ายบน (ฉากหลังเกมมีหญ้า/ต้นไม้สีเขียวโทนเดียวกัน
    # หลอกได้ — แต่หญ้าเป็นก้อนใหญ่รูปร่างมั่ว ไม่ใช่แท่งเตี้ยยาวตัน)
    cands = []
    for i in range(1, num):
        x, y, w, h, a = (int(stats[i, k]) for k in range(5))
        if 10 * s <= h <= 35 * s and 30 * s <= w <= 350 * s and x <= 360 * s \
                and y <= 150 * s and a / (w * h) >= 0.5:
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
        band = [d for d in cands if abs(d[1] - c[1]) <= 8 * s]
        seen.update(band)
        x1 = min(d[0] for d in band)
        y1 = min(d[1] for d in band)
        x2 = max(d[0] + d[2] for d in band)
        y2 = max(d[1] + d[3] for d in band)
        if 60 * s <= x2 - x1 <= 400 * s and x1 <= 60 * s and y2 - y1 <= 35 * s:
            # เผื่อขวา — แถบอาจไม่เต็ม
            full_x2 = min(int(600 * s), x1 + int((x2 - x1) * 1.7))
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
    if not xs or xs[0] > scale_len(40):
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
    s = ui_scale()
    bgr = grab_bgr((origin[0], origin[1],
                    origin[0] + int(600 * s), origin[1] + int(300 * s)))
    m = _mp_blue_mask(bgr).astype(np.uint8) * 255
    num, _, stats, _c = cv2.connectedComponentsWithStats(m, connectivity=8)
    cands = []
    for i in range(1, num):
        x, y, w, h, a = (int(stats[i, k]) for k in range(5))
        if 10 * s <= h <= 35 * s and 30 * s <= w <= 360 * s and x <= 60 * s \
                and y <= 220 * s and a / (w * h) >= 0.5:
            cands.append((x, y, w, h))
    if not cands:
        return None
    cands.sort(key=lambda c: c[1])
    seen = set()
    for c in cands:
        if c in seen:
            continue
        band = [d for d in cands if abs(d[1] - c[1]) <= 8 * s]
        seen.update(band)
        x1 = min(d[0] for d in band)
        y1 = min(d[1] for d in band)
        x2 = max(d[0] + d[2] for d in band)
        y2 = max(d[1] + d[3] for d in band)
        if 60 * s <= x2 - x1 <= 400 * s and x1 <= 60 * s and y2 - y1 <= 35 * s:
            full_x2 = min(int(600 * s), x1 + int((x2 - x1) * 1.7))
            return [origin[0] + max(0, x1 - 2), origin[1] + max(0, y1 - 2),
                    origin[0] + full_x2, origin[1] + y2 + 3]
    return None


def mp_blue_width(bar_bgr, max_gap=15):
    """ความกว้าง (px) ของส่วนฟ้าในกรอบแถบมานา (ช่วงต่อเนื่องจากขอบซ้าย) — เหมือน hp_green_width"""
    cols = _mp_blue_mask(bar_bgr).any(axis=0)
    xs = [i for i, v in enumerate(cols) if v]
    if not xs or xs[0] > scale_len(40):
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


def map_scale(rw):
    """สเกลของ "พิกัดบนแผนที่ย่อ" เทียบมาตรฐาน 320px (จอ 2560x1440) — rw = ความกว้างกรอบจริง

    แผนที่ย่อในเกมเล็กลงตามจอ (จอ 1080p เหลือ ~240px) ระยะทุกค่าที่วัดบนแผนที่จึงต้อง
    ย่อตาม ไม่งั้นเกณฑ์ "ติดกำแพง/ระยะตี/ตัวเดิม" ผิดหมดบนเครื่องอื่น"""
    return max(0.35, min(2.0, (rw or 320) / 320.0))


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


class FastTabs(ctk.CTkFrame):
    """แท็บที่สลับด้วยการยกเลเยอร์ (lift) แทน pack/unpack ของ CTkTabview

    CTkTabview สลับแท็บด้วยการถอด-ใส่ layout ทั้งต้นไม้ widget ทุกครั้ง จึงต้อง
    คำนวณตำแหน่ง+วาดใหม่หมด (วัดจริง 2026-07-30: 130-155ms ต่อคลิกบนแท็บใหญ่)
    ตัวนี้วางทุกแท็บซ้อนกันด้วย place ครั้งเดียวตอนสร้าง แล้วสลับด้วย lift()
    ซึ่งไม่แตะ layout เลย — เหลือหลักหน่วย ms  ใช้ API เดิม: add/set/pack"""

    def __init__(self, master, **_kw):
        super().__init__(master, corner_radius=10)
        self._names = []
        self._frames = {}
        self._current = None
        self._seg = ctk.CTkSegmentedButton(self, command=self.set)
        self._seg.pack(pady=(8, 2))
        self._holder = ctk.CTkFrame(self, fg_color="transparent")
        self._holder.pack(fill="both", expand=True, padx=4, pady=(2, 6))

    def add(self, name):
        f = ctk.CTkFrame(self._holder, fg_color="transparent")
        f.place(x=0, y=0, relwidth=1.0, relheight=1.0)
        self._names.append(name)
        self._frames[name] = f
        self._seg.configure(values=self._names)
        return f

    def set(self, name):
        f = self._frames.get(name)
        if f is None:
            return
        self._current = name
        try:
            self._seg.set(name)
        except Exception:
            pass
        f.lift()

    def get(self):
        return self._current


class OnePage(ctk.CTkFrame):
    """หน้าเดียวแทนแท็บทั้งหมด (ดีไซน์ตาม FreeMacro ที่ผู้ใช้ชอบ 2026-08-01):
    ทุกหมวดเป็นการ์ดหัวข้อ กดพับ/กางได้ เปิดทีละหมวด (หน้าสั้นกระชับ) ใน scroll เดียว
    ใช้ API เดิมของ FastTabs (add/set/get/pack) — โค้ดสร้างเนื้อหาเดิมไม่ต้องแก้"""

    def __init__(self, master, **_kw):
        super().__init__(master, fg_color="transparent")
        self._sc = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self._sc.pack(fill="both", expand=True)
        try:
            # สกอลไว 4 เท่า (ค่าเดิมของไลบรารีบน Windows เลื่อนทีละ ~20px อืด)
            self._sc._parent_canvas.configure(yscrollincrement=4)
        except Exception:
            pass
        self._names = []
        self._heads = {}
        self._bodies = {}
        self._current = None
        self._opened = set()

    def add(self, name):
        head = ctk.CTkButton(self._sc, text=f"▸  {name}", anchor="w", height=42,
                             corner_radius=12, fg_color="#242424",
                             hover_color="#2e2e2e",
                             font=ctk.CTkFont(size=15, weight="bold"),
                             command=lambda n=name: self.set(n))
        head.pack(fill="x", pady=(6, 0))
        body = ctk.CTkFrame(self._sc, fg_color="#1f1f1f", corner_radius=12)
        self._names.append(name)
        self._heads[name] = head
        self._bodies[name] = body
        return body

    def set(self, name):
        """เปิด/พับหมวดอิสระต่อกัน (แบบ FreeMacro — เห็นหลายหมวดพร้อมกันได้)"""
        if name not in self._bodies:
            return
        if name in self._opened:           # กดหัวข้อที่เปิดอยู่ = พับเก็บ
            self._bodies[name].pack_forget()
            self._heads[name].configure(text=f"▸  {name}", fg_color="#242424")
            self._opened.discard(name)
            if self._current == name:
                self._current = next(iter(self._opened), None)
            return
        self._current = name
        self._opened.add(name)
        self._bodies[name].pack(fill="x", pady=(0, 4), after=self._heads[name])
        self._heads[name].configure(text=f"▾  {name}", fg_color="#2f4f3f")

    def get(self):
        return self._current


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
        self._relog_macro = []                         # มาโครล็อกอิน: เลือกเซิฟ Asia + ตัวละคร
        self._relog_recording = False
        self._relog_rec_listeners = []
        self.relog_active = threading.Event()          # กำลังออกเกมเข้าใหม่ — ระบบอื่นห้ามกดปุ่ม
        self._relog_char_idx = -1                      # ช่องตัวละครที่ล็อคไว้ (-1 = ตัวล่าสุดที่เล่น)
        self._relog_server_idx = 0                     # ช่องเซิฟที่ล็อคไว้ (0 = SEA แถวบนสุด)
        self._login_server_tpl_idx = None              # ภาพชื่อเซิฟที่เซฟไว้เป็นของช่องไหน
        self._login_busy = threading.Event()           # กำลังสแกนตัวละคร/เซิฟ — กันกดซ้ำ/ชนเฝ้าตาย
        self._login_char_img = None                    # ภาพชื่อตัวละครบน label (เก็บอ้างอิงกันภาพหาย)
        self._login_server_img = None                  # ภาพชื่อเซิฟบน label (เก็บอ้างอิงกันภาพหาย)
        self.heal_running = threading.Event()          # เฝ้าหลอดเลือด+ฮีลอัตโนมัติ
        self.aim_preview_running = threading.Event()   # หน้าต่างทดสอบการมองเห็น
        self._preview_win = None
        self._pv = {}                                  # ค่าที่หน้าต่างทดสอบใช้ (อ่านจาก UI ฝั่งเธรดหลัก)
        self._aim_cal = None                           # ผลจูนเล็งอัตโนมัติ {"kx","ky"} (px จอ/px แผนที่)
        self._tuning = False
        self._mon_learner = MonsterLearner()           # เรียนรูปมอนของแมพนี้เอง (เล็งแม่นขึ้น)
        self._pad = PadController()                    # จอยเสมือน (โหมดให้เกมเล็งเอง)
        self._pad_cal = None                           # ค่าจูนทิศสติ๊ก (วัดเองตอนเริ่มฟาร์ม)
        self._pet_tracker = PetTracker()               # จับตาสัตว์เลี้ยงเก็บของ (จุดแดงที่ตามเรา)
        self._pv_tracker = PetTracker()                # ตัวจับตาแยกของหน้าต่างทดสอบ
        self.macro_playing = threading.Event()
        sw0 = self.winfo_screenwidth()
        # กรอบแผนที่ย่อเริ่มต้น (มุมขวาบน) — ย่อตามจอ ไม่งั้นบนโน้ตบุ๊กกรอบใหญ่เกินแผนที่จริง
        _s0 = ui_scale()
        self.aim_region = [sw0 - int(270 * _s0), int(60 * _s0),
                           sw0 - int(20 * _s0), int(320 * _s0)]
        # ประสานงานเดินออโต้กับระบบเฝ้าจุดยืน ไม่ให้แย่งปุ่ม WASD กัน
        self.walk_paused = threading.Event()      # ตั้ง = ขอให้เดินออโต้พักชั่วคราว
        self._wasd_held = set()                        # ปุ่ม WASD ที่ผู้ใช้กดค้างอยู่
        self._rstick_org = None                        # จุดที่เริ่มคลิกขวาค้าง (หมุนกล้อง)
        self._ovl_win = self._ovl_cv = self._ovl_home = None   # overlay จุดมาร์ค
        self._relog_busy = threading.Event()      # ตั้ง = มีเธรดออก-เข้าเกมทำงานอยู่จริง
        self.buff_casting = threading.Event()     # กำลังร่ายบัพหลัก — กดรัวพักก่อน
        self._team = {}                            # สถานะเครื่องอื่นในทีม
        self._team_next = 0.0
        self._last_channel = -1                   # แชนแนลที่สลับไปล่าสุด (ไว้วนหาแชนแนลถัดไป)
        self._walk_at_rest = threading.Event()    # ตั้ง = เดินออโต้ไม่ได้กดปุ่มค้างอยู่
        self._walk_at_rest.set()
        self._anchor_img = None                   # ภาพแผนที่อ้างอิงของจุดยืนที่มาร์คไว้
        self._anchor_dot = None                   # ตำแหน่งวงฟ้าตัวเราตอนมาร์คจุดยืน (วิธีหลัก)
        sw = self.winfo_screenwidth()
        self.anchor_region = [sw - int(270 * _s0), int(20 * _s0),
                             sw - int(20 * _s0), int(270 * _s0)]   # กรอบเริ่มต้น: มุมขวาบน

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
        self._deb_ev = threading.Event()         # ธงเปิดกันเม้าส์เบิ้ล
        self._deb_thr = 80                       # เกณฑ์ ms (แคชไว้ให้เธรดฮุคอ่าน)

        self._build_ui()
        self._load_config()
        self._load_macro_file()
        self._load_warp_macro()
        self._load_channel_macro()
        self._load_relog_macro()
        self._load_monsters()
        self._refresh_anchor_region_label()
        self._refresh_hotkey_ui()
        self._apply_topmost()
        self._start_hotkey_listener()
        threading.Thread(target=self._unstick_pause_loop, daemon=True).start()
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        # เช็คอัพเดทอัตโนมัติหลังเปิดโปรแกรม 3 วินาที แล้วเช็คซ้ำเป็นระยะ (แจ้งเตือนไว)
        self._notified_version = None            # เวอร์ชันที่เด้งแจ้งไปแล้ว (กันเด้งซ้ำ)
        self._update_check_interval_ms = 30 * 60 * 1000   # เช็คซ้ำทุก 30 นาที
        self.after(3000, self._schedule_update_check)
        # เก็บกวาดโฟลเดอร์แตกไฟล์ที่ค้างจากการอัพเดทครั้งก่อนๆ (กันดิสก์เต็มจนเปิดไม่ขึ้น)
        threading.Thread(target=self._clean_temp_startup, daemon=True).start()
        # ปักธง "เปิดขึ้นถึงหน้าจอแล้วจริง" ให้สคริปต์อัพเดทเห็น — ถ้าไม่มีธงนี้แปลว่า
        # ค้างอยู่ที่กล่อง error ตอนแตกไฟล์ (ดูตัวเช็คใน _update_exe)
        try:
            with open(os.path.join(tempfile.gettempdir(), "easymacro_started.flag"),
                      "w", encoding="utf-8") as _f:
                _f.write(APP_VERSION)
        except OSError:
            pass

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

        # ===== หน้าหลัก: การ์ดพับ/กางแทนแท็บ (ดีไซน์ FreeMacro) =====
        self.tabs = OnePage(self)
        self.tabs.pack(fill="both", expand=True, padx=12, pady=(6, 0))
        # ชื่อแท็บสั้นๆ — จอเล็ก/หน้าต่างแคบก็เห็นครบทุกแท็บ ไม่ตกขอบ
        tab_click = self.tabs.add("🖱️ คลิก")
        tab_spam = self.tabs.add("⌨️ กดรัว")
        tab_buff = self.tabs.add("⏰ บัพ")
        # หมวด "🎬 มาโคร" กับ "💚 ฮีล" ถอดออกจากหน้าตามคำสั่งผู้ใช้ 2026-08-01 —
        # widget ยังสร้างไว้ในเฟรมซ่อน เพราะ config/ระบบอื่น (relog/วาร์ป) อ้างถึงอยู่
        tab_macro = ctk.CTkFrame(self)
        tab_walk = self.tabs.add("🚶 เดิน")   # ระบบเฝ้าจุดยืน/ยึดจุด ถูกถอดออก 2026-08-01 (ผู้ใช้: ทำงานเพี้ยน)
        # แท็บ "🤖 บอท" ถอดออกชั่วคราว (v1.49.0) — ผู้ใช้ให้รอจนฟังก์ชันอื่นเสถียรก่อน
        self._hidden_aim_frame = ctk.CTkFrame(self)
        # แท็บ "เล็งมอน" ถอดออกแล้ว (v1.38.0) — ผู้ใช้ยืนยันว่าใช้งานจริงไม่ได้
        # ยังสร้างหน้าตาของมันไว้ใน "เฟรมซ่อน" เพราะ config เก่า/โค้ดส่วนอื่นยังอ้างถึงช่อง
        # ของแท็บนี้อยู่ — ซ่อนไว้จึงปลอดภัยกว่าไล่ลบทิ้งทั้งสาย
        self._hidden_point_frame = ctk.CTkFrame(self)
        tab_revive = self.tabs.add("☠️ เกิดใหม่")
        tab_heal = ctk.CTkFrame(self)   # ซ่อน (ดูคอมเมนต์ที่ tab_macro)
        # แท็บ Data ซ่อนไว้ก่อน — เข้าแล้วหน่วง+ข้อมูลยังไม่ดีพอ ค่อยปรับปรุงทีหลัง
        # (เปิดกลับ: ตั้ง SHOW_DATA_TAB = True)
        tab_data = self.tabs.add("📚 Data") if SHOW_DATA_TAB else None
        tab_hotkey = self.tabs.add("⚙️ ตั้งค่า")
        self._build_clicker_tab(tab_click)
        self._build_spammer_tab(tab_spam)
        self._build_buff_tab(tab_buff)
        self._build_macro_tab(tab_macro)
        self._build_walk_tab(tab_walk)
        self._build_point_tab(self._hidden_point_frame)   # ซ่อน ไม่ผูกกับแท็บ

        self._build_revive_tab(tab_revive)
        self._build_heal_tab(tab_heal)
        if tab_data is not None:
            self._build_data_tab(tab_data)
        self._build_hotkey_tab(tab_hotkey)
        # เปิดการ์ดหลักให้เห็นทันทีแบบ FreeMacro — หมวดใหญ่ (เดิน/เกิดใหม่/ตั้งค่า)
        # พับไว้ กดหัวข้อเมื่อจะใช้
        self.tabs.set("🖱️ คลิก")
        self.tabs.set("⌨️ กดรัว")
        self.tabs.set("⏰ บัพ")
        # อุ่นเครื่องแท็บทั้งหมดหลังหน้าต่างโผล่ — การวาดครั้งแรกของแต่ละแท็บแพงสุด
        # (300ms+) เผาทิ้งตอนเปิดโปรแกรมทีเดียว คลิกจริงของผู้ใช้จะเหลือ ~20-80ms
        self.after(500, self._warm_tabs)
        # สร้างของแท็บบอทไว้ในเฟรมซ่อน (ยังไม่โชว์) — ส่วนแจ้งเตือน/บอท Discord ที่เคย
        # อยู่ในนั้นจะไปโผล่ในแท็บ ⚙️ ตั้งค่าแทน ผ่าน self._notify_box
        self._build_aim_tab(self._hidden_aim_frame)

        # ===== แถบปุ่มลัดด้านล่าง =====
        footer = ctk.CTkFrame(self, corner_radius=0, fg_color="#1a1a1a")
        footer.pack(fill="x", side="bottom")
        self._footer = footer
        self.footer_label = ctk.CTkLabel(
            footer, text="", font=ctk.CTkFont(size=13), text_color="#bbbbbb",
            wraplength=530, justify="center")   # จอเล็ก/รายการปุ่มยาว ให้ขึ้นบรรทัดใหม่ ไม่ตกขอบ
        self.footer_label.pack(pady=6)

    # ---- 🔍 สแกนสกิลจากหน้าจอ (พอร์ตดีไซน์จาก FreeMacro — ผู้ใช้ชอบ 2026-08-01) ----
    # ตารางช่องสกิลของ SpiritVale วัดจากจอจริง 2560x1440: ช่องแรก (849,1037)
    # ขนาด 66px ระยะห่าง 85.8/87.5 — จอละเอียดอื่นคูณสเกลตามขนาดจอ
    SKILL_SCAN_KEYS = {(0, 0): "1", (0, 1): "2", (0, 2): "3", (0, 3): "4", (0, 4): "5",
                       (0, 5): "6", (0, 6): "7", (0, 7): "8", (0, 8): "9",
                       (1, 1): "e", (1, 2): "r", (1, 3): "t", (1, 4): "y",
                       (2, 0): "z", (2, 1): "x", (2, 2): "c", (2, 3): "v", (2, 4): "b"}

    def _scan_skill_bar(self):
        """แคปหน้าจอ อ่านตารางสกิลของเกม แล้วเปิดหน้าต่างให้จิ้มเลือกจากภาพสกิล

        ช่องที่มีสกิลดูจากความสดของสี (วัดจริง: มีสกิล sat>42, ช่องว่าง ~23-36)
        แต่ละช่องรู้ปุ่มประจำจากผังคีย์ของเกม (เว้นช่องปุ่มเม้าส์ M2-M4)"""
        from PIL import ImageGrab
        import numpy as np
        self.withdraw()              # หลบหน้าต่างตัวเองก่อนแคป กันบังแถบสกิล
        self.update()
        time.sleep(0.35)
        try:
            frame = ImageGrab.grab()
        finally:
            self.deiconify()
        w, h = frame.size
        sx, sy = w / 2560.0, h / 1440.0
        found = []
        for (r, c), key in sorted(self.SKILL_SCAN_KEYS.items()):
            x, y = int((849 + 85.8 * c) * sx), int((1037 + 87.5 * r) * sy)
            cw = max(24, int(66 * sy))
            crop = frame.crop((x, y, x + cw, y + cw))
            a = np.array(crop).astype(int)
            q = cw // 4
            sat = (a.max(axis=2) - a.min(axis=2))[q:cw - q, q:cw - q].mean()
            if sat > 41:
                found.append((key, crop))
        if not found:
            self._push_mini_log("⚠️ สแกนสกิลไม่เจอ — เกมเปิดอยู่ไหม/แถบสกิลโดนบังหรือเปล่า")
            return
        self._open_skill_picker(found)

    def _open_skill_picker(self, found):
        win = ctk.CTkToplevel(self)
        win.title("เลือกสกิลจากหน้าจอ")
        win.attributes("-topmost", True)
        # หน้าต่างหลักเป็น topmost อยู่ — ต้องดันหน้าเลือกขึ้นหน้าซ้ำหลังวาดเสร็จ
        # ไม่งั้นไปโผล่ข้างหลัง (เจอตอนทดสอบจริง)
        win.after(200, lambda: (win.lift(), win.focus_force()))
        ctk.CTkLabel(win, text="จิ้มที่ภาพสกิลเพื่อเลือกหน้าที่:  เทา = ไม่ใช้ → "
                              "เขียว ⚔️ กดรัว → ส้ม ⏰ บัพตามเวลา → ฟ้า 📌 บัพหลัก",
                     font=ctk.CTkFont(size=14)).pack(padx=14, pady=(12, 2))
        ctk.CTkLabel(win, text="สกิลที่เป็น ⏰ บัพ ตั้งรอบเวลา (วินาที) ได้ในช่องใต้ภาพ",
                     text_color="#888888").pack(padx=14, pady=(0, 6))
        grid = ctk.CTkFrame(win, fg_color="transparent")
        grid.pack(padx=14, pady=4)
        states, secs_entries = {}, {}
        self._skill_scan_imgs = []       # กันภาพโดนเก็บกวาดจนหาย
        colors = ["#333333", GREEN, "#b06010", "#2f6fb5"]
        tags = ["", " ⚔️", " ⏰", " 📌"]

        def cycle(key, btn):
            states[key] = (states[key] + 1) % 4
            btn.configure(fg_color=colors[states[key]],
                          text=f"{key.upper()}{tags[states[key]]}")
            secs_entries[key].configure(
                state="normal" if states[key] == 2 else "disabled",
                fg_color="#2a2a2a" if states[key] == 2 else "#1f1f1f")

        for i, (key, img) in enumerate(found):
            cimg = ctk.CTkImage(light_image=img, dark_image=img, size=(52, 52))
            self._skill_scan_imgs.append(cimg)
            states[key] = 0
            cellf = ctk.CTkFrame(grid, fg_color="transparent")
            cellf.grid(row=i // 6, column=i % 6, padx=4, pady=4)
            b = ctk.CTkButton(cellf, image=cimg, text=key.upper(), compound="top",
                              width=76, height=86, fg_color="#333333",
                              hover_color="#4a4a4a",
                              font=ctk.CTkFont(size=13, weight="bold"))
            b.configure(command=lambda k=key, bb=b: cycle(k, bb))
            b.pack()
            se = ctk.CTkEntry(cellf, width=76, justify="center")
            se.insert(0, "60")
            se.configure(state="disabled", fg_color="#1f1f1f")
            se.pack(pady=(3, 0))
            secs_entries[key] = se

        def apply():
            spam = [k for k, _ in found if states[k] == 1]
            buffs = [(k, secs_entries[k].get().strip() or "60")
                     for k, _ in found if states[k] == 2]
            mains = [k for k, _ in found if states[k] == 3]
            if spam:
                self.spam_keys.delete(0, "end")
                self.spam_keys.insert(0, ",".join(spam))
            picks = ([(k, s, False) for k, s in buffs]
                     + [(k, "", True) for k in mains])
            if picks:
                while len(self.buff_rows) < len(picks):
                    self._add_buff_row()
                for row in self.buff_rows:   # ล้างของเดิมก่อนเติมชุดใหม่
                    row["enabled"].deselect()
                    row["main"].deselect()
                    row["key"].delete(0, "end")
                for row, (k, s, is_main) in zip(self.buff_rows, picks):
                    row["key"].insert(0, k)
                    if s:
                        row["secs"].delete(0, "end")
                        row["secs"].insert(0, s)
                    if is_main:
                        row["main"].select()
                    row["enabled"].select()
                self._on_main_buff_toggle()
            self._save_config()
            self._push_mini_log(f"✅ ตั้งจากภาพสกิล: กดรัว {len(spam)} / "
                                f"บัพ {len(buffs)} / บัพหลัก {len(mains)}")
            win.destroy()

        ctk.CTkButton(win, text="✅ ใช้ค่าที่เลือก", height=40, fg_color=GREEN,
                      hover_color="#268c60", font=ctk.CTkFont(size=15, weight="bold"),
                      command=apply).pack(fill="x", padx=14, pady=(8, 12))

    def _warm_tabs(self):
        # หน้าเดียว (OnePage) วาดเฉพาะหมวดที่กางอยู่ — ไม่มีอะไรต้องอุ่นเครื่องแล้ว
        return
        try:
            cur = self.tabs.get()
            for name in self.tabs._names:
                self.tabs.set(name)
                self.update_idletasks()
            self.tabs.set(cur or "🖱️ คลิก")
        except Exception:
            pass

    @staticmethod
    def _tab_box(tab):
        """กล่องเนื้อหาของหมวด — หน้าเดียว (OnePage) มี scroll รวมอยู่แล้ว
        จึงเป็นเฟรมธรรมดา ห้ามใส่ scroll ซ้อน scroll"""
        box = ctk.CTkFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=8, pady=4)
        return box

    @staticmethod
    def _tab_box_legacy(tab):
        box = ctk.CTkScrollableFrame(tab, fg_color="transparent")
        box.pack(fill="both", expand=True, padx=2, pady=0)
        try:
            box._parent_canvas.configure(yscrollincrement=4)
        except Exception:
            pass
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
        self._pad_pick_btn(row1, self.spam_keys, append=True, width=40).pack(side="left", padx=6)
        ctk.CTkButton(row1, text="🔍 สแกนสกิลจากภาพ", width=160, fg_color="#444444",
                      hover_color="#555555", command=self._scan_skill_bar
                      ).pack(side="left", padx=6)
        ctk.CTkLabel(box, text="ใส่หลายปุ่มคั่นด้วยลูกน้ำ ( , ) โปรแกรมจะกดวนตามลำดับ\n"
                              "ปุ่มพิเศษพิมพ์ชื่อได้ เช่น space, enter, shift, f1\n"
                              "ปุ่มจอยใส่เป็น pad:RB pad:A pad:LT ... หรือกดปุ่ม 🎮 เลือกจากรูปจอยก็ได้",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(0, 4))

        row2 = ctk.CTkFrame(box)
        row2.pack(fill="x", pady=6)
        ctk.CTkLabel(row2, text="⏱️ กดทุกๆ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=10)
        self.spam_interval = ctk.CTkEntry(row2, width=90, justify="center")
        self.spam_interval.insert(0, "500")
        self.spam_interval.pack(side="left")
        ctk.CTkLabel(row2, text="มิลลิวินาที  (500 = กด 2 ครั้ง/วินาที)").pack(side="left", padx=8)

        ctk.CTkFrame(box, height=2, fg_color="#3a3a3a").pack(fill="x", pady=(10, 4))
        ctk.CTkLabel(box, text="🎮 ปุ่มจอย (กดรัวผ่านจอยเสมือน — ใช้ตอนเกมตั้ง input เป็นจอย)",
                     font=ctk.CTkFont(size=15, weight="bold")).pack(anchor="w", padx=8, pady=(2, 2))
        self._build_pad_picker(box)

        self.spammer_btn = ctk.CTkButton(
            box, text="▶  เริ่มกดปุ่มรัว  (F7)", height=52,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_spammer)
        self.spammer_btn.pack(fill="x", pady=(18, 6))

    # แผงเลือกปุ่มจอย: (ชื่อที่ใช้จริง, ป้ายที่โชว์, รูปทรง, x, y, ขนาด) — พิกัดอิงผืนผ้าใบ
    # ขนาด 420x230 แล้วค่อยคูณสเกลจอตอนวาด (จอโน้ตบุ๊กจะได้ไม่ล้น)
    PAD_MAP = [
        ("LT", "LT", "rect", 78, 18, 46, 22), ("RT", "RT", "rect", 342, 18, 46, 22),
        ("LB", "LB", "rect", 78, 48, 46, 22), ("RB", "RB", "rect", 342, 48, 46, 22),
        ("LEFT_THUMB", "L3", "circle", 104, 108, 44, 44),
        ("DPAD_UP", "▲", "rect", 152, 156, 24, 22), ("DPAD_DOWN", "▼", "rect", 152, 202, 24, 22),
        ("DPAD_LEFT", "◀", "rect", 129, 179, 22, 24), ("DPAD_RIGHT", "▶", "rect", 175, 179, 22, 24),
        ("Y", "Y", "circle", 316, 82, 30, 30), ("A", "A", "circle", 316, 142, 30, 30),
        ("X", "X", "circle", 286, 112, 30, 30), ("B", "B", "circle", 346, 112, 30, 30),
        ("BACK", "◱", "circle", 186, 106, 24, 24), ("START", "☰", "circle", 234, 106, 24, 24),
        ("RIGHT_THUMB", "R3", "circle", 268, 178, 44, 44),
    ]

    def _paint_pad(self, parent, on_click, scale=1.0):
        """วาดรูปจอยลงผืนผ้าใบใหม่ -> (canvas, {ชื่อปุ่ม: (รูปทรง, ข้อความ)})

        ใช้ซ้ำสองที่: แผงเลือกปุ่มกดรัว และหน้าต่าง "เลือกปุ่มจอย" ของช่องปุ่มอื่นๆ"""
        s = ui_scale() * scale
        c = tk.Canvas(parent, width=int(420 * s), height=int(230 * s), bg="#2b2b2b",
                      highlightthickness=0)
        # ตัวจอย: ไหล่บน + ลำตัวกลาง + ด้ามจับสองข้าง (วางตำแหน่งตามจอย Xbox จริง)
        body = "#3c3c3c"
        c.create_rectangle(96 * s, 62 * s, 324 * s, 150 * s, fill=body, outline="")
        c.create_oval(52 * s, 62 * s, 168 * s, 122 * s, fill=body, outline="")
        c.create_oval(252 * s, 62 * s, 368 * s, 122 * s, fill=body, outline="")
        c.create_oval(56 * s, 110 * s, 216 * s, 224 * s, fill=body, outline="")
        c.create_oval(204 * s, 110 * s, 364 * s, 224 * s, fill=body, outline="")
        items = {}
        for name, label, shape, x, y, bw, bh in self.PAD_MAP:
            x1, y1 = (x - bw / 2) * s, (y - bh / 2) * s
            x2, y2 = (x + bw / 2) * s, (y + bh / 2) * s
            mk = c.create_oval if shape == "circle" else c.create_rectangle
            item = mk(x1, y1, x2, y2, fill="#555555", outline="#777777", width=1)
            txt = c.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=label,
                                fill="#dddddd", font=("Segoe UI", int(10 * s), "bold"))
            items[name] = (item, txt)
            for tag in (item, txt):
                c.tag_bind(tag, "<Button-1>", lambda _e, n=name: on_click(n))
        return c, items

    def _collapsible(self, parent, title, opened=False):
        """หัวข้อพับได้ -> คืนกล่องข้างในให้เอาของไปใส่ (แท็บตั้งค่ายาวมากจนหาของไม่เจอ)"""
        wrap = ctk.CTkFrame(parent, fg_color="transparent")
        wrap.pack(fill="x", pady=(6, 0))
        body = ctk.CTkFrame(parent)
        state = {"open": opened}

        def toggle():
            if state["open"]:
                body.pack_forget()
                btn.configure(text="▶  " + title)
            else:
                body.pack(fill="x", pady=(0, 4))
                btn.configure(text="▼  " + title)
            state["open"] = not state["open"]

        btn = ctk.CTkButton(wrap, text=("▼  " if opened else "▶  ") + title,
                            anchor="w", height=34, fg_color="#3a3a3a",
                            hover_color="#4a4a4a", font=ctk.CTkFont(size=15, weight="bold"),
                            command=toggle)
        btn.pack(fill="x", padx=4)
        if opened:
            body.pack(fill="x", pady=(0, 4))
        return body

    def _pad_pick_btn(self, parent, entry, append=False, width=34):
        """ปุ่ม 🎮 ข้างช่องกรอกปุ่ม — กดแล้วเปิดรูปจอยให้เลือก (ทุกช่องในโปรแกรมมีได้)"""
        return ctk.CTkButton(parent, text="🎮", width=width, fg_color="#444444",
                             hover_color="#555555",
                             command=lambda: self.pick_pad_button(entry, append))

    def _pad_btn_label(self, name):
        for n, lb, *_ in self.PAD_MAP:
            if n == name:
                return lb
        return name

    def pick_pad_button(self, entry, append=False, raw=False):
        """เปิดหน้าต่างรูปจอยให้คลิกเลือกปุ่ม แล้วเติม "pad:XX" ลงช่องที่กดมา"""
        win = ctk.CTkToplevel(self)
        win.title("เลือกปุ่มจอย")
        win.attributes("-topmost", True)
        ctk.CTkLabel(win, text="คลิกปุ่มบนจอยที่จะให้กด (จะเติมเป็น pad:ชื่อปุ่ม ในช่อง)",
                     text_color="#aaaaaa").pack(padx=12, pady=(12, 4))
        holder = ctk.CTkFrame(win, fg_color="transparent")
        holder.pack(padx=12, pady=(0, 12))

        def choose(name):
            token = name if raw else ("pad:" + name)
            cur = entry.get().strip()
            entry.delete(0, tk.END)
            entry.insert(0, (cur + "," + token) if (append and cur) else token)
            self._save_config()
            win.destroy()
        c, _items = self._paint_pad(holder, choose)
        c.pack()
        win.after(120, win.lift)

    def _build_pad_picker(self, parent):
        """รูปจอยให้คลิกเลือกปุ่มที่จะกดรัว — เห็นภาพว่าปุ่มไหนอยู่ตรงไหนบนจอยจริง"""
        self.pad_spam = set()
        wrap = ctk.CTkFrame(parent)
        wrap.pack(fill="x", pady=(2, 6))
        self.pad_canvas, self._pad_items = self._paint_pad(wrap, self._toggle_pad_btn)
        self.pad_canvas.pack(side="left", padx=12, pady=8)
        c = self.pad_canvas
        side = ctk.CTkFrame(wrap, fg_color="transparent")
        side.pack(side="left", fill="both", expand=True, padx=(4, 10))
        ctk.CTkLabel(side, text="คลิกปุ่มบนรูปจอยเพื่อเลือก\n(เลือกได้หลายปุ่ม กดวนตามลำดับ)",
                     text_color="#888888", justify="left").pack(anchor="w", pady=(10, 4))
        self.pad_spam_label = ctk.CTkLabel(side, text="ยังไม่ได้เลือกปุ่มจอย",
                                           text_color="#aaaaaa", justify="left", wraplength=260)
        self.pad_spam_label.pack(anchor="w")
        ctk.CTkButton(side, text="ล้างที่เลือก", width=110, fg_color="#444444",
                      hover_color="#555555", command=self._clear_pad_spam
                      ).pack(anchor="w", pady=8)

    def _press_token(self, token, bg_hwnd=None):
        """กดปุ่มตามที่กรอกไว้ — รับได้ทั้งปุ่มคีย์บอร์ดและปุ่มจอย ("pad:RB")

        ทำเป็นตัวกลางตัวเดียวเพราะผู้ใช้ขอให้ "ทุกฟังก์ชันกดปุ่มจอยได้" (2026-07-28)
        ทุกลูป (บัพ/ฮีล/กดรัว/สกิลบอท/ร่ายบัพหลังเกิดใหม่) เรียกผ่านตัวนี้ตัวเดียว"""
        if not token:
            return
        t = str(token).strip()
        low = t.lower()
        if low.startswith("pad:"):
            name = t[4:].strip().upper()
            if not self._pad.start(on_log=self._push_mini_log):
                self._push_mini_log(f"🎮 เปิดจอยเสมือนไม่ได้ — กดปุ่มจอย {name} ไม่ได้")
                return
            self._pad.press(name)
            return
        if low in ("leftclick", "left", "click"):
            self.mouse_ctl.click(Button.left)
            return
        if low in ("rightclick", "right"):
            self.mouse_ctl.click(Button.right)
            return
        if bg_hwnd:
            bg_key_press(bg_hwnd, low)
        else:
            pydirectinput.press(low)

    def _toggle_pad_btn(self, name):
        if name in self.pad_spam:
            self.pad_spam.discard(name)
        else:
            self.pad_spam.add(name)
        self._refresh_pad_picker()
        self._save_config()

    def _clear_pad_spam(self):
        self.pad_spam.clear()
        self._refresh_pad_picker()
        self._save_config()

    def _refresh_pad_picker(self):
        for name, (item, txt) in self._pad_items.items():
            on = name in self.pad_spam
            self.pad_canvas.itemconfigure(item, fill=GREEN if on else "#555555",
                                          outline="#8ee0b8" if on else "#777777")
            self.pad_canvas.itemconfigure(txt, fill="#ffffff" if on else "#dddddd")
        picked = [lb for n, lb, *_ in self.PAD_MAP if n in self.pad_spam]
        self.pad_spam_label.configure(
            text=("เลือกไว้: " + " , ".join(picked)) if picked else "ยังไม่ได้เลือกปุ่มจอย",
            text_color=GREEN if picked else "#aaaaaa")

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

        # ช่องบัพ — เริ่ม 5 ช่อง กดปุ่ม ➕ เพิ่มได้เรื่อยๆ (สายพระ/ซัพบัพเยอะ 5 ช่องไม่พอ)
        self.buff_rows = []
        self._buff_holder = ctk.CTkFrame(box, fg_color="transparent")
        self._buff_holder.pack(fill="x")
        for i in range(5):
            self._add_buff_row(i)
        addrow = ctk.CTkFrame(box, fg_color="transparent")
        addrow.pack(fill="x", pady=(2, 0))
        ctk.CTkButton(addrow, text="➕ เพิ่มช่องบัพ", width=150, fg_color="#444444",
                      hover_color="#555555", command=lambda: self._add_buff_row()
                      ).pack(side="left", padx=(14, 6), pady=4)
        ctk.CTkButton(addrow, text="➖ ลบช่องล่างสุด", width=150, fg_color="#444444",
                      hover_color="#555555", command=self._remove_buff_row
                      ).pack(side="left", padx=(0, 6), pady=4)
        self.buff_count_label = ctk.CTkLabel(addrow, text=f"ตอนนี้มี {len(self.buff_rows)} ช่อง",
                                             text_color="#888888")
        self.buff_count_label.pack(side="left", padx=6)

        rowg = ctk.CTkFrame(box)
        rowg.pack(fill="x", pady=(6, 0))
        ctk.CTkLabel(rowg, text="⏳ หน่วงระหว่างบัพ", font=ctk.CTkFont(size=14)).pack(side="left", padx=(12, 6), pady=8)
        self.buff_gap = ctk.CTkEntry(rowg, width=90, justify="center")
        self.buff_gap.insert(0, "800")
        self.buff_gap.pack(side="left")
        ctk.CTkLabel(rowg, text="มิลลิวินาที — ร่ายบัพ 1 ตัวแล้วเว้นช่วงก่อนกดตัวถัดไป (กันร่ายชนกัน)").pack(side="left", padx=8)

        ctk.CTkLabel(box, text="ติ๊ก ✔ เฉพาะช่องที่จะใช้  เริ่มทำงานแล้วจะกดทีละตัวตามคิว เว้นช่วงตามหน่วงที่ตั้ง แล้วนับเวลารอบถัดไป",
                     text_color="#888888").pack(anchor="w", padx=4, pady=(6, 0))

        # ---- เช็คสถานะบัพจากไอคอนมุมซ้ายบน (ใต้แถบเลือด/มานา) ----
        ctk.CTkFrame(box, height=2, fg_color="#3a3a3a").pack(fill="x", pady=(10, 4))
        ctk.CTkLabel(box, text="🔍 เช็คสถานะบัพจากไอคอนมุมซ้ายบน (แถวใต้หลอดเลือด/มานา)",
                     font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=8)
        bs1 = ctk.CTkFrame(box)
        bs1.pack(fill="x", pady=4)
        ctk.CTkButton(bs1, text="🔍 เช็คตอนนี้", width=120, fg_color="#444444",
                      hover_color="#555555",
                      command=self._check_buffs_now).pack(side="left", padx=(10, 6), pady=8)
        ctk.CTkLabel(bs1, text="บัพครบ =", font=ctk.CTkFont(size=14)).pack(side="left", padx=(8, 4))
        self.buff_full_n = ctk.CTkEntry(bs1, width=52, justify="center")
        self.buff_full_n.insert(0, "0")
        self.buff_full_n.pack(side="left")
        ctk.CTkLabel(bs1, text="ไอคอน").pack(side="left", padx=(4, 8))
        ctk.CTkButton(bs1, text="📌 จำค่าตอนนี้", width=130, fg_color="#444444",
                      hover_color="#555555",
                      command=self._mark_buff_full).pack(side="left", padx=4)
        self.buff_check_label = ctk.CTkLabel(box, text="กด 🔍 เช็คตอนนี้ เพื่อดูว่าตอนนี้มีบัพกี่ตัว",
                                             text_color="#888888", justify="left")
        self.buff_check_label.pack(anchor="w", padx=12, pady=(2, 2))
        self.buff_smart = ctk.CTkSwitch(
            box, text="⏭ ข้ามการกดบัพถ้าไอคอนครบแล้ว (ไม่ร่ายซ้ำ ประหยัดมานา ไม่ขัดจังหวะตี)",
            font=ctk.CTkFont(size=14), command=self._save_config)
        self.buff_smart.pack(anchor="w", padx=12, pady=(2, 4))
        ctk.CTkLabel(box, text="วิธีใช้: ร่ายบัพให้ครบเองก่อน แล้วกด 📌 จำค่าตอนนี้ (บอทจะจำว่าครบ = กี่ไอคอน)\n"
                              "จากนั้นเปิดสวิตช์ ⏭ — บอทจะกดบัพเฉพาะตอนไอคอนหาย (บัพหมดอายุ/ตายแล้วเกิดใหม่)",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(0, 4))

        ctk.CTkButton(box, text="🔍 สแกนสกิลจากหน้าจอ — จิ้มเลือกบัพจากภาพ (ตั้งเวลา/บัพหลักได้เลย)",
                      height=36, fg_color="#444444", hover_color="#555555",
                      command=self._scan_skill_bar).pack(fill="x", pady=(6, 0))

        self.buff_btn = ctk.CTkButton(
            box, text="▶  เริ่มกดบัพ  (F10)", height=52,
            font=ctk.CTkFont(size=17, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=self.toggle_buff)
        self.buff_btn.pack(fill="x", pady=(14, 6))

    def count_buff_icons(self):
        """นับไอคอนสถานะบัพบนจอตอนนี้ -> จำนวน (หาแถบมานาเป็นหลักอ้างอิงตำแหน่ง)

        ห้าม raise ออกไปเด็ดขาด — ถูกเรียกจากลูปเฝ้าตาย/กดบัพ ถ้าแคปจอพลาดแล้วเด้ง
        ออกไปจะลากให้ระบบทั้งลูปหยุด (บทเรียนจริง 2026-07-28)"""
        zone = buff_zone((0, 0), None)
        try:
            origin = (0, 0)
            wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
            if wins:
                origin = window_origin(wins[0][0])
            mp = find_mp_bar(origin)
            if mp is None:
                mp = find_hp_bar(origin)
                if mp is not None:   # ไม่เจอแถบมานา — ใช้แถบเลือดแล้วเลื่อนลงมา 1 แถว
                    mp = [mp[0], mp[1] + (mp[3] - mp[1]), mp[2], mp[3] + (mp[3] - mp[1])]
            zone = buff_zone(origin, mp)
            return len(find_buff_icons(grab_bgr(zone))), zone
        except Exception:
            return 0, zone

    def _buff_full_n(self):
        try:
            return max(0, int(self.buff_full_n.get()))
        except ValueError:
            return 0

    def _check_buffs_now(self):
        """ปุ่มเช็คสถานะบัพ — บอกว่าตอนนี้มีไอคอนกี่อัน ครบตามที่จำไว้ไหม"""
        def work():
            n, zone = self.count_buff_icons()
            need = self._buff_full_n()
            if need and n >= need:
                txt, col = f"✅ บัพครบ ({n}/{need} ไอคอน)", GREEN
            elif need:
                txt, col = f"⚠️ บัพไม่ครบ — มี {n} จาก {need} ไอคอน (บางตัวหมดอายุแล้ว)", ORANGE
            elif n:
                txt, col = (f"🔍 ตอนนี้มี {n} ไอคอน — ถ้านี่คือครบแล้ว กด 📌 จำค่าตอนนี้", GREEN)
            else:
                txt, col = ("🔍 ไม่เจอไอคอนบัพเลย — ยังไม่ได้ร่ายบัพ หรือมองไม่เห็น "
                            "(ต้องเปิดเกมให้เห็นมุมซ้ายบน ไม่มีอะไรบัง)"), ORANGE
            self.after(0, lambda: self.buff_check_label.configure(text=txt, text_color=col))
        threading.Thread(target=work, daemon=True).start()

    def _mark_buff_full(self):
        """จำว่า 'บัพครบ' = จำนวนไอคอนที่เห็นตอนนี้"""
        def work():
            n, _z = self.count_buff_icons()
            def apply():
                self.buff_full_n.delete(0, tk.END)
                self.buff_full_n.insert(0, str(n))
                self._save_config()
                if n:
                    self.buff_check_label.configure(
                        text=f"📌 จำแล้ว: บัพครบ = {n} ไอคอน — เปิดสวิตช์ ⏭ ให้บอทเช็คก่อนกดบัพได้เลย",
                        text_color=GREEN)
                else:
                    self.buff_check_label.configure(
                        text="⚠️ ไม่เห็นไอคอนบัพเลย — ร่ายบัพให้ครบก่อนแล้วค่อยกดจำค่า",
                        text_color=ORANGE)
            self.after(0, apply)
        threading.Thread(target=work, daemon=True).start()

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
                is_main = bool(row["main"].get())
                try:
                    secs = float(row["secs"].get())
                except ValueError:
                    secs = 0
                # บัพหลักไม่ต้องใส่วินาที — ติดยาวอยู่แล้ว ระบบเช็คไอคอนเองทุก 2 นาที
                # (ผู้ใช้ขอ 2026-07-30: ติ๊กหลักแล้วช่องวินาทีควรปล่อยว่างได้)
                if is_main and secs < 1:
                    secs = 120.0
                if not key or secs < 1:
                    row["status"].configure(text="⚠️ กรอกปุ่มและวินาที (อย่างน้อย 1)",
                                            text_color=ORANGE)
                    return
                buffs.append({"idx": i, "key": key, "secs": secs, "main": is_main})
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
            self._unstick_if_idle("เริ่มกดบัพ")
            self.buff_running.set()
            threading.Thread(target=self._buff_loop, args=(buffs, gap, bg_hwnd),
                             daemon=True).start()
        self._update_buff_ui()

    def _add_buff_row(self, i=None):
        """สร้างช่องบัพ 1 แถว — กด ➕ เพิ่มได้ไม่จำกัด (พระบัพ 10+ ตัวก็ใส่ครบ)"""
        i = len(self.buff_rows) if i is None else i
        row = ctk.CTkFrame(self._buff_holder)
        row.pack(fill="x", pady=3)
        enabled = ctk.CTkCheckBox(row, text="", width=50)
        enabled.pack(side="left", padx=(14, 0), pady=7)
        main = ctk.CTkCheckBox(row, text="หลัก", width=58, checkbox_width=17,
                               checkbox_height=17, font=ctk.CTkFont(size=11),
                               command=lambda: self._on_main_buff_toggle())
        main.pack(side="left", padx=(0, 2))
        key = ctk.CTkEntry(row, width=90, justify="center",
                           placeholder_text=f"เช่น f{i + 1}")
        key.pack(side="left", padx=(4, 2))
        self._pad_pick_btn(row, key).pack(side="left", padx=(0, 4))
        secs = ctk.CTkEntry(row, width=110, justify="center", placeholder_text="เช่น 60")
        secs.pack(side="left", padx=4)
        status = ctk.CTkLabel(row, text="—", text_color="#888888", anchor="w")
        status.pack(side="left", padx=8, fill="x", expand=True)
        self.buff_rows.append({"enabled": enabled, "key": key, "secs": secs,
                               "status": status, "frame": row, "main": main})
        if hasattr(self, "buff_count_label"):
            self.buff_count_label.configure(text=f"ตอนนี้มี {len(self.buff_rows)} ช่อง")
        return self.buff_rows[-1]

    def _on_main_buff_toggle(self):
        """ติ๊ก "หลัก" = ช่องวินาทีไม่ต้องกรอก (จางลงให้เห็นชัด) / เอาติ๊กออก = เปิดคืน"""
        for row in self.buff_rows:
            try:
                if row["main"].get():
                    row["secs"].configure(state="disabled", placeholder_text="ไม่ต้องใส่")
                else:
                    row["secs"].configure(state="normal")
            except Exception:
                pass
        self._save_config()

    def _profile_names(self):
        try:
            return sorted(os.path.splitext(f)[0] for f in os.listdir(PROFILE_DIR)
                          if f.endswith(".json"))
        except OSError:
            return []

    def _save_profile(self):
        """เก็บการตั้งค่าปัจจุบันทั้งชุดเป็นโปรไฟล์ (ไฟล์ละตัวละคร)"""
        import shutil
        bad = set('\\/:*?"<>|')
        name = "".join(c for c in self.profile_name.get().strip() if c not in bad)
        if not name:
            self.profile_label.configure(text="⚠️ พิมพ์ชื่อโปรไฟล์ก่อน (เช่น พระ / วิซ)",
                                         text_color=ORANGE)
            return
        try:
            self._save_config()
            os.makedirs(PROFILE_DIR, exist_ok=True)
            shutil.copyfile(CONFIG_FILE, os.path.join(PROFILE_DIR, name + ".json"))
            self.profile_pick.configure(values=self._profile_names())
            self.profile_pick.set(name)
            self.profile_label.configure(text=f"✅ บันทึกโปรไฟล์ \"{name}\" แล้ว",
                                         text_color=GREEN)
        except Exception as e:
            self.profile_label.configure(text=f"⚠️ {str(e) or type(e).__name__}", text_color=RED)

    def _load_profile(self):
        """โหลดโปรไฟล์: หยุดทุกฟังก์ชัน เขียนทับ config แล้วเปิดโปรแกรมใหม่ให้เอง

        เปิดใหม่ทั้งตัวเพราะการตั้งค่ากระจายอยู่หลายร้อยช่อง การไล่ยัดค่าสดๆ เสี่ยงตกหล่น
        — เปิดใหม่ = ทุกช่องถูกอ่านจาก config เหมือนเปิดโปรแกรมปกติ ชัวร์กว่า"""
        import shutil
        import subprocess
        name = self.profile_pick.get()
        path = os.path.join(PROFILE_DIR, name + ".json")
        if not os.path.isfile(path):
            self.profile_label.configure(text="⚠️ ยังไม่มีโปรไฟล์ให้โหลด — บันทึกก่อน",
                                         text_color=ORANGE)
            return
        try:
            self._stop_all_actions()
            shutil.copyfile(path, CONFIG_FILE)
            self.profile_label.configure(text=f"📂 โหลด \"{name}\" — กำลังเปิดโปรแกรมใหม่...",
                                         text_color=GREEN)
            if getattr(sys, "frozen", False):
                subprocess.Popen([sys.executable])
            else:
                subprocess.Popen([sys.executable, os.path.abspath(__file__)])
            self.after(600, self.destroy)
        except Exception as e:
            self.profile_label.configure(text=f"⚠️ {str(e) or type(e).__name__}", text_color=RED)

    def _remove_buff_row(self):
        """ลบช่องบัพล่างสุด (เหลืออย่างน้อย 1 ช่อง) — คู่กับปุ่ม ➕ เพิ่มช่องบัพ"""
        if len(self.buff_rows) <= 1:
            self.buff_count_label.configure(text="เหลือช่องเดียว ลบไม่ได้")
            return
        if self.buff_running.is_set():
            self.buff_count_label.configure(text="⚠️ หยุดกดบัพก่อนค่อยลบช่อง")
            return
        row = self.buff_rows.pop()
        try:
            row["frame"].pack_forget()
            self.after(0, row["frame"].destroy)   # ทำลายบนเธรดหลักเสมอ (กัน TclError)
        except Exception:
            pass
        self.buff_count_label.configure(text=f"ตอนนี้มี {len(self.buff_rows)} ช่อง")
        self._save_config()

    def _cast_main_buff(self, b, bg_hwnd=None, tries=3):
        """ร่าย "บัพหลัก" ให้ติดชัวร์: พักกดรัว → กด → เช็คไอคอนว่าขึ้นจริง → ไม่ขึ้นกดซ้ำ

        บัพหลักของแต่ละอาชีพกดครั้งเดียวติดยาว แต่ตอนกดรัวทำงานอยู่ ปุ่มบัพมักถูกกลืน
        (เกมกำลังร่ายสกิลอื่น) — ผู้ใช้เจอจริง 2026-07-30 ว่าบัพแทบไม่เคยติด
        จึงหยุดกดรัวชั่วคราว แล้วยืนยันจากจำนวนไอคอนใต้หลอดเลือดว่าเพิ่มขึ้นจริง"""
        self.buff_casting.set()
        try:
            time.sleep(0.4)          # ให้ปุ่มรัวที่ค้างในคิวเกมระบายออกก่อน
            for attempt in range(1, tries + 1):
                try:
                    before, _z = self.count_buff_icons()
                except Exception:
                    before = -1
                self._press_token(b["key"], bg_hwnd)
                time.sleep(1.4)      # รอเกมร่ายจบ + ไอคอนขึ้น
                try:
                    after, _z = self.count_buff_icons()
                except Exception:
                    after = -1
                full = self._buff_full_n()
                if before >= 0 and (after > before or (full and after >= full)):
                    self.after(0, self._set_buff_status, b["idx"],
                               f"✅ บัพหลักติดแล้ว (ไอคอน {before}→{after})", GREEN)
                    return True
                self.after(0, self._set_buff_status, b["idx"],
                           f"🔁 บัพหลักยังไม่ขึ้น — กดใหม่ {attempt}/{tries}", ORANGE)
                time.sleep(0.5)
            self.after(0, self._set_buff_status, b["idx"],
                       "⚠️ กด 3 รอบไอคอนไม่ขึ้น (มานาพอไหม? ปุ่มถูกช่องไหม?)", RED)
            return False
        finally:
            self.buff_casting.clear()

    def _buff_loop(self, buffs, gap, bg_hwnd=None):
        """กดบัพทีละตัวตามคิว — บัพร่ายพร้อมกันไม่ได้ เลยเว้นช่วง gap วิ หลังร่ายแต่ละตัว
        ตัวที่ถึงเวลาแต่ยังติดหน่วงจะรอคิว แล้วโดนกดทันทีที่พ้นช่วงหน่วง"""
        now = time.time()
        for b in buffs:
            b["next"] = now   # รอบแรกทุกตัวเข้าคิวทันที (ทยอยกดตามหน่วง)
        last_press = 0.0
        last_ui = 0.0
        # โหมดเช็คไอคอน: กดบัพเฉพาะตอนไอคอนไม่ครบ (0 = ปิด / ยังไม่ได้จำค่า)
        smart_need = self._buff_full_n() if bool(self.buff_smart.get()) else 0
        check_next = 0.0
        while self.buff_running.is_set():
            if self.relog_active.is_set():
                # กำลังออกเกมเข้าใหม่ — ห้ามกดปุ่ม (จะไปพิมพ์ใส่หน้าล็อกอิน) รอจนกลับเข้าเกม
                while self.relog_active.is_set() and self.buff_running.is_set():
                    time.sleep(0.3)
                if bg_hwnd:   # หน้าต่างเกมเปิดใหม่ = hwnd เดิมตายแล้ว ต้องหาใหม่
                    wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
                    if wins:
                        bg_hwnd = wins[0][0]
                # ตายแล้วบัพหลุดหมด — ถ้าเปิดร่ายบัพใหม่ไว้ ระบบเกิดใหม่ร่ายให้แล้ว นับรอบใหม่
                now = time.time()
                recast = bool(self.rebuff_on.get())
                for b in buffs:
                    b["next"] = now + (b["secs"] if recast else 0)
                continue
            if bg_hwnd and not _user32.IsWindow(bg_hwnd):
                self.buff_running.clear()   # หน้าต่างเกมถูกปิด — หยุดเอง
                break
            now = time.time()
            due = [b for b in buffs if now >= b["next"]]
            if due and smart_need and now >= check_next:
                # โหมดเช็คไอคอน: ถึงเวลาแล้วก็ยังไม่กด ถ้าไอคอนบัพยังครบอยู่
                # (บัพยังไม่หมดอายุจริง) — ไม่ร่ายซ้ำ ประหยัดมานาและไม่ขัดจังหวะตี
                check_next = now + 2.0
                try:
                    have, _z = self.count_buff_icons()
                except Exception:
                    have = 0
                if have >= smart_need:
                    for b in due:
                        b["next"] = now + 3.0   # ครบอยู่ — เลื่อนไปเช็คใหม่อีก 3 วิ
                    due = []
                    if now - last_ui >= 0.5:
                        last_ui = now
                        for b in buffs:
                            self.after(0, self._set_buff_status, b["idx"],
                                       f"✅ บัพครบอยู่ ({have}/{smart_need} ไอคอน) — ยังไม่ต้องร่าย",
                                       GREEN)
            if due and now - last_press >= gap:
                b = due[0]   # กดตัวเดียวต่อรอบหน่วง เรียงตามลำดับช่องบนจอ
                try:
                    if b.get("main"):
                        ok = self._cast_main_buff(b, bg_hwnd)
                        # บัพหลักติดแล้วอยู่ยาว — เช็คซ้ำห่างๆ พอ (ไอคอนหายค่อยร่ายใหม่)
                        b["next"] = time.time() + (max(b["secs"], 120) if ok else 8)
                    else:
                        self._press_token(b["key"], bg_hwnd)
                        b["next"] = now + b["secs"]
                except Exception:
                    b["next"] = now + b["secs"]
                last_press = time.time()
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
        row = self.buff_rows[idx]
        key = (text, color)
        if row.get("_status_last") == key:
            return   # ข้อความเดิม — ไม่ต้องวาดใหม่ (ลดภาระ UI ตอนบัพวนเช็คถี่ๆ)
        row["_status_last"] = key
        row["status"].configure(text=text, text_color=color)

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

        ctk.CTkLabel(box, text="เดินอัตโนมัติด้วยปุ่ม W A S D ตามรูปแบบที่เลือก",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", pady=(4, 10))

        row1 = ctk.CTkFrame(box)
        row1.pack(fill="x", pady=6)
        # เลือกรูปแบบเป็นเมนูดรอปดาวน์ — เดิมเรียงเป็นปุ่มยาวออกข้างจนล้นหน้าต่าง
        ctk.CTkLabel(row1, text="🧭 รูปแบบเดิน", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 8), pady=10)
        self.walk_pattern = ctk.CTkOptionMenu(row1, values=list(WALK_PATTERNS), width=210,
                                              command=lambda _v: self._save_config())
        self.walk_pattern.set("⭕ วงกลม")
        self.walk_pattern.pack(side="left")
        ctk.CTkLabel(row1, text="ตัวอักษร", font=ctk.CTkFont(size=13)
                     ).pack(side="left", padx=(14, 4))
        self.walk_letters = ctk.CTkEntry(row1, width=80, justify="center",
                                         placeholder_text="AZ")
        self.walk_letters.insert(0, "A")
        self.walk_letters.pack(side="left")
        ctk.CTkLabel(box, text="ตัวอักษรใช้กับรูปแบบ 🔤 เท่านั้น — พิมพ์ได้หลายตัว เดินไล่ทีละตัว",
                     text_color="#888888").pack(anchor="w", padx=14)

        row_in = ctk.CTkFrame(box)
        row_in.pack(fill="x", pady=6)
        ctk.CTkLabel(row_in, text="🎮 เดินด้วย", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 10), pady=10)
        self.walk_input = ctk.CTkSegmentedButton(
            row_in, values=list(WALK_INPUTS), command=lambda _v: self._save_config())
        self.walk_input.set(WALK_INPUTS[0])
        self.walk_input.pack(side="left")
        ctk.CTkLabel(box, text="จอย = สติ๊กอนาล็อก ได้ทุกองศา / คีย์บอร์ด = WASD 8 ทิศ",
                     text_color="#888888").pack(anchor="w", padx=14)

        # แถวตั้งค่าตามเพื่อน: สร้าง widget ไว้ (config/โค้ดอ้างถึง) แต่ไม่ pack —
        # ฟีเจอร์ถูกถอดออกจากหน้าจอตามคำขอผู้ใช้ 2026-08-01
        row_fw = ctk.CTkFrame(box)
        ctk.CTkLabel(row_fw, text="🤝 ตามเพื่อนห่าง", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 6), pady=10)
        self.follow_gap = ctk.CTkEntry(row_fw, width=80, justify="center")
        self.follow_gap.insert(0, "25")
        self.follow_gap.pack(side="left")
        ctk.CTkLabel(row_fw, text="px", text_color="#888888").pack(side="left", padx=(4, 8))
        row_wp = ctk.CTkFrame(box)
        row_wp.pack(fill="x", pady=6)
        self.wasd_pad = ctk.CTkSwitch(
            row_wp, text="🎮 คุมเอง: W A S D เดิน + คลิกขวาค้างลาก = หมุนกล้อง",
            font=ctk.CTkFont(size=14), command=self._toggle_wasd_pad)
        self.wasd_pad.pack(side="left", padx=(12, 6), pady=8)
        ctk.CTkLabel(row_wp, text="(ใช้ตอนเกมตั้ง input เป็นจอย แล้วกด WASD เดินไม่ได้)",
                     text_color="#888888").pack(side="left", padx=6)

        row_map = ctk.CTkFrame(box)
        row_map.pack(fill="x", pady=6)
        ctk.CTkLabel(row_map, text="🗺 กรอบแผนที่", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 6), pady=8)
        ctk.CTkButton(row_map, text="🎯 จัดให้ตัวเราอยู่กลาง", width=180, fg_color="#444444",
                      hover_color="#555555", command=self._center_map_region
                      ).pack(side="left", padx=4)
        ctk.CTkButton(row_map, text="✏️ ลากกรอบเอง", width=140, fg_color="#444444",
                      hover_color="#555555", command=self._pick_aim_region
                      ).pack(side="left", padx=4)
        ctk.CTkButton(row_map, text="📐 จูนความเร็ว", width=130, fg_color="#444444",
                      hover_color="#555555", command=self._tune_map_speed
                      ).pack(side="left", padx=4)
        self.map_speed = ctk.CTkEntry(row_map, width=60, justify="center")
        self.map_speed.insert(0, "0")
        self.map_speed.pack(side="left", padx=(4, 2))
        ctk.CTkLabel(row_map, text="px/วิ", text_color="#888888").pack(side="left")
        self.map_region_label = ctk.CTkLabel(row_map, text="", text_color="#888888")
        self.map_region_label.pack(side="left", padx=8)

        # แถว "กรอบฟาร์มของบอท": สร้าง widget ไว้ (config อ้างถึง) แต่ไม่ pack —
        # ฟีเจอร์บอทถูกถอดออกทุกหน้าจอตามคำสั่งผู้ใช้ 2026-08-01
        row_fz = ctk.CTkFrame(box)
        ctk.CTkLabel(row_fz, text="🚧 กรอบฟาร์มของบอท", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 6), pady=8)
        self.farm_zone_px = ctk.CTkEntry(row_fz, width=70, justify="center")
        self.farm_zone_px.insert(0, "70")
        self.farm_zone_px.bind("<KeyRelease>", lambda _e: self._sync_farm_zone())
        self.farm_zone_px.pack(side="left")
        ctk.CTkLabel(row_fz, text="px  (บอทจะไม่ไล่มอนออกนอกกรอบนี้ — ค่าเดียวกับแท็บ 🤖 บอท)",
                     text_color="#888888").pack(side="left", padx=8)

        # แถว overlay จุดมาร์ค: สร้าง widget ไว้ (โค้ด/config อ้างถึง) แต่ไม่ pack —
        # ผู้ใช้สั่งถอด 2026-08-01: จุดมาร์คไหล/ไม่ตรงจริง ใช้งานไม่ได้
        row_ovl = ctk.CTkFrame(box)
        self.ovl_on = ctk.CTkSwitch(row_ovl, text="👁 แสดงจุดมาร์คบนแผนที่",
                                    font=ctk.CTkFont(size=14), command=self._toggle_overlay)
        self.ovl_on.pack(side="left", padx=(12, 6), pady=8)
        self.ovl_shape = ctk.CTkSegmentedButton(row_ovl, values=["⭕ วงกลม", "⬛ สี่เหลี่ยม"],
                                                command=lambda _v: self._save_config())
        self.ovl_shape.set("⭕ วงกลม")
        self.ovl_shape.pack(side="left", padx=4)
        ctk.CTkButton(row_ovl, text="📍 มาร์คใหม่ตรงนี้", width=150, fg_color="#444444",
                      hover_color="#555555", command=self._ovl_mark_here
                      ).pack(side="left", padx=8)

        # แถว "🏠 ยึดจุดที่เริ่ม": สร้าง widget ไว้แต่ไม่ pack — ผู้ใช้สั่งถอด 2026-08-01
        # (การวัดระยะสะสมเพี้ยน ดึงตัวกลับมั่ว โดยเฉพาะตอนถูกตั้งค่าต่ำๆ)
        row_home = ctk.CTkFrame(box)
        self.walk_leash = ctk.CTkSwitch(row_home, text="🏠 ยึดจุดที่เริ่ม — ห่างเกิน",
                                        font=ctk.CTkFont(size=14), command=self._save_config)
        self.walk_leash.pack(side="left", padx=(12, 6), pady=8)
        self.walk_leash_px = ctk.CTkEntry(row_home, width=70, justify="center")
        self.walk_leash_px.insert(0, "70")
        self.walk_leash_px.pack(side="left")
        ctk.CTkLabel(row_home, text="px ให้เดินกลับ (ใช้ได้กับทุกรูปแบบเดิน)",
                     text_color="#888888").pack(side="left", padx=8)

        self.walk_flip = ctk.CTkSwitch(row_fw, text="🔄 สลับทิศเดิน",
                                       font=ctk.CTkFont(size=14), command=self._save_config)
        self.walk_flip.pack(side="left", padx=(14, 4))
        ctk.CTkButton(row_fw, text="👥 เลือกเพื่อนที่จะตาม", width=180, fg_color="#444444",
                      hover_color="#555555", command=self._pick_follow_mate
                      ).pack(side="left", padx=(10, 6))
        self.follow_name_label = ctk.CTkLabel(box, text="", text_color="#888888",
                                              justify="left", wraplength=740)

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
        self.walk_status = ctk.CTkLabel(box, text="", text_color="#888888", justify="left",
                                        wraplength=760)
        self.walk_status.pack(anchor="w", padx=12)

        # ระบบ "เฝ้าจุดยืน" เดิมถอดออกจากหน้าแล้ว (v1.42.2) — ใช้ไม่ได้จริงเพราะวัดจาก
        # ตำแหน่งวงตัวเราซึ่งเกมนี้อยู่กลางเฟรมเสมอ และงานของมันถูกแทนด้วยสวิตช์
        # "🏠 ยึดจุดที่เริ่ม" ด้านบนซึ่งวัดระยะแบบสะสมทีละก้าว (ทดสอบแล้วกลับจุดได้จริง)
        # ยังสร้าง widget ไว้ในเฟรมซ่อนเพราะ config/โค้ดส่วนอื่นยังอ้างถึงช่องของมันอยู่
        self._hidden_anchor_frame = ctk.CTkFrame(self)
        self._build_anchor_section(self._hidden_anchor_frame)

    def _walk_wants_pad(self):
        """แท็บเดิน/เฝ้าจุดยืน จะสั่งด้วยจอยไหม (ตามช่อง "เดินด้วย" ไม่ผูกกับแท็บบอท)"""
        pick = self.walk_input.get() if hasattr(self, "walk_input") else WALK_INPUTS[0]
        if pick == "🎮 จอย":
            return True
        if pick == "⌨️ คีย์บอร์ด":
            return False
        return bool(self.pad_mode.get())

    def _walk_pad_on(self):
        """ตอนนี้เดินด้วยจอยได้จริงไหม (เลือกจอยไว้ + จอยเสมือนเปิดอยู่)"""
        return self._walk_wants_pad() and self._pad.pad is not None

    def toggle_walk(self):
        if self.walk_running.is_set():
            self.walk_running.clear()
            if self._pad.pad is not None:
                self._pad.move(0, 0)   # ปล่อยสติ๊ก ไม่ให้เดินค้าง
        else:
            if self._walk_wants_pad():
                # เลือกจอยไว้แต่ยังไม่ได้เปิด = เปิดให้ตรงนี้ (เปิดไม่ได้ก็ใช้ WASD ต่อ)
                if not self._pad.start(on_log=self._push_mini_log):
                    self._push_mini_log("🎮 เปิดจอยเสมือนไม่ได้ — เดินด้วยคีย์บอร์ดแทน")
                elif self._pad_cal is None:
                    # ยังไม่เคยจูนทิศสติ๊ก = เดินผิดทิศ (แผนที่เกมหมุนเอียง ทิศสติ๊กไม่ตรง
                    # กับแกนแผนที่) จูนให้ก่อนเริ่มเดิน เหมือนที่แท็บบอททำ
                    self._push_mini_log("🎮 จูนทิศสติ๊กก่อนเริ่มเดิน (เดินสั้นๆ 2 ครั้ง)...")
                    try:
                        cal = self._pad.tune_walk_by_map(
                            lambda: grab_bgr(self.aim_region))
                    except Exception:
                        cal = None
                    if cal:
                        self._pad_cal = cal
                        self._save_config()
                        self._push_mini_log("🎮 จูนทิศสติ๊กเรียบร้อย")
                    else:
                        self._push_mini_log("⚠️ จูนทิศสติ๊กไม่สำเร็จ — เดินแบบ 8 ทิศไปก่อน")
            try:
                step = max(0.1, float(self.walk_step.get()))
            except ValueError:
                step = 1.0
            try:
                pause = max(0.0, float(self.walk_pause.get()))
            except ValueError:
                pause = 0.0
            seq = WALK_PATTERNS.get(self.walk_pattern.get(), WALK_PATTERNS["⭕ วงกลม"])
            if seq == "letter":
                # เดินเป็นรูปตัวอักษรที่เลือก (หลายตัวก็เดินไล่ทีละตัว)
                txt = (self.walk_letters.get() or "A").upper()
                seq = []
                for ch in txt:
                    seq += LETTER_WALKS.get(ch, [])
                if not seq:
                    self.walk_letters.delete(0, tk.END)
                    self.walk_letters.insert(0, "A")
                    seq = LETTER_WALKS["A"]
            self._unstick_if_idle("เริ่มเดิน")
            if getattr(self, "wasd_pad", None) is not None and self.wasd_pad.get():
                # เดินออโต้กับคุมเองใช้สติ๊กตัวเดียวกัน เปิดพร้อมกันจะแย่งกัน
                self.wasd_pad.deselect()
                self._toggle_wasd_pad()
                self._push_mini_log("🚶 เริ่มเดินออโต้ — ปิดโหมดคุมเองให้แล้ว")
            self.walk_status.configure(text="")
            # (เดิมเปิด overlay จุดมาร์คให้อัตโนมัติตรงนี้ — ถอดออกแล้ว 2026-08-01
            #  ตามคำสั่งผู้ใช้: จุดมาร์คไหล ใช้งานจริงไม่ได้)
            self.walk_running.set()
            if seq == "chase":
                threading.Thread(target=self._walk_chase_loop, args=(step,),
                                 daemon=True).start()
            elif seq == "follow":
                threading.Thread(target=self._walk_follow_loop, args=(step,),
                                 daemon=True).start()
            else:
                threading.Thread(target=self._walk_loop, args=(seq, step, pause),
                                 daemon=True).start()
        self._update_walk_ui()

    def _unstick_if_idle(self, what):
        """ผู้ใช้กดเริ่มฟังก์ชันเอง = เจตนาชัด — ธงพักที่ค้างจาก relog รอบก่อนปลดทันที

        ไม่ต้องรอตัวปลดอัตโนมัติ ไม่งั้นกดเริ่มแล้วเงียบไปเฉยๆ นึกว่าโปรแกรมพัง
        (ปลดเฉพาะตอนไม่มีเธรดออก-เข้าเกมทำงานอยู่จริง)"""
        if self._relog_busy.is_set():
            return
        if self.relog_active.is_set() or self.walk_paused.is_set():
            self.relog_active.clear()
            self.walk_paused.clear()
            self._push_mini_log(f"🔧 ปลดธงพักที่ค้างอยู่ก่อน{what}")

    UNSTICK_AFTER = 45.0   # ธงพักค้างนานเท่านี้ (วิ) ทั้งที่อยู่ในเกมแล้ว = ปลดให้เอง

    def _unstick_pause_loop(self):
        """ปลดล็อกธง 'พักชั่วคราว' ที่ค้าง — กันอาการ 'เดิน/บัพ/กดรัว ไม่ทำงาน' แบบเงียบๆ

        เจอจริง 2026-07-28: ล็อกอินกลับไม่สำเร็จ ระบบตั้งใจคงธง relog_active/walk_paused
        ไว้ให้ระบบอื่นพักรอกู้รอบหน้า แต่ถ้าตัวละครกลับเข้าเกมได้ทางอื่น (ผู้ใช้พาเข้าเอง)
        ธงไม่มีใครเคลียร์ ทุกฟังก์ชันเลยพักค้างถาวรทั้งที่ปุ่มยังขึ้นว่า 'กำลังทำงาน'

        ปลดเฉพาะเมื่อ: ไม่มีเธรดออก-เข้าเกมทำงานจริง + ไม่ได้เฝ้าจุดยืน + อยู่ในเกมแล้ว
        + ค้างมานานพอ (กันปลดทับงานที่กำลังทำอยู่จริง)"""
        stuck_since = None
        while True:
            time.sleep(5.0)
            try:
                paused = self.relog_active.is_set() or self.walk_paused.is_set()
                if (not paused or self._relog_busy.is_set()
                        or self.anchor_running.is_set() or self.macro_playing.is_set()):
                    stuck_since = None
                    continue
                if stuck_since is None:
                    stuck_since = time.time()
                    continue
                if time.time() - stuck_since < self.UNSTICK_AFTER:
                    continue
                if not self._in_game_now():
                    continue   # ยังอยู่นอกเกมจริงๆ — ธงยังต้องค้างไว้ ห้ามให้ไปกดปุ่มใส่เมนู
                self.relog_active.clear()
                self.walk_paused.clear()
                stuck_since = None
                self._push_mini_log("🔧 ปลดธงพักที่ค้างอยู่ — เดิน/บัพ/กดรัว กลับมาทำงานแล้ว")
            except Exception:
                stuck_since = None

    @staticmethod
    def keys_to_vec(keys):
        """ปุ่ม WASD -> เวกเตอร์ทิศ (พิกัดแบบแผนที่: y ชี้ลง) สำหรับสั่งสติ๊กจอย"""
        vx = (1.0 if "d" in keys else 0.0) - (1.0 if "a" in keys else 0.0)
        vy = (1.0 if "s" in keys else 0.0) - (1.0 if "w" in keys else 0.0)
        return vx, vy

    def _walk_loop(self, seq, step, pause):
        held = []
        home = HomeTracker(self._map_speed_val(), gate=self._move_cmd_active)
        leash = self._walk_leash_px() if bool(self.walk_leash.get()) else 0
        # เปิดโหมดจอยไว้ = เดินด้วยสติ๊กด้วย (ไม่ต้องกดปุ่มค้าง ทิศนุ่มกว่า)
        pad_on = self._walk_pad_on()
        # เดินด้วยคีย์บอร์ด: เช็คก้าวแรกๆ ว่าตัวละครขยับจริงไหม — ถ้าเกมตั้ง input
        # เป็น "จอย/ตัวควบคุม" ไว้ เกมจะไม่รับ WASD เลย (วัดจากจอจริง 2026-07-28:
        # กด WASD แล้วขยับ 0px ทั้ง 4 ทิศ ส่วนสติ๊กจอยเดินได้ปกติ) เตือนให้รู้ทันที
        # ไม่งั้นเห็นปุ่มขึ้นว่าเดินอยู่แต่ตัวละครนิ่ง แล้วนึกว่าโปรแกรมพัง
        kb_check = None if pad_on else 0
        kb_dot0 = None
        try:
            while self.walk_running.is_set():
                # โหมดสุ่มเดิน (seq=None): จับสลากเส้นทางใหม่ทุกรอบ — ขากลับย้อนทางเดิมเสมอ
                for keys in (seq if seq is not None else _random_walk_cycle()):
                    # ระบบเฝ้าจุดยืนกำลังใช้ปุ่ม WASD อยู่ — พักเดินจนกว่าจะเสร็จ
                    while ((self.walk_paused.is_set() or self.relog_active.is_set())
                            and self.walk_running.is_set()):
                        time.sleep(0.05)
                    if not self.walk_running.is_set():
                        break
                    # ยึดจุดที่เริ่ม: ห่างเกินที่ตั้งไว้ = หยุดเดินตามรูปแบบ กลับจุดก่อน
                    if leash:
                        hdx, hdy = home.update(grab_bgr(self.aim_region))
                        if (hdx * hdx + hdy * hdy) ** 0.5 > leash:
                            back = self._walk_go_home(home, leash, pad_on, held)
                            if back:
                                continue

                    def hold_leg(secs):
                        """ค้างขาเดิน secs วิ พร้อมป้อนภาพให้ตัววัดถี่ๆ -> True ถ้าหลุดกรอบ

                        เดิมป้อนตัววัดครั้งเดียวต่อขา — ขาละ 4 วิที่ความเร็ว ~42px/วิ
                        เลื่อนไป ~168px เกินระยะที่ตัวเทียบภาพจับได้ ตัววัดเลยตาบอด
                        และกรอบถูกเช็คแค่ระหว่างขา จึงหลุดไปไกลถึง 200px+ ก่อนถูกดึงกลับ
                        (เจอจาก log จริงตอนรันชุดคอมโบ 2026-07-30)"""
                        t0 = time.time()
                        while self.walk_running.is_set() and time.time() - t0 < secs:
                            time.sleep(0.1)
                            hx2, hy2 = home.update(grab_bgr(self.aim_region))
                            if leash and (hx2 * hx2 + hy2 * hy2) ** 0.5 > leash:
                                return True
                        return False

                    self._walk_at_rest.clear()
                    if pad_on:
                        vx, vy = self.keys_to_vec(keys)
                        self._pad.move(vx, vy)
                        out = hold_leg(step)
                        self._pad.move(0, 0)
                        self._walk_at_rest.set()
                        if out:
                            self._walk_go_home(home, leash, pad_on, held)
                        continue
                    # เกมไม่ได้โฟกัส = พักก่อน — WASD เป็นปุ่มจริง จะไปลงโปรแกรมที่โฟกัสอยู่
                    # (ผู้ใช้สลับไปเล่นเกมอื่นระหว่างปล่อยบอท: ตัวละครเขาจะเดินเอง/พิมพ์ลงแชท)
                    paused_note = False
                    while self.walk_running.is_set() and not self._game_focused():
                        if not paused_note:
                            paused_note = True
                            self._walk_at_rest.set()
                            self._push_mini_log("⏸ พักเดิน — เกมไม่ได้โฟกัส (กันปุ่มไปลงโปรแกรมอื่น)")
                        time.sleep(1.0)
                    if not self.walk_running.is_set():
                        break
                    if paused_note:
                        self._push_mini_log("▶️ เกมกลับมาโฟกัส — เดินต่อ")
                    if kb_check is not None and kb_check % 3 == 0:
                        kb_dot0 = find_player_dot(grab_bgr(self.aim_region))
                    for k in keys:
                        pydirectinput.keyDown(k)
                        held.append(k)
                    out = hold_leg(step)
                    for k in keys:
                        pydirectinput.keyUp(k)
                    held.clear()
                    if out:
                        self._walk_go_home(home, leash, pad_on, held)
                    if kb_check is not None:
                        kb_check += 1
                        if kb_check % 3 == 0:
                            # ขยับแล้ว = เลิกตรวจ, ยังไม่ขยับ = ให้โอกาสอีกชุด
                            # (ก้าวแรกๆ อาจติดกำแพงหรือเกมยังหน่วงอยู่) ครบ 2 ชุดถึงเตือน
                            if self._walk_moved_since(kb_dot0):
                                kb_check = None
                            elif kb_check >= 6:
                                self._warn_if_keyboard_dead(kb_dot0)
                                kb_check = None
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

    def _walk_moved_since(self, dot0):
        """ตัวละครขยับจากจุดนั้นแล้วหรือยัง (อ่านไม่ได้ = ถือว่าขยับ ไม่เตือนมั่ว)"""
        try:
            if dot0 is None:
                return True
            now = find_player_dot(grab_bgr(self.aim_region))
            if now is None:
                return True
            return ((now[0] - dot0[0]) ** 2 + (now[1] - dot0[1]) ** 2) ** 0.5 > 4
        except Exception:
            return True

    def _warn_if_keyboard_dead(self, dot0):
        """เดินด้วยคีย์บอร์ด 6 ก้าวแล้วยังอยู่ที่เดิม = เกมไม่รับ WASD (ตั้ง input เป็นจอย)"""
        try:
            if self._walk_moved_since(dot0):
                return
            msg = ("⚠️ เดินด้วยคีย์บอร์ดแล้วตัวละครไม่ขยับ — ในเกมน่าจะตั้ง input เป็น "
                   "จอย/ตัวควบคุมอยู่ (Esc → ปุ่มลัด → input) ให้สลับเป็นคีย์บอร์ด "
                   "หรือเปลี่ยนช่อง 'เดินด้วย' เป็น 🎮 จอย")
            self._push_mini_log(msg)
            self.after(0, lambda: self.walk_status.configure(text=msg, text_color=ORANGE)
                       if hasattr(self, "walk_status") else None)
        except Exception:
            pass

    def _walk_chase_loop(self, step):
        """เดินเข้าหาจุดแดงบนแผนที่ไปเรื่อยๆ — มอนตาย/หายก็ไล่ตัวถัดไปทันที

        "เดินอย่างเดียว" ไม่ยุ่งกับการเล็ง/ตี — ใช้คู่กับ ⌨️ กดรัว ที่กดสกิลให้อยู่แล้ว
        (เดิมเดินกลับจุดเริ่มเสมอเมื่อไม่มีมอน — ผู้ใช้ให้เลิก 2026-08-01:
        ไม่เห็นมอนก็ยืนรอตรงนั้น มอนโผล่ค่อยไล่ต่อ)"""
        region = list(self.aim_region)
        pad_on = self._walk_pad_on()
        ms = map_scale(region[2] - region[0])
        self_px = 9 * ms
        near_px = 10 * ms          # ถึงตัวมอนแล้ว (หยุดเดิน ปล่อยให้กดรัวจัดการ)
        home_px = 6 * ms           # ถึงจุดเดิมแล้ว
        home = None
        tgt = None                 # เป้าที่กำลังไล่ (จำไว้จนกว่ามันจะหาย)
        flip = [bool(self.walk_flip.get())]   # สลับทิศตามสวิตช์ (ปรับเองได้ทันที)
        tgt_gone = 0
        held = []
        pet = PetTracker()

        def release():
            if pad_on:
                self._pad.move(0, 0)
            for k in held:
                try:
                    pydirectinput.keyUp(k)
                except Exception:
                    pass
            held.clear()

        def go(dx, dy):
            """เดินไปทิศ (dx, dy) บนแผนที่ — จอยใช้สติ๊ก คีย์บอร์ดใช้ WASD"""
            if flip[0]:
                dx, dy = -dx, -dy
            dirs = farm_direction(dx, dy, 3.0)
            if pad_on:
                cal = self._pad_cal
                v = (PadController.vec_from_cal(cal, dx, dy) if cal
                     else self.keys_to_vec(dirs_to_keys(
                         dirs, bool(self.walk_swap_lr.get()),
                         bool(self.walk_swap_ud.get()))))
                self._pad.move(v[0], v[1])
                return
            want = dirs_to_keys(dirs, bool(self.walk_swap_lr.get()),
                                bool(self.walk_swap_ud.get()))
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

        try:
            while self.walk_running.is_set():
                while ((self.walk_paused.is_set() or self.relog_active.is_set())
                        and self.walk_running.is_set()):
                    release()
                    time.sleep(0.1)
                if not self.walk_running.is_set():
                    break
                frame = grab_bgr(region)
                if not minimap_visible(frame):
                    release()
                    self._set_walk_status("🗺 มองไม่เห็นแผนที่ย่อ — รอจนกว่าจะเห็น", ORANGE)
                    self._sleep_unless_stopped(self.walk_running, 1.0)
                    continue
                pc = find_player_dot(frame)
                if pc is None:
                    self._sleep_unless_stopped(self.walk_running, 0.2)
                    continue
                if home is None:
                    home = pc
                    self._set_walk_status("📍 จำจุดยืนนี้ไว้แล้ว — จะกลับมาที่นี่เสมอ", GREEN)
                now = time.time()
                dots = find_red_dots(mask_ui_icons(frame), sensitivity=3)
                # ตัดจุดที่ทับตัวเราเอง + สัตว์เลี้ยงเก็บของ (ไม่ใช่มอน)
                dots = [d for d in dots
                        if (d[0] - pc[0]) ** 2 + (d[1] - pc[1]) ** 2 > self_px ** 2]
                dots = pet.update(dots, pc[0], pc[1], now)
                # ล็อคเป้าเดิมไว้จนกว่ามันจะหาย (ไม่สลับไปมาระหว่างมอนหลายตัว)
                if tgt is not None:
                    still = [d for d in dots
                             if (d[0] - tgt[0]) ** 2 + (d[1] - tgt[1]) ** 2 <= (12 * ms) ** 2]
                    if still:
                        tgt = (still[0][0], still[0][1])
                        tgt_gone = 0
                    else:
                        tgt_gone += 1
                        if tgt_gone >= 3:   # หายจริง (ไม่ใช่แค่กระพริบ) = ตายแล้ว
                            tgt = None
                            tgt_gone = 0
                            self._set_walk_status("💀 เป้าหมายหายแล้ว — หามอนตัวถัดไป", GREEN)
                if tgt is None and dots:
                    d = min(dots, key=lambda p: (p[0] - pc[0]) ** 2 + (p[1] - pc[1]) ** 2)
                    tgt = (d[0], d[1])
                if tgt is not None:
                    dx, dy = tgt[0] - pc[0], tgt[1] - pc[1]
                    dist = (dx * dx + dy * dy) ** 0.5
                    if dist <= near_px:
                        release()
                        self._set_walk_status(
                            f"⚔️ ถึงตัวมอนแล้ว (ห่าง {dist:.0f}px) — ยืนตี", GREEN)
                    else:
                        go(dx, dy)
                        self._set_walk_status(
                            f"🎯 เดินเข้าหามอน (ห่าง {dist:.0f}px)", ORANGE)
                else:
                    # หามอนไปเรื่อยๆ — ไม่เดินกลับจุดเดิมแล้ว (ผู้ใช้ขอ 2026-08-01)
                    release()
                    self._set_walk_status("🕐 ไม่เห็นมอนบนแผนที่ — ยืนรอมอนโผล่แถวนี้", GREEN)
                self._walk_at_rest.set()
                self._sleep_unless_stopped(self.walk_running, max(0.08, min(step, 0.3)))
        except Exception as e:
            self._set_walk_status(f"⚠️ {str(e) or type(e).__name__}", RED)
        finally:
            release()
            self._walk_at_rest.set()
        self.after(0, self._update_walk_ui)

    def _pick_follow_mate(self):
        """สแกนรายชื่อในแถบปาร์ตี้ซ้ายมือ แล้วให้คลิกเลือกคนที่จะเดินตาม"""
        from PIL import Image
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        frame = grab_bgr((0, 0, sw, sh))
        rows = find_party_rows(frame)
        if not rows:
            self.follow_name_label.configure(
                text="⚠️ ไม่เจอแถบปาร์ตี้ซ้ายมือ — เข้าปาร์ตี้แล้วเปิดแถบไว้ก่อนค่อยกด",
                text_color=ORANGE)
            return
        win = ctk.CTkToplevel(self)
        win.title("เลือกเพื่อนที่จะเดินตาม")
        win.attributes("-topmost", True)
        ctk.CTkLabel(win, text=f"เจอสมาชิกปาร์ตี้ {len(rows)} คน — คลิกคนที่จะให้เดินตาม",
                     wraplength=420).pack(padx=10, pady=(10, 4))
        for ry, _a, _b in rows:
            x1, y1, x2, y2 = party_name_box(ry, sw, sh)
            crop = frame[max(0, y1):y2, max(0, x1):x2]
            if crop.size == 0:
                continue
            img = Image.fromarray(crop[:, :, ::-1])
            cimg = ctk.CTkImage(light_image=img, dark_image=img,
                                size=(img.width, img.height))
            ctk.CTkButton(win, image=cimg, text="", fg_color="#333333",
                          hover_color="#444466",
                          command=lambda c=crop: self._save_follow_name(c, win)
                          ).pack(fill="x", padx=10, pady=3)
        ctk.CTkButton(win, text="🚫 ไม่เจาะจง (ตามคนที่ใกล้สุด)", fg_color="#444444",
                      hover_color="#555555",
                      command=lambda: self._save_follow_name(None, win)).pack(pady=8)

    def _save_follow_name(self, crop, win):
        from PIL import Image
        if crop is None:
            try:
                os.remove(FOLLOW_NAME_FILE)
            except OSError:
                pass
            self._follow_tpl = None
            self.follow_name_label.configure(text="ตามเพื่อนที่อยู่ใกล้เราที่สุด (ไม่เจาะจงคน) — "
                                                  "⚠️ สายอัญเชิญ/มีมิเนียน ควรล็อคชื่อ "
                                                  "ไม่งั้นบอทอาจตามมิเนียนตัวเอง",
                                             text_color="#888888")
        else:
            import numpy as np
            self._follow_tpl = np.ascontiguousarray(crop)
            try:
                # ต้อง ascontiguousarray ก่อน — ภาพที่ครอปมาเป็น "มุมมอง" ของภาพใหญ่
                # (สลับ BGR->RGB ยิ่งทำให้ไม่ต่อเนื่อง) Image.fromarray จะพังเงียบๆ
                # แล้วไฟล์ไม่ถูกเขียน พอเปิดโปรแกรมใหม่ชื่อที่เลือกไว้ก็หาย
                arr = np.ascontiguousarray(crop[:, :, ::-1])
                Image.fromarray(arr).save(FOLLOW_NAME_FILE)
                self.follow_name_label.configure(
                    text="✅ ล็อคเพื่อนที่จะตามแล้ว (เทียบจากชื่อ)", text_color=GREEN)
            except Exception as e:
                self.follow_name_label.configure(
                    text=f"⚠️ เลือกได้แต่บันทึกภาพชื่อไม่สำเร็จ ({str(e) or type(e).__name__}) "
                         f"— ใช้ได้จนกว่าจะปิดโปรแกรม", text_color=ORANGE)
        win.destroy()

    def _follow_name_tpl(self):
        """ภาพชื่อเพื่อนที่เลือกไว้ (โหลดจากไฟล์ครั้งแรก) หรือ None = ไม่เจาะจง"""
        if hasattr(self, "_follow_tpl"):
            return self._follow_tpl   # อาจเป็น None ได้ (แปลว่าเลือกไม่เจาะจง)
        try:
            from PIL import Image
            import numpy as np
            img = Image.open(FOLLOW_NAME_FILE).convert("RGB")
            arr = np.array(img)[:, :, ::-1].copy()
            # ตัด "ไอคอนกิลด์" ท้ายชื่อทิ้งถ้าครอปติดมา — ชื่อจากการชี้เม้าส์
            # (tooltip) ไม่มีไอคอน เทียบทั้งไอคอนจะไม่ติด (วัดจริง 2026-08-01:
            # ติดไอคอน conf ~0.55, ตัดออก ~0.73) ไอคอนโทนเหลืองจัด ต่างจาก
            # ตัวหนังสือขาว — ไล่หาคอลัมน์เหลืองในส่วนท้าย 25% แล้วตัดตรงนั้น
            w = arr.shape[1]
            ys = [x for x in range(int(w * 0.75), w)
                  if float(((arr[:, x, 2].astype(int) > 160)
                            & (arr[:, x, 1].astype(int) > 120)
                            & (arr[:, x, 2].astype(int)
                               - arr[:, x, 0].astype(int) > 60)).mean()) > 0.2]
            if ys:
                arr = arr[:, :min(ys)]
            self._follow_tpl = np.ascontiguousarray(arr)
        except Exception:
            self._follow_tpl = None
        return self._follow_tpl

    def _mate_name_on_screen(self):
        """เห็นชื่อเพื่อนที่ล็อคไว้ลอยอยู่ในจอไหม -> (x, y) บนจอ หรือ None

        ชื่อตัวละครจะลอยเหนือหัวเมื่อเราเข้าไปใกล้ — ใช้ยืนยันว่าจุดฟ้าที่กำลังตาม
        เป็นคนที่เลือกไว้จริง (ปาร์ตี้หลายคนจุดฟ้าก็หลายจุด)"""
        tpl = self._follow_name_tpl()
        if tpl is None:
            return None
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        # ค้นเฉพาะกรอบกลางจอ: ฟังก์ชันนี้ถูกเรียกเฉพาะตอนเพื่อนอยู่ใกล้ (keep*1.6
        # บนแผนที่ย่อ) ซึ่งกล้อง centered ที่เรา = ตัวเพื่อนอยู่แถวกลางจอเสมอ
        # เดิมค้นเกือบเต็มจอกิน ~0.85 วิ/ครั้ง ลูปเดินค้างท่าเดิมระหว่างรอ
        # กรอบนี้ยังตัดแถบปาร์ตี้ซ้ายมือออกเหมือนเดิม (ชื่อในแถบขึ้นตลอดเวลา
        # ไม่ว่าเพื่อนใกล้หรือไกล เจอเข้าจะนึกว่ายืนข้างคนที่ใช่แล้ว)
        x0, y0 = int(sw * 0.22), int(sh * 0.12)
        hit = find_cue(grab_bgr((x0, y0, int(sw * 0.78), int(sh * 0.85))), tpl, 0.72)
        return (hit[0] + x0, hit[1] + y0) if hit else None

    def _hover_lock_name(self, pc, mates):
        """ระบุ 'ตัวจริง' บนจอด้วยเม้าส์: หาแถบเลือดผู้เล่น -> ชี้เม้าส์เหนือแถบ
        ทีละตัว -> เกมโชว์ชื่อ "ใต้ตัวละคร" (โหมดเม้าส์/คีย์บอร์ด ชี้แล้วชื่อขึ้น
        ทันทีแม้อยู่ไกล — ผู้ใช้บอก + วัดจริง 2026-08-01) -> เทียบกับภาพชื่อ
        ที่ล็อคไว้ เจอแล้วจับคู่กลับเป็นจุดบนแผนที่ย่อที่ทิศตรงกัน

        เดิมพยายาม "คำนวณ" ตำแหน่งจอจากจุดแผนที่ด้วยสเกลคงที่ — วัดจริงแล้ว
        สเกลแกน x/y ไม่เท่ากัน (กล้องเอียง) เลยชี้พลาดตลอด แถบเลือดหาง่ายและ
        อยู่ใต้ตัวเป๊ะ ใช้เป็นจุดชี้แม่นกว่ามาก

        คืนจุด (x, y) บนแผนที่ย่อของตัวที่ใช่ หรือ None (ไม่เจอ/ตัวจริงอยู่นอกจอ)"""
        tpl = self._follow_name_tpl()
        if tpl is None or not mates:
            return None
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        cx, cy = sw / 2.0, sh / 2.0
        gx0, gy0 = int(sw * 0.06), int(sh * 0.08)
        scr = grab_bgr((gx0, gy0, int(sw * 0.94), int(sh * 0.92)))
        cands = []
        for bx, by in find_hp_bars(scr):
            ax, ay = bx + gx0, by + gy0
            if (ax - cx) ** 2 + (ay - cy) ** 2 < scale_len(70) ** 2:
                continue              # แถบของตัวเราเอง (ลอยใต้กลางจอ)
            if ax < sw * 0.14:
                continue              # แถบเลือดในแผงปาร์ตี้ซ้ายมือ ไม่ใช่ตัวละครจริง
            ar = self.aim_region
            if ar and ar[0] - 30 <= ax <= ar[2] + 30 and ar[1] - 30 <= ay <= ar[3] + 30:
                continue              # ทับแผนที่ย่อ
            cands.append((ax, ay))
        cands.sort(key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
        for ax, ay in cands[:3]:
            try:
                # แถบอยู่ใต้เท้า — ชี้เหนือแถบเล็กน้อยให้โดนลำตัว
                self.mouse_ctl.position = (int(ax), int(ay - scale_len(55)))
            except Exception:
                return None
            time.sleep(0.35)          # รอเกมวาดชื่อ (ชื่อขึ้นใต้ตัว)
            x0, y0 = max(0, int(ax - 360)), max(0, int(ay - 340))
            x1, y1 = min(sw, int(ax + 360)), min(sh, int(ay + 160))
            hit = find_cue(grab_bgr((x0, y0, x1, y1)), tpl, 0.72)
            if not hit:
                continue
            # จับคู่กลับ: จุดแผนที่ที่ "ทิศจากตัวเรา" ตรงกับทิศบนจอมากสุด
            vx, vy = ax - cx, ay - cy
            nv = (vx * vx + vy * vy) ** 0.5 or 1.0
            best, bc = None, 0.3
            for m in mates:
                ux, uy = m[0] - pc[0], m[1] - pc[1]
                nu = (ux * ux + uy * uy) ** 0.5 or 1.0
                c = (ux * vx + uy * vy) / (nu * nv)
                if c > bc:
                    best, bc = m, c
            if best is not None:
                return (best[0], best[1])
            # เจอชื่อแต่ไม่มีจุดไหนทิศตรงเลย = เพื่อนยืนติดตัวเราจนจุดกลืนกับ
            # ลูกศร (วัดจริง 2026-08-01: จุดที่เหลือเป็นมิเนียนคนละทิศหมด) —
            # อย่าฝืนล็อคจุดมิเนียน บอกผู้เรียกว่า "อยู่ข้างตัวแล้ว" พอ
            return "near"
        return None

    def _walk_follow_loop(self, step):
        """เดินตามเพื่อนร่วมปาร์ตี้ (จุดฟ้าบนแผนที่ย่อ) โดยเว้นระยะห่างที่ตั้งไว้

        ทำเพื่อไปซัพพอร์ตเพื่อน: ตามให้ทันแต่ไม่ประชิดจนเกินไป (เพื่อนสายแทงค์ยืน
        กลางกองมอน ถ้าเราเข้าไปติดตัวจะโดนรุมตาย) — ไกลกว่าระยะที่ตั้ง = เดินเข้าไป,
        ใกล้กว่าครึ่งของระยะ = ถอยออก, อยู่ในช่วงที่พอดี = ยืนนิ่งซัพพอร์ต"""
        region = list(self.aim_region)
        pad_on = self._walk_pad_on()
        if not pad_on:
            # เกมจำโหมด input จากอุปกรณ์ล่าสุด — ถ้าค้าง "โหมดจอย" อยู่ WASD
            # โดนเมินทั้งแผง (เทสต์สด 2026-07-31: เดินไม่ออกจนกว่าจะขยับเมาส์)
            self._mouse_wiggle()
        ms = map_scale(region[2] - region[0])
        # ระยะที่ผู้ใช้ตั้งคือ "px บนแผนที่ย่อที่เห็นจริง" — ห้ามคูณสเกลซ้ำ
        # (เจอจริง 2026-07-30: ตั้ง 25px แต่ถูกย่อเหลือ 8px บอทเลยหยุดตั้งแต่ยังไม่ทันเดิน
        #  แล้วดูเหมือน "ไม่เดินตาม")
        keep = self._follow_gap_val()      # clamp ≥12px อยู่ในตัวแล้ว
        near = keep * 0.55                             # ใกล้กว่านี้ = ถอยออก
        held = []
        lost_since = None
        skip = []          # [(x, y, หมดอายุ)] จุดฟ้าที่พิสูจน์แล้วว่าไม่ใช่คนที่เลือก
        name_ok = 0.0      # เห็นชื่อคนที่เลือกล่าสุดเมื่อไหร่
        name_next = 0.0    # เวลาถัดไปที่จะเทียบชื่อ (การเทียบภาพเต็มจอแพง)
        last_mate = None   # ตำแหน่งเพื่อนล่าสุดที่เห็น (กันจุดกระพริบ)
        flip = [bool(self.walk_flip.get())]   # สลับทิศตามสวิตช์ + ลูปปรับเองได้อีก
        # ---- วัดการเดินจริงจากพื้นหลังแผนที่ (เลื่อนสวนทางกับที่เราเดินเสมอ) ----
        # ใช้ตัดสิน "ทิศกลับด้าน" และ "สั่งเดินแล้วตัวไม่ขยับ" — เดิมเดาจากระยะเพื่อน
        # ซึ่งโดนการเดินของเพื่อนปน (เทสต์สด 2026-07-31: เพื่อนเดินหนีเร็วกว่า
        # หลอกให้สลับทิศแกว่งไปมา) พื้นหลังแผนที่ไม่มีทางโกหกแบบนั้น
        walk_cmd = [None]  # ทิศ (หลัง flip) ที่กำลังกดเดินอยู่
        move_ref = None    # (ภาพเทากลางแผนที่, เวลา, ทิศตอนนั้น) จุดตั้งต้นการวัด
        move_dead = 0      # นับรอบที่สั่งเดินแล้วแผนที่ไม่เลื่อนเลย
        dead_warn_t = 0.0
        name_miss = 0      # เทียบชื่อไม่ตรง "ติดกัน" กี่ครั้ง — จับภาพชื่อเก่า/ครอปพลาด
        # ---- 🎯 ล็อคเป้า: เกาะติด "ตัวจริงที่ยืนยันชื่อแล้ว" ข้ามเฟรม ----
        # จุดฟ้าบนแผนที่แยกไม่ออกว่าใครเป็นใคร (มิเนียนก็หน้าตาเดียวกัน) —
        # ยืนยันตัวครั้งเดียวแล้วเกาะติดจุดนั้นไปเลย ไม่ต้องเดาใหม่ทุกเฟรม
        lock = None        # [x, y] เป้าที่ยืนยันแล้ว (โหมดไม่เจาะจง = จุดใกล้สุด)
        lock_seen = 0.0    # เห็นเป้าบนแผนที่ล่าสุดเมื่อไหร่ (เผื่อจุดกระพริบ)
        lock_verify = 0.0  # ถึงเวลาชี้เม้าส์ยืนยันชื่อซ้ำ (กันล็อคย้ายตัวตอนเดินตัดกัน)
        lock_miss = 0
        probe = None       # [x, y, เริ่มไล่เมื่อ, ชี้พลาดกี่ครั้ง] จุดที่กำลังไล่ตรวจชื่อ
        #                    — เมืองมีจุดฟ้าคนอื่น/กิลด์เดินผ่านตลอด ห้ามไล่จุดเดียว
        #                    ไม่เลิก (เจอจริง 2026-08-01: วิ่งตามคนแปลกหน้าข้ามเมือง)

        def gray_mid(f):
            import cv2
            h0, w0 = f.shape[:2]
            return cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype("float32")[
                int(h0 * 0.2):int(h0 * 0.8), int(w0 * 0.2):int(w0 * 0.8)]
        # ---- 🌀 ตามข้ามแมพ: เพื่อนหายตรงจุดวาร์ป = เข้าวาร์ปตาม ----
        portal_trk = PortalTracker()   # ยืนยันวาร์ปจริงข้ามเฟรม (กันสกิลฟ้ากระพริบ)
        portals = []       # จุดวาร์ปที่ยืนยันแล้วของเฟรมล่าสุด
        warp_to = None     # [x, y] วาร์ปที่กำลังเดินเข้า (None = ไม่ได้ตามวาร์ปอยู่)
        warp_t0 = 0.0      # เริ่มเดินเข้าวาร์ปเมื่อไหร่
        warp_seen = 0.0    # เห็นจุดวาร์ปเป้าครั้งล่าสุดเมื่อไหร่
        warp_armed = False  # ต้องเห็นเพื่อนก่อนถึงมีสิทธิ์ตามเข้าวาร์ป 1 ครั้ง — กัน
        #                     ping-pong: ถึงแมพใหม่แล้วไม่เจอเพื่อน ห้ามเดินย้อนเข้า
        #                     วาร์ปขาเข้าที่อยู่ใต้เท้ากลับไปแมพเดิม
        warp_cool = 0.0    # ห้ามเริ่มตามวาร์ปครั้งใหม่ก่อนเวลานี้

        def release():
            walk_cmd[0] = None
            if pad_on:
                self._pad.move(0, 0)
            for k in held:
                try:
                    pydirectinput.keyUp(k)
                except Exception:
                    pass
            held.clear()

        def go(dx, dy):
            # flip = ทิศกลับด้าน (ยังไม่มีค่าจูนสติ๊กบางเครื่องจะเดินสวนทางเป้า)
            if flip[0]:
                dx, dy = -dx, -dy
            walk_cmd[0] = (dx, dy)
            dirs = farm_direction(dx, dy, 3.0)
            if pad_on:
                cal = self._pad_cal
                v = (PadController.vec_from_cal(cal, dx, dy) if cal
                     else self.keys_to_vec(dirs_to_keys(
                         dirs, bool(self.walk_swap_lr.get()),
                         bool(self.walk_swap_ud.get()))))
                self._pad.move(v[0], v[1])
                return
            want = dirs_to_keys(dirs, bool(self.walk_swap_lr.get()),
                                bool(self.walk_swap_ud.get()))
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

        try:
            while self.walk_running.is_set():
                while ((self.walk_paused.is_set() or self.relog_active.is_set())
                        and self.walk_running.is_set()):
                    release()
                    time.sleep(0.1)
                if not self.walk_running.is_set():
                    break
                frame = grab_bgr(region)
                if not minimap_visible(frame):
                    if warp_to is not None:
                        # แผนที่หายกลางทางที่เดินเข้าวาร์ป = จอโหลดแมพใหม่ = ตามสำเร็จ
                        # เคลียร์เป้า + เว้นระยะก่อนตามวาร์ปครั้งถัดไป (ที่แมพใหม่
                        # วาร์ปขาเข้าอยู่ใต้เท้าเราพอดี ห้ามงับเป็นเป้าใหม่ทันที)
                        warp_to = None
                        warp_cool = time.time() + 8.0
                        self._push_mini_log("🌀 จอโหลดแมพ — น่าจะวาร์ปตามเพื่อนสำเร็จ")
                    lock = None   # ข้ามแมพแล้วพิกัดล็อคเก่าใช้ไม่ได้ — ระบุตัวใหม่
                    release()
                    self._set_walk_status("🗺 มองไม่เห็นแผนที่ย่อ — รอจนกว่าจะเห็น", ORANGE)
                    self._sleep_unless_stopped(self.walk_running, 1.0)
                    continue
                pc = find_player_dot(frame)
                if pc is None:
                    self._sleep_unless_stopped(self.walk_running, 0.2)
                    continue
                # ---- วัดว่า "เดินออกจริงไหม + ถูกทิศไหม" จากพื้นหลังแผนที่ ----
                if walk_cmd[0] is None:
                    move_ref, move_dead = None, 0
                elif move_ref is None:
                    move_ref = (gray_mid(frame), time.time(), walk_cmd[0])
                elif time.time() - move_ref[1] >= 1.2:
                    rx, ry = move_ref[2]
                    cxn, cyn = walk_cmd[0]
                    if rx * cxn + ry * cyn > 0:   # ยังสั่งเดินทิศเดิมอยู่ — ประเมินได้
                        import cv2
                        (sx, sy), _r = cv2.phaseCorrelate(move_ref[0], gray_mid(frame))
                        mvx, mvy = -sx, -sy       # เราเดินสวนทางกับที่พื้นหลังเลื่อน
                        if (mvx * mvx + mvy * mvy) ** 0.5 < scale_len(2.0):
                            move_dead += 1
                            if move_dead >= 2:    # สั่งเดิน ~2.4 วิ ตัวไม่ขยับเลย
                                move_dead = 0
                                if not pad_on:
                                    # เกมสลับไปโหมดจอยกลางคัน (เช่น relog/บอทแตะจอย)
                                    # = เมิน WASD ทั้งแผง — ขยับเมาส์ปลุกอีกรอบ
                                    release()
                                    self._mouse_wiggle()
                                    self._push_mini_log(
                                        "🖱 สั่งเดินแล้วตัวไม่ขยับ — ขยับเมาส์ปลุกโหมดคีย์บอร์ดแล้ว")
                                elif time.time() > dead_warn_t:
                                    dead_warn_t = time.time() + 30
                                    self._push_mini_log(
                                        "🎮 สั่งเดินแล้วตัวไม่ขยับ — เกมไม่รับจอยที่เสียบทีหลัง: "
                                        "เปิดโปรแกรมก่อนเปิดเกม หรือสลับเดินเป็นคีย์บอร์ด")
                        else:
                            move_dead = 0
                            if mvx * rx + mvy * ry < 0:   # เดินสวนทางที่สั่ง = ทิศกลับด้าน
                                flip[0] = not flip[0]
                                self.after(0, lambda f=flip[0]: (
                                    self.walk_flip.select() if f else self.walk_flip.deselect(),
                                    self._save_config()))
                                self._push_mini_log(
                                    "🔄 วัดจากแผนที่: เดินสวนทางที่สั่ง — สลับทิศให้แล้ว")
                    move_ref = None
                # ห้ามผ่าน mask_ui_icons: ลูกศรตัวเราไม่ผ่านเกณฑ์วงกลมตันของ
                # _blob_is_player (วัดจริง 2026-07-31: ตัน 0.61 < 0.65) เลยถูกทาดำ
                # ทั้งก้อน+ขอบ 10px ซึ่งกลบจุดเพื่อนที่ยืนติดเราไปด้วย — ไอคอนมุมแผนที่
                # find_party_dots คัดโซนทิ้งอยู่แล้ว ไม่ต้องพึ่ง mask
                mates = find_party_dots(frame, pc)
                # เลี้ยงตัวยืนยันจุดวาร์ป: จุดฟ้าที่ "ไม่ใช่เพื่อน" และ "ไม่ใช่ชิ้น
                # ลูกศรตัวเรา" (ในรัศมี 45px รอบตัว) — วาร์ปจริงอยู่ทุกเฟรมจึงผ่าน
                # การยืนยัน ส่วนสกิลฟ้า/จุดกระพริบโดนกรองทิ้ง
                # วาร์ปมี 2 หน้าตา: จุดฟ้าเล็ก (find_blue_dots) กับวงกลมฟ้าตันใหญ่
                # (find_warp_discs — วัดจริง 2026-07-31 ใหญ่เกินเพดานตัวจับเดิม)
                blues = find_blue_dots(frame) + find_warp_discs(frame)
                portals = portal_trk.update(
                    [d for d in blues
                     if all((d[0] - m[0]) ** 2 + (d[1] - m[1]) ** 2
                            > scale_len(8) ** 2 for m in mates)
                     and (d[0] - pc[0]) ** 2 + (d[1] - pc[1]) ** 2
                     > scale_len(45) ** 2], time.time())
                # จุดเพื่อนกระพริบหายชั่วแวบได้ (เพื่อนขยับ/จุดมอนทับ) — ใช้ตำแหน่ง
                # ล่าสุดคั่นสั้นๆ พอ ห้ามลากยาว: แผนที่ centered ที่ตัวเรา พิกัดเก่า
                # ไม่ขยับตามเรา ระยะเลยไม่มีวันลด เดินค้างทิศเดิมจะทะลุเลยตัวเพื่อน
                # (เดิมลาก 2 วิ = overshoot แล้ววนกลับ เห็นเป็นอาการเดินวนรอบเพื่อน)
                if mates:
                    last_mate = (mates[0][0], mates[0][1], time.time())
                elif last_mate and time.time() - last_mate[2] <= 0.7:
                    mates = [(last_mate[0], last_mate[1], 0)]
                if not mates:
                    lost_since = lost_since or time.time()
                    gone = time.time() - lost_since
                    if gone > 3.0:
                        lock = None   # เป้าหายนาน — พิกัดล็อคเก่าเชื่อไม่ได้แล้ว
                    # ---- 🌀 ตามข้ามแมพ: เพื่อนหาย "ตรงจุดวาร์ปพอดี" = เข้าวาร์ปแล้ว
                    # เงื่อนไขเข้มก่อนเดินเข้าตาม: เคยเห็นเพื่อนมาก่อน (warp_armed)
                    # + เพิ่งหายไม่เกิน 5 วิ + มีวาร์ปที่ยืนยันแล้วห่างจุดหาย ≤22px
                    if (warp_to is None and warp_armed and last_mate
                            and gone <= 5.0 and time.time() >= warp_cool):
                        cand = [p for p in portals
                                if (p[0] - last_mate[0]) ** 2
                                + (p[1] - last_mate[1]) ** 2 <= scale_len(22) ** 2]
                        if cand:
                            cand.sort(key=lambda p: (p[0] - last_mate[0]) ** 2
                                      + (p[1] - last_mate[1]) ** 2)
                            warp_to = [cand[0][0], cand[0][1]]
                            warp_t0 = warp_seen = time.time()
                            warp_armed = False   # สิทธิ์เดียวจนกว่าจะเห็นเพื่อนอีกครั้ง
                            self._push_mini_log("🌀 เพื่อนหายตรงจุดวาร์ป — เดินตามเข้าไป")
                    if warp_to is not None:
                        # จุดวาร์ปเลื่อนบนแผนที่ตอนเราเดิน (แผนที่ centered ตัวเรา)
                        # ต้องจับคู่ตำแหน่งใหม่จากจุดฟ้าใกล้เป้าเดิมทุกเฟรม ห้ามใช้
                        # พิกัดเก่าเดินดุ่มๆ (ระยะจะไม่มีวันลด) — เว้นจุดติดตัวเรา
                        # (ชิ้นลูกศรตัวเอง) ไม่ให้งับเป็นเป้า
                        near_t = [d for d in blues
                                  if (d[0] - warp_to[0]) ** 2 + (d[1] - warp_to[1]) ** 2
                                  <= scale_len(30) ** 2
                                  and (d[0] - pc[0]) ** 2 + (d[1] - pc[1]) ** 2
                                  > scale_len(12) ** 2]
                        if near_t:
                            near_t.sort(key=lambda d: (d[0] - warp_to[0]) ** 2
                                        + (d[1] - warp_to[1]) ** 2)
                            warp_to = [near_t[0][0], near_t[0][1]]
                            warp_seen = time.time()
                        if (time.time() - warp_t0 > 15.0
                                or time.time() - warp_seen > 1.5):
                            # เดินนานผิดปกติ (ติดกำแพง?) หรือจุดวาร์ปหายไปเฉยๆ
                            # — เลิกตาม ยืนรอตรงนี้ ปลอดภัยกว่าเดินมั่ว
                            warp_to = None
                            warp_cool = time.time() + 10.0
                            release()
                            self._set_walk_status(
                                "⚠️ ตามเข้าวาร์ปไม่สำเร็จ — ยืนรอเพื่อนตรงนี้", ORANGE)
                            self._sleep_unless_stopped(self.walk_running, 0.6)
                            continue
                        go(warp_to[0] - pc[0], warp_to[1] - pc[1])
                        wd = ((warp_to[0] - pc[0]) ** 2
                              + (warp_to[1] - pc[1]) ** 2) ** 0.5
                        self._set_walk_status(
                            f"🌀 ตามเพื่อนเข้าวาร์ป (อีก {wd:.0f}px)", ORANGE)
                        self._sleep_unless_stopped(self.walk_running, 0.2)
                        continue
                    half = min(region[2] - region[0], region[3] - region[1]) / 2.0
                    # เพื่อนหายตอนอยู่ "ริมขอบแผนที่" = เดินเร็วจนหลุดระยะเรดาร์
                    # (หรือมุ่งไปวาร์ป) — ไล่ตามทิศที่เห็นล่าสุดต่ออีกพักใหญ่
                    # แล้วค่อยยอมแพ้ ถ้าหายตอนอยู่ใกล้ตัว = วาร์ป/ออกปาร์ตี้ ไล่มั่วไม่ได้
                    if (last_mate and gone <= 6.0
                            and ((last_mate[0] - pc[0]) ** 2
                                 + (last_mate[1] - pc[1]) ** 2) ** 0.5 >= half * 0.5):
                        go(last_mate[0] - pc[0], last_mate[1] - pc[1])
                        self._set_walk_status(
                            "🏃 เพื่อนหลุดขอบแผนที่ — ไล่ตามทิศที่เห็นล่าสุด", ORANGE)
                        self._sleep_unless_stopped(self.walk_running, 0.25)
                        continue
                    release()
                    self._set_walk_status(
                        f"👀 ไม่เห็นเพื่อนบนแผนที่ ({int(gone)} วิ) — เข้าปาร์ตี้อยู่ไหม? "
                        f"หรือเพื่อนวาร์ปไปแมพอื่น", ORANGE)
                    self._sleep_unless_stopped(self.walk_running, 0.6)
                    continue
                lost_since = None
                warp_armed = True    # เห็นเพื่อนอยู่ = มีสิทธิ์ตามเข้าวาร์ปรอบใหม่
                warp_to = None       # เพื่อนโผล่กลับมา — เลิกเดินเข้าวาร์ปทันที
                # ปาร์ตี้หลายจุดฟ้า + มิเนียนหน้าตาเหมือนกันอีก — ระบุ "ตัวจริง"
                # ด้วยชื่อ แล้วล็อคเกาะติดข้ามเฟรม:
                #   โหมดเม้าส์/คีย์บอร์ด: ชี้เม้าส์ที่ตัว ชื่อโผล่ทันทีแม้อยู่ไกล
                #   (ผู้ใช้บอก 2026-08-01) = รู้ตัวจริงก่อนออกเดิน ตามได้ไม่เพี้ยน
                #   โหมดจอย: ชื่อโผล่เฉพาะตอนใกล้ — เดินเข้าไปเช็คทีละจุดแบบเดิม
                mates_ok = [m for m in mates
                            if all((m[0] - bx) ** 2 + (m[1] - by) ** 2 > (10 * ms) ** 2
                                   for bx, by, until in skip if until > time.time())]
                tpl_on = self._follow_name_tpl() is not None
                if lock is not None:
                    # เกาะติดเป้าเดิม: จุดที่ขยับจากตำแหน่งล่าสุดไม่เกินก้าวเดียว
                    cands = [m for m in mates
                             if (m[0] - lock[0]) ** 2 + (m[1] - lock[1]) ** 2
                             <= scale_len(20) ** 2]
                    if cands:
                        cands.sort(key=lambda m: (m[0] - lock[0]) ** 2
                                   + (m[1] - lock[1]) ** 2)
                        lock[0], lock[1] = cands[0][0], cands[0][1]
                        lock_seen = time.time()
                    elif time.time() - lock_seen > 1.5:
                        lock = None      # เป้าหายจากแผนที่ (บังกัน/ข้ามแมพ) — หาใหม่
                if (lock is not None and tpl_on and not pad_on
                        and time.time() >= lock_verify):
                    # ยืนยันชื่อซ้ำเป็นระยะ — กันล็อคเผลอย้ายไปเกาะจุดอื่นตอนเดินตัดกัน
                    lock_verify = time.time() + 10.0
                    got = self._hover_lock_name(pc, mates)
                    if got == "near" or (got is not None
                            and (got[0] - lock[0]) ** 2
                            + (got[1] - lock[1]) ** 2 <= scale_len(25) ** 2):
                        lock_miss = 0    # "near" = ชื่อยังอยู่ข้างตัวเรา ก็ถือว่าผ่าน
                        name_ok = time.time() + 12.0
                    else:
                        lock_miss += 1
                        if lock_miss >= 2:
                            lock, lock_miss = None, 0
                            self._push_mini_log(
                                "🔎 เป้าที่เกาะอยู่ยืนยันชื่อไม่ผ่าน — หาตัวจริงใหม่")
                if lock is None:
                    if not mates_ok:
                        # ทุกจุดที่เห็นถูกพิสูจน์แล้วว่าไม่ใช่คนที่เลือก — ยืนรอให้จุด
                        # หมดอายุข้าม (12 วิ) หรือคนที่ใช่โผล่มา ห้ามล้างรายการทันที
                        # ไม่งั้นวนกลับไปเดินหาจุดปลอม (มิเนียน) ตัวเดิมไม่รู้จบ
                        release()
                        self._set_walk_status(
                            "🔎 แถวนี้ยังไม่เจอคนที่เลือกไว้ — ยืนรอ", ORANGE)
                        self._sleep_unless_stopped(self.walk_running, 0.5)
                        continue
                    fx, fy, _a = mates_ok[0]   # จุดใกล้สุดที่ยังไม่ถูกข้าม
                    if not tpl_on:
                        lock = [fx, fy]        # ไม่เจาะจงคน = เอาจุดใกล้สุด
                        lock_seen = time.time()
                    elif not pad_on:
                        # ชี้เม้าส์ระบุตัวจริงจากแถบเลือดบนจอ — ไม่ต้องเดินไปดูใกล้ๆ
                        # จำจุดที่กำลังไล่ตรวจ (probe) ไว้ตัดสินใจเลิกไล่
                        if (probe and (fx - probe[0]) ** 2 + (fy - probe[1]) ** 2
                                <= scale_len(15) ** 2):
                            probe[0], probe[1] = fx, fy
                        else:
                            probe = [fx, fy, time.time(), 0]
                        if time.time() >= name_next:
                            name_next = time.time() + 1.5
                            got = self._hover_lock_name(pc, mates_ok)
                            if got == "near":
                                # เจอชื่อแล้วแต่เพื่อนยืนติดตัวจนจุดกลืนกับลูกศร —
                                # ไม่ต้องเดินไปไหน ยืนเฉยๆ รอจุดแยกออกมาค่อยล็อค
                                name_ok = time.time() + 12.0
                                name_miss = 0
                                name_next = time.time() + 4.0   # ลดถี่ ไม่แย่งเม้าส์รัว
                                probe = None
                                release()
                                self._set_walk_status(
                                    "✅ เพื่อนอยู่ข้างตัว (ยืนยันชื่อแล้ว) — ซัพพอร์ตได้เลย",
                                    GREEN)
                                self._sleep_unless_stopped(self.walk_running, 0.4)
                                continue
                            elif got is not None:
                                lock = [got[0], got[1]]
                                lock_seen = time.time()
                                lock_verify = time.time() + 10.0
                                name_ok = time.time() + 12.0
                                name_miss = 0
                                probe = None
                                self._push_mini_log("🎯 เจอชื่อที่ล็อคไว้ — เกาะติดตัวนี้")
                            else:
                                # ไม่เจอชื่อเลย — จุดที่ไล่อยู่ใกล้พอที่ตัวจริงต้อง
                                # อยู่ในจอแล้ว (≤45px) แต่ชี้ไม่เจอ 2 รอบ หรือไล่มา
                                # เกิน 8 วิ = ไม่ใช่คนของเรา (ผู้เล่นอื่น/กิลด์เดิน
                                # ผ่าน) — ข้ามจุดนี้ ไปดูจุดอื่น/ยืนรอ ห้ามไล่ข้ามเมือง
                                probe[3] += 1
                                d0 = ((fx - pc[0]) ** 2 + (fy - pc[1]) ** 2) ** 0.5
                                if ((probe[3] >= 2 and d0 <= scale_len(45))
                                        or time.time() - probe[2] > 8.0):
                                    skip.append((fx, fy, time.time() + 20))
                                    probe = None
                                    name_miss += 1
                                    if name_miss >= 6:
                                        name_miss = 0
                                        self._push_mini_log(
                                            "⚠️ ชี้หาชื่อไม่เจอติดกันหลายจุด — ถ้าเพื่อน"
                                            "อยู่ข้างๆ แปลว่าภาพชื่อเก่า/ครอปพลาด "
                                            "ไปครอปใหม่ที่ปุ่ม 👥")
                                    self._set_walk_status(
                                        "🔎 จุดนี้ไม่ใช่คนที่เลือก — ไปดูจุดอื่น", ORANGE)
                                    self._sleep_unless_stopped(self.walk_running, 0.3)
                                    continue
                    else:
                        # โหมดจอย: ชื่อเห็นเฉพาะตอนใกล้ — เดินเข้าไปเช็คแบบเดิม
                        d0 = ((fx - pc[0]) ** 2 + (fy - pc[1]) ** 2) ** 0.5
                        if d0 <= keep * 1.6 and time.time() >= name_next:
                            name_next = time.time() + 1.2
                            if self._mate_name_on_screen() is None:
                                skip.append((fx, fy, time.time() + 12))
                                name_miss += 1
                                if name_miss >= 6:
                                    name_miss = 0
                                    self._push_mini_log(
                                        "⚠️ เทียบชื่อไม่ตรงติดกันหลายจุด — ภาพชื่อ"
                                        "อาจเก่า/ครอปพลาด ไปครอปใหม่ที่ปุ่ม 👥")
                                self._set_walk_status(
                                    "🔎 ไม่ใช่คนที่เลือก — ไปดูจุดอื่น", ORANGE)
                                self._sleep_unless_stopped(self.walk_running, 0.3)
                                continue
                            lock = [fx, fy]
                            lock_seen = time.time()
                            name_ok = time.time() + 12.0
                            name_miss = 0
                if lock is not None:
                    fx, fy = lock[0], lock[1]
                else:
                    fx, fy, _a = mates_ok[0]   # ยังไม่ยืนยันตัว — เดินเข้าหาไปก่อน
                last_mate = (fx, fy, time.time())   # จุดอ้างอิงของ flow เพื่อนหาย/วาร์ป
                dx, dy = fx - pc[0], fy - pc[1]
                dist = (dx * dx + dy * dy) ** 0.5
                if dist > keep:
                    go(dx, dy)
                    # ทิศกลับด้าน/เดินไม่ออก มีตัววัดจากพื้นหลังแผนที่ดูแลอยู่ข้างบนแล้ว
                    self._set_walk_status(
                        f"🤝 ตามเพื่อน (ห่าง {dist:.0f}px / อยากอยู่ {keep:.0f}px)"
                        + (" [สลับทิศ]" if flip[0] else ""), ORANGE)
                elif dist < near:
                    go(-dx, -dy)              # ประชิดเกินไป — ถอยออกมาหน่อย
                    self._set_walk_status(
                        f"↔️ ใกล้เพื่อนเกินไป (ห่าง {dist:.0f}px) — ถอยออก", ORANGE)
                else:
                    release()
                    tag = " ✔ยืนยันชื่อแล้ว" if time.time() < name_ok else ""
                    self._set_walk_status(
                        f"✅ อยู่ข้างเพื่อนระยะพอดี (ห่าง {dist:.0f}px){tag} — ซัพพอร์ตได้เลย",
                        GREEN)
                self._walk_at_rest.set()
                self._sleep_unless_stopped(self.walk_running, max(0.08, min(step, 0.3)))
        except Exception as e:
            self._set_walk_status(f"⚠️ {str(e) or type(e).__name__}", RED)
        finally:
            release()
            self._walk_at_rest.set()
        self.after(0, self._update_walk_ui)

    def _follow_gap_val(self):
        # พื้นต่ำสุด 12px: วัดจริง 2026-08-01 ตั้ง 5px แล้วบอทพยายามไปยืนทับตัวเพื่อน
        # จุดเพื่อนบนแผนที่เลยกลืนกับลูกศรตัวเรา หายๆ โผล่ๆ เดินเต้นไปมาน่างง
        # (จุดเริ่มกลืนกันที่ระยะ ~13px)
        try:
            return max(12.0, float(self.follow_gap.get()))
        except (ValueError, AttributeError):
            return 25.0

    def _set_walk_status(self, text, color=None):
        # ลูปเดินยิงสถานะทุก ~0.2 วิ ส่วนใหญ่ข้อความเดิมเป๊ะ — ข้ามซะ ไม่งั้น
        # คิว UI โดนถมจน คลิก/สลับแท็บ/สกอล อืดทั้งแอป (เจอจริง 2026-08-01)
        key = (text, color)
        if getattr(self, "_walk_status_last", None) == key:
            return
        self._walk_status_last = key
        self.after(0, lambda: self.walk_status.configure(
            text=text, text_color=color or "#888888"))

    # ---------------------------------------- 👁 overlay จุดมาร์คบนแผนที่ ----
    # หน้าต่างใสวางทับแผนที่ย่อ วาดจุดที่มาร์คไว้ + วงขอบเขต ให้เห็นด้วยตาว่าบอทจะเดิน
    # ได้ไกลแค่ไหน — จุดต้อง "อยู่นิ่งกับฉากเกม" ไม่เลื่อนตามไอคอนตัวเรา (ผู้ใช้ขอ)
    OVL_TICK = 250        # วาดใหม่ทุกกี่มิลลิวินาที

    def _toggle_overlay(self):
        if self.ovl_on.get():
            self._ovl_open()
        else:
            self._ovl_close()
        self._save_config()

    def _ovl_open(self):
        if getattr(self, "_ovl_win", None) is not None:
            return
        x1, y1, x2, y2 = self.aim_region
        win = tk.Toplevel(self)
        win.overrideredirect(True)
        win.attributes("-topmost", True)
        win.attributes("-transparentcolor", "#010101")   # สีนี้ = ทะลุไปเห็นเกม
        win.configure(bg="#010101")
        win.geometry(f"{x2 - x1}x{y2 - y1}+{x1}+{y1}")
        cv = tk.Canvas(win, bg="#010101", highlightthickness=0,
                       width=x2 - x1, height=y2 - y1)
        cv.pack(fill="both", expand=True)
        # ไม่ให้หน้าต่างนี้รับคลิก (คลิกทะลุไปที่เกม) — ไม่งั้นจะบังการเล่น
        try:
            import ctypes
            hwnd = ctypes.windll.user32.GetParent(win.winfo_id())
            style = ctypes.windll.user32.GetWindowLongW(hwnd, -20)   # GWL_EXSTYLE
            ctypes.windll.user32.SetWindowLongW(
                hwnd, -20, style | 0x80000 | 0x20)                   # LAYERED | TRANSPARENT
        except Exception:
            pass
        self._ovl_win, self._ovl_cv = win, cv
        self._ovl_home = HomeTracker(self._map_speed_val(), gate=self._move_cmd_active)
        self._ovl_home.update(grab_bgr(self.aim_region))
        self._ovl_state = None
        threading.Thread(target=self._ovl_worker, daemon=True).start()
        self._ovl_draw()

    def _ovl_worker(self):
        """คำนวณของ overlay ในเธรดพื้นหลัง (แคปจอ + วัดระยะ + หาตัวเรา)

        เดิมทำทั้งหมดใน _ovl_draw บนเธรด UI — กิน 75ms ทุก 250ms ทำเธรดหลักสะดุด
        117ms จนรู้สึกหน่วงตอนสลับแท็บ (วัดจริง 2026-07-30) ตอนนี้ UI แค่วาดเส้น"""
        n = 0
        while self.ovl_on.get() and self._ovl_win is not None:
            try:
                frame = grab_bgr(self.aim_region)
                dx, dy = self._ovl_home.update(frame)
                n += 1
                found = None
                if n % 3 == 1:      # หาตัวเราแค่ 1 ใน 3 รอบพอ (มันแทบไม่ขยับบนแผนที่)
                    found = find_player_dot(frame)
                    if found:
                        self._ovl_me = found
                self._ovl_state = (dx, dy, self._ovl_me is not None)
            except Exception:
                pass
            time.sleep(0.22)

    def _ovl_close(self):
        win = getattr(self, "_ovl_win", None)
        if win is not None:
            try:
                win.destroy()
            except Exception:
                pass
        self._ovl_win = self._ovl_cv = None

    def _ovl_mark_here(self):
        """มาร์คจุดใหม่ตรงที่ยืนอยู่ตอนนี้"""
        if getattr(self, "_ovl_home", None) is not None:
            self._ovl_home.reset()
            self._ovl_home.update(grab_bgr(self.aim_region))
        self._push_mini_log("📍 มาร์คจุดใหม่ตรงนี้แล้ว")

    def _ovl_draw(self):
        """วาดจุดมาร์ค + วงขอบเขตใหม่ทุก ~0.25 วิ"""
        if not self.ovl_on.get() or getattr(self, "_ovl_win", None) is None:
            return
        try:
            x1, y1, x2, y2 = self.aim_region
            w, h = x2 - x1, y2 - y1
            self._ovl_win.geometry(f"{w}x{h}+{x1}+{y1}")   # กรอบแผนที่ขยับก็ตามไป
            # ค่าคำนวณมาจากเธรดพื้นหลัง (_ovl_worker) — ตรงนี้แค่วาด ห้ามแคป/คำนวณเอง
            st = self._ovl_state
            if st is None:
                self.after(self.OVL_TICK, self._ovl_draw)
                return
            dx, dy, found = st
            # ภาพนิ่ง (ยืนอยู่กับที่ กรอบเดิม) = ไม่ต้องวาดซ้ำทุก 0.25 วิ — ลดภาระ
            # เธรด UI ที่ทำให้สลับแท็บ/สกอลอืด (เจอจริง 2026-08-01)  ยังบังคับวาด
            # อย่างน้อยทุก 2 วิ เผื่อผู้ใช้แก้ค่ากรอบ/รัศมีระหว่างยืนนิ่ง
            sig = (round(dx), round(dy), bool(found), x1, y1, w, h)
            if (getattr(self, "_ovl_sig", None) == sig
                    and time.time() < getattr(self, "_ovl_sig_t", 0.0) + 2.0):
                self.after(self.OVL_TICK, self._ovl_draw)
                return
            self._ovl_sig = sig
            self._ovl_sig_t = time.time()
            cv = self._ovl_cv
            cv.delete("all")
            me = getattr(self, "_ovl_me", None) or (w / 2, h / 2)
            # จุดที่มาร์คไว้ = ตำแหน่งตัวเรา ลบระยะที่เดินออกมา (จึงนิ่งอยู่กับฉากเกม)
            mx, my = me[0] - dx, me[1] - dy
            r = self._walk_leash_px()
            # ย่อสัญลักษณ์ตามขนาดแผนที่จริงของจอนี้ — จอเล็กแผนที่เล็ก ถ้าใช้ px คงที่
            # กากบาท/จุดจะใหญ่จนบังแผนที่ (แนวเดียวกับที่ทำทั้งโปรแกรม)
            s = max(0.5, min(1.6, w / 320.0))
            cross, dot, mine = 7 * s, 3 * s, 4 * s
            col = "#ffd24a"
            sq = self.ovl_shape.get().startswith("⬛")
            fz = self._farm_zone_px()      # กรอบฟาร์มของบอท (วงส้ม) — วาดคู่กันให้เห็นทั้งคู่
            for rad, cc, wd in ((fz, "#ff8a3d", 2), (r, col, 2)):
                if rad <= 0:
                    continue
                if sq:
                    cv.create_rectangle(mx - rad, my - rad, mx + rad, my + rad,
                                        outline=cc, width=wd)
                else:
                    cv.create_oval(mx - rad, my - rad, mx + rad, my + rad,
                                   outline=cc, width=wd)
            cv.create_line(mx - cross, my, mx + cross, my, fill=col, width=2)
            cv.create_line(mx, my - cross, mx, my + cross, fill=col, width=2)
            cv.create_oval(mx - dot, my - dot, mx + dot, my + dot, fill=col, outline="")
            cv.create_oval(me[0] - mine, me[1] - mine, me[0] + mine, me[1] + mine,
                           outline="#5ad1ff", width=2)
            dist = (dx * dx + dy * dy) ** 0.5
            cv.create_text(6 * s, h - 8 * s, anchor="w", fill=col,
                           font=("Segoe UI", max(7, int(9 * s)), "bold"),
                           text=(f"ห่างจุดมาร์ค {dist:.0f}px | เดิน {r:.0f} | ฟาร์ม "
                                 f"{fz:.0f}" if fz else f"ห่างจุดมาร์ค {dist:.0f}/{r:.0f}px"))
        except Exception:
            pass
        self.after(self.OVL_TICK, self._ovl_draw)

    def _move_cmd_active(self):
        """ตอนนี้มี "คำสั่งเดิน" จากทางไหนอยู่ไหม (สติ๊ก / WASD ที่คนกด / ลูปเดินคีย์บอร์ด)

        ตัววัดระยะใช้ตัดสินว่าควรสะสมการเลื่อนของแผนที่ไหม — ไม่ได้สั่งเดินแต่แผนที่ขยับ
        คือมอน/ผู้เล่นอื่น/เอฟเฟกต์ ไม่ใช่เราเดิน เอามาสะสมแล้วจุดมาร์คไหลเอง"""
        try:
            if self._wasd_held:
                return True
            if self._pad.moving():
                return True
            if self.walk_running.is_set() and not self.walk_paused.is_set():
                return True
            return self.aim_running.is_set() and not self.relog_active.is_set()
        except Exception:
            return True

    def _map_speed_val(self):
        try:
            return max(0.0, float(self.map_speed.get()))
        except (ValueError, AttributeError):
            return 0.0

    def _zoom_map_out(self, clicks=8):
        """สกรอลลงบนมินิแมพจนซูมออกสุด — ให้สเกลแผนที่เท่ากันทุกครั้ง/ทุกตัวละคร

        วัดจากเกมจริง 2026-07-30: สกรอลขึ้น=ซูมเข้า ลง=ซูมออก และค่าเริ่มต้นคือออกสุด
        อยู่แล้ว — แต่เกมจำระดับซูมไว้ ถ้าเผลอซูมเข้าค้าง ตัววัดระยะ/ค่าจูน/กรอบ
        จะเพี้ยนทั้งชุดโดยไม่รู้ตัว จึงบังคับออกสุดก่อนจูนเสมอ (แนวคิดจากผู้ใช้:
        ซูมออกเห็นวงกว้าง ภูมิประเทศนิ่งเยอะขึ้น ตัวเทียบภาพจับคู่แม่นขึ้น)"""
        try:
            x1, y1, x2, y2 = self.aim_region
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
            old = self.mouse_ctl.position
            self.mouse_ctl.position = (cx, cy)
            time.sleep(0.3)
            for _ in range(int(clicks)):
                self.mouse_ctl.scroll(0, -1)
                time.sleep(0.15)
            time.sleep(0.4)
            self.mouse_ctl.position = old
        except Exception:
            pass

    def _tune_map_speed(self):
        """จูนความเร็วตัวละครเทียบมินิแมพ — เดินสั้นๆ 2 ทิศ วัดว่ามินิแมพเลื่อนกี่ px/วินาที

        ค่านี้ทำให้ทุกอย่างที่ใช้ระยะสัมพันธ์กัน: ตั้งจังหวะวัดให้พอดีความเร็วตัวนั้น
        ตั้งแต่ครั้งแรก และตรวจได้ว่าค่าที่วัดมาสมเหตุสมผลไหม — ตัวละครแต่ละตัวเดิน
        ไม่เท่ากัน ซึ่งผู้ใช้ชี้ว่าเป็นต้นเหตุความเพี้ยนทั้งหมด (2026-07-30)"""
        def work():
            try:
                if not self._pad.start(on_log=self._push_mini_log):
                    self._set_walk_status("⚠️ เปิดจอยไม่ได้ — จูนความเร็วไม่ได้", RED)
                    return
                wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
                if wins:
                    focus_window(wins[0][0])
                    time.sleep(0.5)
                self._set_walk_status("📐 ซูมแผนที่ออกสุด แล้วจูน — อย่าเพิ่งกดอะไร...", ORANGE)
                self._zoom_map_out()   # สเกลต้องออกสุดก่อนจูนเสมอ (เกมจำระดับซูมเก่าไว้)
                got = []
                for vx, vy in ((1.0, 0.0), (0.0, 1.0)):
                    h = HomeTracker()
                    h._iv = 0.08          # ยังไม่รู้ความเร็ว วัดถี่ไว้ก่อน
                    h.update(grab_bgr(self.aim_region))
                    t0 = time.time()
                    while time.time() - t0 < 1.6:
                        self._pad.move(vx, vy)
                        h.update(grab_bgr(self.aim_region))
                        time.sleep(0.05)
                    self._pad.move(0, 0)
                    secs = time.time() - t0
                    for _ in range(10):
                        h.update(grab_bgr(self.aim_region))
                        time.sleep(0.05)
                    if h.dist() > 8:
                        got.append(h.dist() / secs)
                    t0 = time.time()          # เดินกลับที่เดิม จะได้ไม่หลุดตำแหน่ง
                    while time.time() - t0 < 1.6:
                        self._pad.move(-vx, -vy)
                        time.sleep(0.05)
                    self._pad.move(0, 0)
                    time.sleep(0.4)
                if not got:
                    self._set_walk_status(
                        "⚠️ จูนไม่ได้ — ตัวละครไม่ขยับ (ติดกำแพง? เกมไม่รับจอย?)", RED)
                    return
                sp = sum(got) / len(got)
                # แยกให้ออกระหว่าง "โดนมอน/กำแพงบล็อก" กับ "แมพนี้สเกลต่างจากแมพก่อน"
                # (เจอจริง 2026-07-30: แมพป่าเดิน 1 วิ = 7px แต่แมพเมือง = 42px —
                #  สเกลมินิแมพต่างกันตามแมพจริงๆ ตามที่ผู้ใช้ทักไว้)
                # วิธีแยก: เดินวัด 2 ขา ถ้าสองขาให้ค่าใกล้กัน = สเกลจริงของแมพนี้ เชื่อได้
                # ต่อให้ต่างจากค่าเดิมมาก / สองขาต่างกันเอง = โดนบล็อกสักขา ไม่บันทึก
                old_sp = self._map_speed_val()
                consistent = (len(got) >= 2 and max(got) <= min(got) * 1.6)
                if not consistent and old_sp > 1 and sp < old_sp * 0.5:
                    self._set_walk_status(
                        f"⚠️ จูนได้ {sp:.0f} px/วิ แต่สองทิศให้ค่าไม่ตรงกัน — น่าจะโดน"
                        f"มอน/กำแพงบล็อก ใช้ค่าเดิม ({old_sp:.0f}) ไปยืนที่โล่งแล้วจูนใหม่",
                        ORANGE)
                    return
                iv = max(0.05, min(0.40, 18.0 / max(1.0, sp)))
                self.after(0, lambda: (self.map_speed.delete(0, tk.END),
                                       self.map_speed.insert(0, f"{sp:.0f}"),
                                       self._save_config()))
                self._set_walk_status(
                    f"✅ จูนแล้ว: ตัวละครนี้ทำให้มินิแมพเลื่อน {sp:.0f} px/วินาที — "
                    f"ระบบจะวัดระยะทุก {iv:.2f} วิ ให้พอดีตัวนี้", GREEN)
                self._push_mini_log(f"📐 จูนความเร็วมินิแมพ: {sp:.0f} px/วิ (วัดทุก {iv:.2f} วิ)")
            except Exception as e:
                self._set_walk_status(f"⚠️ {str(e) or type(e).__name__}", RED)
        threading.Thread(target=work, daemon=True).start()

    def _center_map_region(self):
        """ขยับกรอบแผนที่ให้ไอคอนตัวเราอยู่ตรงกลางพอดี

        จุดมาร์ค/วงขอบเขตทั้งหมดอ้างอิงตำแหน่งตัวเรา ถ้ากรอบไม่ตรง (เช่นย้ายมาจอเล็ก)
        ทุกอย่างจะเพี้ยนตามกันหมด — ปุ่มนี้วัดแล้วจัดให้เองในคลิกเดียว"""
        try:
            x1, y1, x2, y2 = self.aim_region
            w, h = x2 - x1, y2 - y1
            me = find_player_dot(grab_bgr(self.aim_region))
            if me is None:
                self.map_region_label.configure(
                    text="⚠️ หาไอคอนตัวเราไม่เจอ — ลากกรอบให้ครอบแผนที่ก่อน", text_color=ORANGE)
                return
            dx, dy = int(round(me[0] - w / 2)), int(round(me[1] - h / 2))
            sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
            nx1 = max(0, min(sw - w, x1 + dx))
            ny1 = max(0, min(sh - h, y1 + dy))
            self.aim_region = [nx1, ny1, nx1 + w, ny1 + h]
            self._save_config()
            self._ovl_me = None
            me2 = find_player_dot(grab_bgr(self.aim_region))
            off = (((me2[0] - w / 2) ** 2 + (me2[1] - h / 2) ** 2) ** 0.5) if me2 else -1
            self.map_region_label.configure(
                text=f"✅ จัดแล้ว (ตัวเราห่างกลางกรอบ {off:.1f}px)" if off >= 0
                else "✅ จัดกรอบแล้ว", text_color=GREEN)
            self._push_mini_log(f"🎯 จัดกรอบแผนที่ให้ตัวเราอยู่กลางแล้ว (เลื่อน {dx},{dy}px)")
        except Exception as e:
            self.map_region_label.configure(text=f"⚠️ {str(e) or type(e).__name__}",
                                            text_color=RED)

    def _sync_farm_zone(self):
        """ช่อง "กรอบฟาร์ม" ในแท็บเดิน = ค่าเดียวกับรัศมีปักหลักของแท็บบอท"""
        try:
            v = self.farm_zone_px.get().strip()
            if v.isdigit():
                self.leash_r.delete(0, tk.END)
                self.leash_r.insert(0, v)
                if not self.leash_on.get():
                    self.leash_on.select()   # ตั้งค่าแล้วต้องเปิดใช้ให้ด้วย
                self._save_config()
        except Exception:
            pass

    def _farm_zone_px(self):
        try:
            return max(20.0, float(self.farm_zone_px.get()))
        except (ValueError, AttributeError):
            return 0.0

    def _walk_leash_px(self):
        try:
            return max(20.0, float(self.walk_leash_px.get()))
        except (ValueError, AttributeError):
            return 70.0

    def _walk_go_home(self, home, leash, pad_on, held):
        """เดินกลับจุดที่มาร์คไว้จนเข้าใกล้พอ — คืน True เมื่อเดินกลับไปแล้ว

        แทนระบบ "เฝ้าจุดยืน" เดิมที่แยกเป็นอีกฟังก์ชัน (ต้องเปิดคู่กันและแย่งปุ่มกัน)
        ตอนนี้รวมมาเป็นสวิตช์เดียวของโหมดเดิน ใช้ได้กับทุกรูปแบบ"""
        t0 = time.time()
        flip = bool(self.walk_flip.get())
        chk_d, chk_t = None, time.time()
        while self.walk_running.is_set() and time.time() - t0 < 20:
            hdx, hdy = home.update(grab_bgr(self.aim_region))
            dist = (hdx * hdx + hdy * hdy) ** 0.5
            # เดินแล้วระยะไม่ลด = ทิศกลับด้าน (ยังไม่มีค่าจูนสติ๊ก) — สลับแล้วลองใหม่
            if time.time() - chk_t > 1.5:
                if chk_d is not None and dist > chk_d - 2:
                    flip = not flip
                    self._push_mini_log("🔄 เดินกลับแล้วระยะไม่ลด — สลับทิศให้แล้ว")
                chk_d, chk_t = dist, time.time()
            elif chk_d is None:
                chk_d = dist
            if flip:
                hdx, hdy = -hdx, -hdy
            # เป้าแค่ "กลับเข้ามาในกรอบ" (70%) พอ — เดิมตั้ง 35% ซึ่งกลางวงมอนที่บล็อก
            # ทางแทบเข้าไม่ถึง เลยเดินฝ่ามอนจนหมดเวลา 20 วิทุกรอบ แล้วแพทเทิร์นก็ลาก
            # ออกไปอีก วนซ้ำไม่จบ (log จริง 2026-07-30: ระยะค้าง ~100px ตลอดการรัน)
            if dist <= leash * 0.7:
                self._set_walk_status(f"🏠 กลับถึงจุดที่เริ่มแล้ว (ห่าง {dist:.0f}px)", GREEN)
                home.reset()
                return True
            # ทิศกลับ = ตรงข้ามกับที่เดินออกมา
            dirs = farm_direction(-hdx, -hdy, 3.0)
            # ใช้สติ๊กได้เฉพาะเมื่อ "จูนทิศสติ๊กแล้ว" — ไม่มีค่าจูน ทิศสติ๊กกับทิศแผนที่ไม่ตรงกัน
            # (เอียงได้ถึง 38-71 องศา) เดินกลับยังไงก็ไม่เข้าจุด สลับทิศก็ไม่ช่วยเพราะไม่ใช่
            # แค่กลับด้าน — กรณีนั้นใช้ WASD ที่ทิศตรงกับแกนแผนที่มากกว่า (เจอจริง 2026-07-30)
            if pad_on and self._pad_cal:
                v = PadController.vec_from_cal(self._pad_cal, -hdx, -hdy)
                self._pad.move(v[0], v[1])
            else:
                want = dirs_to_keys(dirs, bool(self.walk_swap_lr.get()),
                                    bool(self.walk_swap_ud.get()))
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
            self._set_walk_status(f"🏠 ห่างจุดที่เริ่ม {dist:.0f}px — กำลังเดินกลับ", ORANGE)
            # ต้องเว้นจังหวะให้แผนที่เลื่อนพอที่จะวัดได้ — วัดถี่เกิน (0.2 วิ) ภาพแทบไม่ต่าง
            # ตัววัดจะคืน 0 ทุกครั้ง ระยะเลยไม่ลดสักที (เจอจริง 2026-07-30: ค้าง 100px)
            self._sleep_unless_stopped(self.walk_running, 0.05)
        return False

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
        # วิธีหลัก: เทียบ "วงตัวเราบนแผนที่ย่อ" กับตำแหน่งตอนมาร์คจุดไว้
        # (เปลี่ยนมาใช้อันนี้ 2026-07-30 ตามที่ผู้ใช้เจอปัญหา: วิธีเดิมเทียบภาพพื้นหลัง
        #  ทั้งกรอบ พอฟาร์มไปมอนเดินไปมา/เอฟเฟกต์สกิลบัง ภาพอ้างอิงเพี้ยนแล้วระบบคิดว่า
        #  หลุดจุดตลอด เดินมั่วไปเรื่อย — ตำแหน่งวงตัวเราไม่สนใจฉากรอบตัวเลย จึงนิ่งกว่ามาก)
        if self._anchor_dot is not None:
            pc = find_player_dot(bgr)
            if pc is not None:
                return (self._anchor_dot[0] - pc[0], self._anchor_dot[1] - pc[1])
        # หาวงตัวเราไม่เจอ (โดนจุดมอนทับ/แผนที่ถูกบัง) — ค่อยใช้วิธีเทียบภาพพื้นหลังแทน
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
            if self.relog_active.is_set():
                continue   # กำลังออก-เข้าเกม — งดเดินแก้จุด (เดี๋ยวกด WASD ใส่หน้าเมนู)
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
        key = (text, color)
        if getattr(self, "_anchor_status_last", None) == key:
            return   # สถานะซ้ำ — ไม่ยิงเข้าคิว UI
        self._anchor_status_last = key
        self.after(0, lambda: self.anchor_status.configure(text=text, text_color=color))

    def _correct_position(self, tol, swap_lr=False, swap_ud=False):
        """เทียบแผนที่กับภาพจุดยืน ถ้าหลุดจุดให้เดิน WASD กลับ เช็คซ้ำทุกก้าวจนตรง"""
        if self.relog_active.is_set():
            return   # กำลังออก-เข้าเกม — ห้ามกด WASD และห้ามไปยุ่งธง walk_paused
        self.walk_paused.set()               # ขอให้เดินออโต้พัก จะได้ไม่แย่งปุ่มกัน
        self._walk_at_rest.wait(timeout=3)
        pad_on = self._walk_pad_on()
        held = []
        try:
            for _ in range(60):              # กันลูปค้าง: แก้ได้มากสุด ~60 ก้าวต่อรอบ
                if not self.anchor_running.is_set() or self.relog_active.is_set():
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
                if pad_on:
                    vx, vy = self.keys_to_vec(keys)
                    self._pad.move(vx, vy)
                    time.sleep(0.15)
                    self._pad.move(0, 0)
                else:
                    for k in keys:
                        pydirectinput.keyDown(k)
                        held.append(k)
                    time.sleep(0.15)         # เดินก้าวสั้นๆ แล้ววัดใหม่ ค่อยๆ เข้าเป้า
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
            # ระหว่าง relog ธง walk_paused เป็นของระบบล็อกอินกลับ — ห้ามเคลียร์ทับ
            # (relog เคลียร์เองตอนจบ) ไม่งั้นเดินออโต้ตื่นมากดปุ่มกลางหน้าเมนู
            if not self.relog_active.is_set():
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
        self._pad_pick_btn(r2, self.attack_keys, append=True, width=40).pack(side="left", padx=6)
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

        box = getattr(self, "_notify_box", box)   # ย้ายทั้งก้อนไปแท็บตั้งค่า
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

        box_hl = self._collapsible(box, "🩺 เฝ้าสุขภาพบอท (รายงานเข้ามือถือ)")
        r_hl = ctk.CTkFrame(box_hl)
        r_hl.pack(fill="x", pady=4)
        self.health_on = ctk.CTkSwitch(
            r_hl, text="🩺 เฝ้าสุขภาพบอท — ส่งรายงานเข้า Discord ทุก",
            font=ctk.CTkFont(size=14), command=self._toggle_health)
        self.health_on.pack(side="left", padx=(12, 4), pady=6)
        self.health_mins = ctk.CTkEntry(r_hl, width=52, justify="center")
        self.health_mins.insert(0, "30")
        self.health_mins.pack(side="left", padx=2)
        ctk.CTkLabel(r_hl, text="นาที (ผิดปกติจะเด้งทันทีพร้อมภาพจอ)").pack(side="left", padx=(4, 6))
        ctk.CTkButton(r_hl, text="ส่งสรุปตอนนี้", width=110, fg_color="#444444",
                      hover_color="#555555",
                      command=lambda: threading.Thread(target=self._health_report,
                                                       daemon=True).start()
                      ).pack(side="left", padx=(4, 8))
        self.health_label = ctk.CTkLabel(box_hl, text="ปิดอยู่ — เปิดไว้ตอนออกไปข้างนอก จะรู้ทันทีถ้าบอทค้าง/ตาย/หลุดเกม",
                                         text_color="#888888", justify="left")
        self.health_label.pack(anchor="w", padx=12, pady=(0, 4))

        box_dc = self._collapsible(box, "🤖 บอท Discord — สั่งงานจากมือถือ")
        r_dc1 = ctk.CTkFrame(box_dc)
        r_dc1.pack(fill="x", pady=(2, 2))
        ctk.CTkLabel(r_dc1, text="Bot Token:", font=ctk.CTkFont(size=13)
                     ).pack(side="left", padx=(12, 4), pady=6)
        self.dc_token = ctk.CTkEntry(r_dc1, width=260, show="*",
                                     placeholder_text="วาง Bot Token จาก Discord Developer Portal")
        self.dc_token.pack(side="left", padx=2, fill="x", expand=True)
        r_dc2 = ctk.CTkFrame(box_dc)
        r_dc2.pack(fill="x", pady=2)
        ctk.CTkLabel(r_dc2, text="Channel ID:", font=ctk.CTkFont(size=13)
                     ).pack(side="left", padx=(12, 4), pady=6)
        self.dc_channel = ctk.CTkEntry(r_dc2, width=170, placeholder_text="ไอดีห้องที่จะสั่งงาน")
        self.dc_channel.pack(side="left", padx=2)
        ctk.CTkLabel(r_dc2, text="ไอดีของฉัน:", font=ctk.CTkFont(size=13)
                     ).pack(side="left", padx=(10, 4))
        self.dc_owner = ctk.CTkEntry(r_dc2, width=170,
                                     placeholder_text="User ID ของคุณ (กันคนอื่นสั่ง)")
        self.dc_owner.pack(side="left", padx=2)
        r_dc3 = ctk.CTkFrame(box_dc)
        r_dc3.pack(fill="x", pady=2)
        self.dc_on = ctk.CTkSwitch(r_dc3, text="🤖 เปิดรับคำสั่งจาก Discord",
                                   font=ctk.CTkFont(size=14), command=self._toggle_dc_bot)
        self.dc_on.pack(side="left", padx=(12, 6), pady=6)
        ctk.CTkButton(r_dc3, text="ทดสอบส่ง", width=100, fg_color="#444444",
                      hover_color="#555555",
                      command=lambda: threading.Thread(
                          target=lambda: self._dc_send("🤖 ทดสอบบอท Discord — ต่อสำเร็จ ✅\n"
                                                       + self.DC_HELP), daemon=True).start()
                      ).pack(side="left", padx=4)
        r_team = ctk.CTkFrame(box_dc)
        r_team.pack(fill="x", pady=2)
        ctk.CTkLabel(r_team, text="ชื่อเครื่องนี้:", font=ctk.CTkFont(size=13)
                     ).pack(side="left", padx=(12, 4), pady=6)
        self.dc_node = ctk.CTkEntry(r_team, width=140, placeholder_text="เช่น คอมหลัก")
        self.dc_node.pack(side="left", padx=2)
        self.dc_team = ctk.CTkSwitch(r_team, text="🔗 เชื่อมกับเครื่องอื่นในห้องนี้",
                                     font=ctk.CTkFont(size=14), command=self._save_config)
        self.dc_team.pack(side="left", padx=(12, 4))
        ctk.CTkLabel(r_team, text="รายงานทุก", font=ctk.CTkFont(size=13)
                     ).pack(side="left", padx=(12, 4))
        self.team_mins = ctk.CTkEntry(r_team, width=52, justify="center")
        self.team_mins.insert(0, "10")
        self.team_mins.pack(side="left", padx=2)
        self.team_mins.bind("<FocusOut>", lambda _e: self._save_config())
        ctk.CTkLabel(r_team, text="นาที (0 = ไม่รายงานเอง เรียกดูเมื่อต้องการด้วย !ทีม)",
                     font=ctk.CTkFont(size=12), text_color="#888888").pack(side="left", padx=(4, 6))
        self.team_label = ctk.CTkLabel(box_dc, text="", text_color="#888888",
                                       justify="left", wraplength=740)
        self.team_label.pack(anchor="w", padx=14)
        # ---- 💰 เช็คเงิน: ปุ่มเปิดกระเป๋า + กรอบที่เลขเงินโชว์ ----
        r_money = ctk.CTkFrame(box_dc)
        r_money.pack(fill="x", pady=2)
        ctk.CTkLabel(r_money, text="💰 ปุ่มเปิดกระเป๋า:", font=ctk.CTkFont(size=13)
                     ).pack(side="left", padx=(12, 4), pady=6)
        self.money_key = ctk.CTkEntry(r_money, width=60, justify="center")
        self.money_key.insert(0, "f1")
        self.money_key.pack(side="left", padx=2)
        self.money_key.bind("<FocusOut>", lambda _e: self._save_config())
        ctk.CTkButton(r_money, text="🖱 ตั้งกรอบเลขเงิน", width=150, fg_color="#444444",
                      hover_color="#555555", command=self._pick_money_region
                      ).pack(side="left", padx=(10, 4))
        ctk.CTkButton(r_money, text="ลองเช็คเลย", width=110, fg_color="#444444",
                      hover_color="#555555",
                      command=lambda: threading.Thread(target=self._money_check,
                                                       daemon=True).start()
                      ).pack(side="left", padx=4)
        self.money_label = ctk.CTkLabel(box_dc, text="", text_color="#888888", justify="left")
        self.money_label.pack(anchor="w", padx=14)
        self._refresh_money_label()
        self.dc_label = ctk.CTkLabel(box_dc, text="ปิดอยู่", text_color="#888888", justify="left",
                                     wraplength=760)
        self.dc_label.pack(anchor="w", padx=12, pady=(0, 2))
        ctk.CTkLabel(box_dc, text="คำสั่ง: !สถานะ · !จอ · !เริ่ม · !หยุด · !กลับ · !แชนแนล 2 · !ช่วย\n"
                              "วิธีเอา Token: discord.com/developers → New Application → Bot → Reset Token\n"
                              "แล้วเชิญบอทเข้าเซิร์ฟเวอร์ (OAuth2 → URL Generator → bot + Send Messages/Read History)\n"
                              "Channel ID / User ID: เปิด Developer Mode ใน Discord แล้วคลิกขวาห้อง/ชื่อตัวเอง → Copy ID",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(0, 6))

        # แถวตั้งค่าฟาร์มบอทชุดนี้ (บอส/หมุนกล้อง/เรียนมอน/สลับแกน/ความไวจุดแดง)
        # ถูกถอดออกจากหน้าตั้งค่าตามคำสั่งผู้ใช้ 2026-08-01 — สร้าง widget ไว้
        # แต่ไม่ pack เพราะ config/โค้ดส่วนอื่นยังอ้างถึงช่องพวกนี้อยู่
        r_boss = ctk.CTkFrame(box)
        self.avoid_boss = ctk.CTkSwitch(
            r_boss, text="💀 เจอบอสแมพ (กะโหลกขาว) ให้เดินหนีออกห่างอัตโนมัติ",
            font=ctk.CTkFont(size=14), command=self._save_config)
        self.avoid_boss.pack(side="left", padx=(12, 4), pady=6)

        r_cam = ctk.CTkFrame(box)
        self.cam_search = ctk.CTkSwitch(
            r_cam, text="🔄 หมุนกล้องมองหามอน (ตอนหาไม่เจอ หมุนกล้องสำรวจมุมใหม่)",
            font=ctk.CTkFont(size=14), command=self._save_config)
        self.cam_search.pack(side="left", padx=(12, 4), pady=6)

        # ---- โหมดจอย: ให้เกมเล็งให้เอง (แม่นกว่าเล็งเม้าส์มาก) ----
        r_pad = ctk.CTkFrame(box)
        r_pad.pack(fill="x", pady=4)
        self.pad_mode = ctk.CTkSwitch(
            r_pad, text="🎮 โหมดจอย — ให้เกมเล็งมอนให้เอง (แนะนำ: แม่นกว่าเล็งเม้าส์)",
            font=ctk.CTkFont(size=14, weight="bold"), command=self._save_config)
        self.pad_mode.pack(side="left", padx=(12, 4), pady=6)
        ctk.CTkLabel(r_pad, text="ปุ่มสกิลบนจอย:", font=ctk.CTkFont(size=13)
                     ).pack(side="left", padx=(10, 4))
        self.pad_keys = ctk.CTkEntry(r_pad, width=150, justify="center")
        self.pad_keys.insert(0, "RB,A,LB,X")
        self.pad_keys.pack(side="left")
        ctk.CTkButton(r_pad, text="🎮", width=34, fg_color="#444444", hover_color="#555555",
                      command=lambda: self.pick_pad_button(self.pad_keys, append=True,
                                                           raw=True)).pack(side="left", padx=4)
        ctk.CTkButton(r_pad, text="🔌 ทดสอบจอย", width=104, fg_color="#444444",
                      hover_color="#555555",
                      command=self._test_pad).pack(side="right", padx=(4, 8))
        ctk.CTkButton(r_pad, text="🎯 จูนทิศสติ๊ก", width=110, fg_color="#444444",
                      hover_color="#555555",
                      command=self._tune_pad_clicked).pack(side="right", padx=4)
        ctk.CTkLabel(box, text="ในเกมตั้ง Esc → ปุ่มลัด → เปลี่ยนตัวควบคุมเป็น 'จอย' ไว้ (ครั้งเดียว) — เกมจะเล็งมอนให้เอง\n"
                              "บอทจะเดินด้วยสติ๊ก (ได้ทุกองศา ตรงกว่า WASD) หันหน้าหามอนด้วยสติ๊กขวา แล้วกดสกิลตามลำดับ\n"
                              "ปุ่มที่ใส่ได้: RB LB A B X Y ลูกศรขึ้น/ลง/ซ้าย/ขวา — คั่นด้วยจุลภาค (เรียงตามที่จะกดวน)\n"
                              "ทดสอบจริงบนเกม: เกมเล็งโดนมอน 25 จาก 26 ครั้ง (96%) โดยบอทไม่ต้องเล็งเม้าส์เลย",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(0, 4))

        # เรียนรูปมอนของแมพนี้เอง แล้วใช้เทียบภาพช่วยเล็ง (แนวเป้าหมายของ fARMER แต่อัตโนมัติ)
        r_learn = ctk.CTkFrame(box)
        self.learn_mon = ctk.CTkSwitch(
            r_learn, text="🧠 เรียนรูปมอนเองระหว่างฟาร์ม (ทดลอง — ช่วยตอนมอนยืนนิ่ง)",
            font=ctk.CTkFont(size=14, weight="bold"), command=self._save_config)
        self.learn_mon.pack(side="left", padx=(12, 4), pady=6)
        self.learn_mon_label = ctk.CTkLabel(r_learn, text="ยังไม่มีรูป", text_color="#888888")
        self.learn_mon_label.pack(side="left", padx=8)
        ctk.CTkButton(r_learn, text="🗑 ล้างรูป", width=84, fg_color="#444444",
                      hover_color="#555555",
                      command=self._clear_learned_monsters).pack(side="right", padx=(4, 8))
        ctk.CTkButton(r_learn, text="🖼 ดูรูปมอน", width=100, fg_color="#444444",
                      hover_color="#555555",
                      command=self._show_monster_gallery).pack(side="right", padx=4)
        r4 = ctk.CTkFrame(box)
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

        ctk.CTkLabel(box, text="กด 👁 ทดสอบการมองเห็น ดูภาพสดว่าบอทจับจุดมอน/จุดวาร์ปติดไหม (ยังไม่กดปุ่มลงเกม)\n"
                              "เล็งตัว = เดินหามอน+เม้าส์ชี้ตาม แล้วกดสกิล (ไม่คลิก) | AOE = ถึงระยะแล้วกดสกิลเลย\n"
                              "ระบบจูนเล็งให้เองตอนเริ่มฟาร์ม และจูนต่อเนื่องระหว่างเดิน — หมุนกล้องก็ปรับตามอัตโนมัติ",
                     text_color="#888888", justify="left").pack(anchor="w", padx=12, pady=(4, 0))

        self.aim_status = ctk.CTkLabel(box, text="ตั้งกรอบแผนที่ + ปุ่มโจมตี แล้วกดเริ่ม", text_color=ORANGE, anchor="w")
        self.aim_status.pack(anchor="w", padx=12, pady=(6, 0))

        self.aim_btn = ctk.CTkButton(
            box, text="▶  เริ่มบอท", height=52,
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

    def _pad_skill_names(self):
        """แปลงข้อความปุ่มสกิลจอยที่ผู้ใช้กรอก -> ชื่อปุ่ม XInput ที่ใช้ได้จริง"""
        thai = {t: n for t, n in PadController.BUTTONS}
        out = []
        for raw in self.pad_keys.get().split(","):
            k = raw.strip()
            if not k:
                continue
            if k in thai:
                out.append(thai[k])
            elif k.upper() in [n for _t, n in PadController.BUTTONS]:
                out.append(k.upper())
            elif k.upper() in ("RB", "LB", "A", "B", "X", "Y"):
                out.append({"RB": "RIGHT_SHOULDER", "LB": "LEFT_SHOULDER"}.get(
                    k.upper(), k.upper()))
        return out or ["RIGHT_SHOULDER"]

    def _tune_pad_clicked(self):
        """ปุ่มจูนทิศสติ๊ก — ต้องยืนที่โล่ง ไม่มีมอน/กำแพงขวาง ผลถึงจะแม่น"""
        if self.aim_running.is_set():
            self._set_aim_status("⚠️ หยุดฟาร์มก่อน แล้วค่อยจูนทิศสติ๊ก", ORANGE)
            return
        if not self._pad.start():
            self._set_aim_status(f"⚠️ เปิดจอยเสมือนไม่ได้: {self._pad.err}", RED)
            return
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        if wins:
            focus_window(wins[0][0])
        self._set_aim_status("🎯 กำลังจูนทิศสติ๊ก — ยืนที่โล่งๆ อย่าให้ติดกำแพง/มอนรุม...",
                             ORANGE)
        threading.Thread(target=self._tune_pad_walk, daemon=True).start()

    def _tune_pad_walk(self):
        """จูนทิศสติ๊ก: เดินขวา/ลง แล้ววัดจากแผนที่ว่าตัวเลื่อนไปทางไหน

        ทิศสติ๊กอิงมุมกล้อง ไม่ตรงกับค่าจูนของ WASD (วัดจริงเพี้ยน 38-71°)
        จูนไม่สำเร็จ (ติดกำแพง/เกมไม่รับจอย) = เดินแบบ 8 ทิศเหมือน WASD ไปก่อน"""
        try:
            region = list(self.aim_region)

            def pdot():
                return find_player_dot(mask_ui_icons(grab_bgr(region)))
            cal = self._pad.tune_walk_by_map(lambda: grab_bgr(region))
        except Exception:
            cal = None
        if cal:
            self._pad_cal = cal
            self._set_aim_status("🎮 จูนทิศสติ๊กเรียบร้อย — เดินเข้าหามอนตรงทุกองศาแล้ว", GREEN)
            self._push_mini_log("🎮 จูนทิศสติ๊กสำเร็จ")
        else:
            self._set_aim_status("🎮 จูนทิศสติ๊กไม่สำเร็จ (ติดกำแพง?) — เดินแบบ 8 ทิศไปก่อน",
                                 ORANGE)

    def _test_pad(self):
        """ปุ่มทดสอบจอยเสมือน — เปิดจอย เดินขวาแวบนึง แล้วกดปุ่มสกิลตัวแรก"""
        def work():
            if not self._pad.start(on_log=lambda m: self._set_aim_status(m, ORANGE)):
                self._set_aim_status(f"⚠️ เปิดจอยเสมือนไม่ได้: {self._pad.err}", RED)
                return
            wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
            if wins:
                focus_window(wins[0][0])
                time.sleep(0.5)
            self._set_aim_status("🎮 ทดสอบจอย: เดินขวา 1 วิ แล้วกดสกิลปุ่มแรก...", ORANGE)
            self._pad.move(1, 0)
            time.sleep(1.0)
            self._pad.move(0, 0)
            keys = self._pad_skill_names()
            self._pad.press(keys[0])
            self._set_aim_status(
                f"✅ จอยเสมือนทำงาน — ตัวละครควรขยับ + กดสกิลปุ่ม {keys[0]} ไปแล้ว "
                f"(ถ้าไม่ขยับ: ในเกมต้องตั้งตัวควบคุมเป็นจอย)", GREEN)
        threading.Thread(target=work, daemon=True).start()

    def _clear_learned_monsters(self):
        """ล้างคลังรูปมอนที่เรียนไว้ (เช่น ย้ายแมพแล้วอยากให้เริ่มเรียนใหม่ทันที)"""
        self._mon_learner.clear()
        self._refresh_learn_mon_label()

    def _show_monster_gallery(self):
        """หน้าต่างดูรูปมอนที่มีอยู่ทั้งหมด — เช็คได้ว่าบอทเก็บอะไรไว้ ลบตัวที่ผิดได้

        รูปที่บอทเรียนเองอยู่ในหน่วยความจำ (ไม่ได้ค้างในไฟล์) — หน้านี้คือทางเดียว
        ที่จะเห็นว่ามันเรียนอะไรมา เจอรูปที่ไม่ใช่มอน (พื้น/เอฟเฟกต์/สัตว์เลี้ยง) ก็ลบทิ้งได้เลย"""
        from PIL import Image
        items = list(self._mon_learner.items)
        win = ctk.CTkToplevel(self)
        win.title("รูปมอนที่บอทมีอยู่")
        win.attributes("-topmost", True)
        win.geometry("560x520")
        head = ctk.CTkLabel(
            win, wraplength=520, justify="left",
            text=(f"มีรูปมอน {len(items)} แบบ — 👤 = คุณเก็บเอง (กด {self._hk('grabmon')}), "
                  "🤖 = บอทเรียนเองตอนตีมอน\n"
                  "'เจอซ้ำ' คือจำนวนครั้งที่รูปนี้ถูกใช้หาตัวมอนได้จริง — ยิ่งมากยิ่งเป็นรูปที่ดี\n"
                  "เจอรูปที่ไม่ใช่มอน (พื้น/เอฟเฟกต์/สัตว์เลี้ยง) กด 🗑 ลบได้เลย"))
        head.pack(padx=10, pady=(10, 6))
        if not items:
            ctk.CTkLabel(win, text="ยังไม่มีรูป — เปิดสวิตช์ 🧠 แล้วฟาร์มสักพัก\n"
                                   f"หรือชี้เม้าส์ที่ตัวมอนแล้วกด {self._hk('grabmon')} เก็บเอง",
                         text_color="#888888").pack(pady=30)
        fr = ctk.CTkScrollableFrame(win, width=520, height=380)
        fr.pack(fill="both", expand=True, padx=10, pady=4)
        self._gallery_imgs = []   # กันภาพโดนเก็บกวาดหาย
        for idx, it in enumerate(items):
            row = ctk.CTkFrame(fr)
            row.pack(fill="x", pady=3)
            pil = Image.fromarray(it["img"][:, :, ::-1])
            side = max(48, min(96, int(pil.height * 1.0)))
            cimg = ctk.CTkImage(light_image=pil, dark_image=pil,
                                size=(int(pil.width * side / max(1, pil.height)), side))
            self._gallery_imgs.append(cimg)
            ctk.CTkLabel(row, image=cimg, text="").pack(side="left", padx=8, pady=6)
            tag = "👤 คุณเก็บเอง" if it.get("manual") else "🤖 บอทเรียนเอง"
            age = max(0, int(time.time() - it["born"]))
            ctk.CTkLabel(row, justify="left", text=f"{tag}\nเจอซ้ำ {it['hits']} ครั้ง\n"
                                                   f"เก็บมา {age // 60} นาที {age % 60} วิ"
                         ).pack(side="left", padx=8)
            ctk.CTkButton(row, text="🗑 ลบ", width=64, fg_color="#8a3b34",
                          hover_color="#6f2f29",
                          command=lambda i=it, r=row: self._del_learned_monster(i, r)
                          ).pack(side="right", padx=10)
        btm = ctk.CTkFrame(win, fg_color="transparent")
        btm.pack(fill="x", padx=10, pady=(0, 10))
        ctk.CTkButton(btm, text="📂 เปิดโฟลเดอร์รูป (auto_monsters)", fg_color="#444444",
                      hover_color="#555555", command=self._open_monster_dir).pack(side="left")
        ctk.CTkButton(btm, text="ปิด", width=80, fg_color="#444444", hover_color="#555555",
                      command=win.destroy).pack(side="right")

    def _del_learned_monster(self, item, row):
        """ลบรูปนี้ออกจากคลัง (ใช้ตอนเห็นว่าบอทเก็บรูปผิดมา)"""
        self._mon_learner.items = [i for i in self._mon_learner.items if i is not item]
        row.destroy()
        self._refresh_learn_mon_label()

    def _open_monster_dir(self):
        """เปิดโฟลเดอร์ที่เก็บไฟล์รูปมอนด้วย File Explorer"""
        try:
            os.makedirs(AUTO_MON_DIR, exist_ok=True)
            os.startfile(AUTO_MON_DIR)
        except Exception as e:
            self._set_aim_status(f"⚠️ เปิดโฟลเดอร์ไม่ได้: {e}", RED)

    def _grab_monster_now(self):
        """ปุ่มลัด 'เก็บรูปมอน': ครอปภาพตรงจุดที่เม้าส์ชี้อยู่ เก็บเข้าคลังทันที

        ใช้ระหว่างฟาร์มได้เลย — เห็นบอทเล็งโดนตัวมอนพอดีก็กด (เม้าส์คือจุดเล็ง)
        หรือหยุดบอทแล้วเลื่อนเม้าส์ไปชี้มอนเองก็ได้ รูปที่เก็บด้วยมือ = ผู้ใช้ยืนยันเอง
        ระบบจะไม่คัดทิ้งอัตโนมัติ (ต่างจากรูปที่บอทเรียนเองซึ่งต้องพิสูจน์ตัวเอง)"""
        try:
            mx, my = self.mouse_ctl.position
            half = max(30, int(scale_len(60)))
            sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
            x1, y1 = max(0, mx - half), max(0, my - half)
            x2, y2 = min(sw, mx + half), min(sh, my + half)
            frame = grab_bgr((x1, y1, x2, y2))
            ok = self._mon_learner.learn(frame, (x1, y1), (mx, my),
                                         half=half, save=True, manual=True)
        except Exception as e:
            self._set_aim_status(f"⚠️ เก็บรูปมอนไม่ได้: {str(e) or type(e).__name__}", RED)
            return
        n = self._mon_learner.size()
        if ok:
            self._set_aim_status(f"🧠 เก็บรูปมอนแล้ว (มีทั้งหมด {n} แบบ) — "
                                 f"บันทึกไว้ที่โฟลเดอร์ auto_monsters", GREEN)
            self._push_mini_log(f"🧠 เก็บรูปมอน (+1 รวม {n})")
        else:
            self._set_aim_status(f"🧠 รูปนี้มีอยู่แล้ว/ใช้ไม่ได้ (คลังมี {n} แบบ) — "
                                 f"ลองชี้กลางตัวมอนแล้วกดใหม่", ORANGE)
        self._refresh_learn_mon_label()

    def _refresh_learn_mon_label(self):
        n = self._mon_learner.size()
        man = sum(1 for it in self._mon_learner.items if it.get("manual"))
        hk = self._hk("grabmon")
        if n:
            self.learn_mon_label.configure(
                text=f"🧠 มีรูปมอน {n} แบบ" + (f" (คุณเก็บเอง {man})" if man else ""),
                text_color=GREEN)
        else:
            self.learn_mon_label.configure(
                text=f"ยังไม่มีรูป — ชี้เม้าส์ที่มอนแล้วกด {hk} เก็บเองได้",
                text_color="#888888")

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

    def map_icon_to_region(self):
        """ค่าข้างบนย่อ/ขยายตามจอเครื่องนี้ — แผนที่ย่อในเกมเล็กลงตามความสูงจอ
        (จอ 1080p แผนที่เหลือ ~240px ไม่ใช่ 320px) ถ้าไม่ย่อกรอบจะกินฉากรอบแผนที่เข้ามา"""
        s = ui_scale()
        return tuple(max(8, int(round(v * s))) for v in self.MAP_ICON_TO_REGION)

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

    def _relocate_map_region(self, commit=True):
        """หากรอบแผนที่ใหม่ให้อัตโนมัติเมื่อกรอบเดิมมองไม่เห็นแผนที่ (หน้าต่างเกม/จอขยับ)

        แผนที่ในเกมย้ายตำแหน่งบนจอได้ (ผู้ใช้ย้ายหน้าต่าง/เปลี่ยนความละเอียด) ทำให้
        กรอบใน config ล้าสมัย โหมดฟาร์ม/เล็งจึงมองไม่เห็นแผนที่แล้วหยุดทำงาน — ฟังก์ชันนี้
        สแกนหาไอคอนปุ่มแผนที่ใหม่แล้วขยับกรอบให้ตรง คืน True ถ้าหาเจอและปรับแล้ว
        เรียกได้จากเธรด loop (ไม่แตะ UI นอกจากผ่าน after)

        commit=False = แค่ตรวจว่าหาแผนที่เจอไหม ไม่ย้ายกรอบ/ไม่ล้างจุดยึด/ไม่เซฟ config
        (ใช้ตอนอยากรู้แค่ว่า 'อยู่ในเกมไหม' — กันย้ายกรอบมั่วจากจอโหลด/ป๊อปอัพ)"""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        try:
            full = grab_bgr((0, 0, sw, sh))
        except Exception:
            return False
        half = full.shape[1] // 2
        hit = find_map_icon(full[:, half:])
        if hit is None:
            return False
        ox, oy, w, h = self.map_icon_to_region()
        x1 = max(0, min(int(hit[0] + half) - ox, sw - w))
        y1 = max(0, min(int(hit[1]) - oy, sh - h))
        new_region = [x1, y1, x1 + w, y1 + h]
        # ยืนยันว่ากรอบใหม่เห็นแผนที่จริงก่อนค่อยใช้ (กันย้ายไปทับ UI สีคล้ายผิดตัว)
        if not minimap_visible(grab_bgr(new_region)):
            return False
        if not commit:
            return True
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
            r = int(scale_len(340))   # กล่องรอบกลางจอที่ตัวละคร/เป้าเล็งมักอยู่ (ย่อตามจอ)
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
        ox, oy, w, h = self.map_icon_to_region()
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
            self._pad.stop()   # คืนจอยเสมือน (ปล่อยสติ๊ก/ปุ่มค้างให้หมด)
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
                   "pad_mode": bool(self.pad_mode.get()),
                   "pad_keys": self._pad_skill_names(),
                   "aoe_group": bool(self.aoe_group.get()),
                   "avoid_boss": bool(self.avoid_boss.get()),
                   "cam_search": bool(self.cam_search.get()),
                   "learn_mon": bool(self.learn_mon.get()),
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
            if cfg["pad_mode"]:
                # โหมดจอย: เปิดจอยเสมือนก่อนเริ่ม เปิดไม่ได้ = กลับไปใช้ระบบเดิมให้อัตโนมัติ
                if self._pad.start(on_log=lambda m: self.after(
                        0, lambda: self.aim_status.configure(text=m, text_color=ORANGE))):
                    self.aim_status.configure(
                        text="🎮 โหมดจอย — เดินด้วยสติ๊ก หันหามอนแล้วกดสกิล (เกมเล็งให้เอง)",
                        text_color=GREEN)
                else:
                    cfg["pad_mode"] = False
                    self.aim_status.configure(
                        text=f"⚠️ เปิดจอยเสมือนไม่ได้ ({self._pad.err}) — ใช้ระบบเล็งเม้าส์แทน",
                        text_color=ORANGE)
            if cfg["aim_mode"] and not cfg["cal"] and not cfg["pad_mode"]:
                self.aim_status.configure(
                    text="💡 ยังไม่จูนเล็ง — ใช้ค่าประมาณไปก่อน กด 🔧 จูนเล็งอัตโนมัติ จะแม่นขึ้นมาก",
                    text_color=ORANGE)
            self._pet_tracker = PetTracker()   # เริ่มจับตาสัตว์เลี้ยงใหม่ทุกรอบฟาร์ม
            self._unstick_if_idle("เริ่มบอท")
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

    @staticmethod
    def _mini_log_line(text, limit=64):
        """ย่อ log ให้พอดีบรรทัดเดียวของแถบย่อ (ยาวเกินจะดันกรอบจนเป็นติ่งที่ขอบล่าง)"""
        t = " ".join(str(text).split())
        return t if len(t) <= limit else t[:limit - 1] + "…"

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
                one = self._mini_log_line(line)
                self.after(0, lambda t=one: self.mini_log.configure(text=t))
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
            k = 8.0 * ui_scale()   # ค่าประมาณวัดจากจอ 1440p — จอเล็กระยะบนจอสั้นลงตาม
            px = center[0] + ax * k
            py = center[1] + ay * k
        # ตำแหน่งที่ฉายได้คือ 'เท้า' ของมอนบนพื้น — เล็งสูงขึ้นนิดให้ชี้กลางลำตัว
        return px, py - scale_len(30)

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
            return self._read_hpbar(hpbar_reg) > scale_len(80)

        if hit(bx, by):
            return True   # ฉายตรงเลย — cal ดี ไม่ต้องกวาด
        # กวาดเป็นวงขยายจากจุดที่ฉาย (เจอตัวใกล้จุดฉายสุดก่อน = น่าจะเป้าที่ตั้งใจ)
        # จำกัดจำนวนจุด กันช้าเกิน — พอ cal เข้าที่แล้วรอบหน้าจะไม่ต้องกวาดอีก
        step_r = max(20, int(scale_len(55)))   # รัศมี/ระยะกวาด ย่อตามจอ
        r = step_r
        r_max = scale_len(640)
        while r <= r_max and checked[0] < 140:
            steps = max(6, int(2 * _m.pi * r / max(20, scale_len(60))))
            for i in range(steps):
                if not self.aim_running.is_set():
                    return False
                a = 2 * _m.pi * i / steps
                sx, sy = bx + r * _m.cos(a), by + r * _m.sin(a)
                if hit(sx, sy):
                    # ค่อยๆ จูน cal: อยากให้ฉาย offset นี้ไปตรงตำแหน่งที่เจอ
                    self._learn_aim(cfg, ax, ay, sx - center[0],
                                    sy - center[1] + scale_len(30))
                    return True
            r += step_r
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
        if self.relog_active.is_set():
            return   # กำลังออก-เข้าเกม — ห้ามคลิกขวาลากเม้าส์แทรกหน้าเมนู
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        try:
            pydirectinput.moveTo(sw // 2, sh // 2)
            self._sleep_unless_stopped(self.aim_running, 0.05)
            pydirectinput.mouseDown(button="right")
            self._sleep_unless_stopped(self.aim_running, 0.06)
            n = max(1, max(abs(dx), abs(dy)) // 30)   # ลากเป็นก้าวย่อยให้หมุนลื่น
            for _ in range(n):
                if not self.aim_running.is_set() or self.relog_active.is_set():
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
            self._press_token(k)   # รับทั้งปุ่มคีย์บอร์ด, คลิกเมาส์ และปุ่มจอย (pad:RB)
        except Exception:
            pass

    def _farm_attack(self, cfg):
        """โจมตีมอนที่อยู่ตรงหน้า: กดปุ่ม/คลิกที่ตั้งไว้วนๆ ตามเวลาที่กำหนด
        แบบเล็งตัว = ล็อคเป้าแล้วเม้าส์เล็งตามมอนต่อเนื่อง | แบบ AOE = กดเฉยๆ
        โหมดจอย = หันหน้าหามอนด้วยสติ๊กขวา แล้วกดสกิล ให้เกมเล็งเป้าให้เอง"""
        if cfg.get("pad_mode") and self._pad.pad is not None:
            self._farm_attack_pad(cfg)
            return
        if cfg["aim_mode"]:
            self._farm_attack_aimed(cfg)
            return
        deadline = time.time() + cfg["atk_secs"]
        keys = cfg["keys"]
        i = 0
        # เช็ค relog_active ด้วย — ตายกลางตีแล้วเธรดเกิดใหม่เริ่มล็อกอิน ห้ามกดปุ่มแทรก
        while (self.aim_running.is_set() and not self.relog_active.is_set()
                and time.time() < deadline):
            self._press_attack_key(keys[i % len(keys)])
            i += 1
            # เว้นจังหวะแบบสุ่มเล็กน้อย — จังหวะเป๊ะเกินไปมักชนรอบรับคำสั่งของเกมเอง
            self._sleep_unless_stopped(self.aim_running, 0.22 + random.random() * 0.1)

    def _farm_attack_pad(self, cfg):
        """โหมดจอย: หันหน้าหามอนด้วยสติ๊กขวาแล้วกดสกิลวนไป — เกมเล็งเป้าให้เอง

        ไม่ต้องคำนวณจุดเล็งบนจอ ไม่ต้องจูนเมทริกซ์ ไม่แย่งเม้าส์กับผู้ใช้
        (วัดจริง 2026-07-28: หัน+กด = โดนมอน 96%, ไม่หันก่อน = 20%)"""
        region = cfg["region"]
        deadline = time.time() + cfg["atk_secs"]
        keys = cfg.get("pad_keys") or ["RIGHT_SHOULDER"]
        i = 0
        while (self.aim_running.is_set() and not self.relog_active.is_set()
                and time.time() < deadline):
            try:
                frame = mask_ui_icons(grab_bgr(region))
                me = find_player_dot(frame)
                dots = find_red_dots(frame, sensitivity=cfg["sens"], center_ignore=0)
                dots = self._pet_tracker.filter(
                    [d for d in dots if abs(d[0] - me[0]) > 9 or abs(d[1] - me[1]) > 9])
            except Exception:
                dots, me = [], None
            if not dots or me is None:
                return   # ไม่เหลือมอนแถวนี้ — กลับไปหาตัวใหม่
            tgt = min(dots, key=lambda p: (p[0] - me[0]) ** 2 + (p[1] - me[1]) ** 2)
            dx, dy = tgt[0] - me[0], tgt[1] - me[1]
            self._pad.face(dx, dy)     # หันหน้าไปทางมอน (ตัวช่วยให้ auto-aim ล็อกถูกตัว)
            self._pad.press(keys[i % len(keys)])
            i += 1
            self._sleep_unless_stopped(self.aim_running, 0.35 + random.random() * 0.1)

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
            if peaks[kind] >= scale_len(40):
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
        while (self.aim_running.is_set() and not self.relog_active.is_set()
                and time.time() - t0 < 8):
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

    def aim_refine_r(self):
        """AIM_REFINE_R ย่อตามจอ — 340px บนจอสูง 768 คือ 44% ของจอ (ดูดฉาก/UI เข้ามา)"""
        return max(60, int(scale_len(self.AIM_REFINE_R)))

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
        ms = map_scale(rw)               # ระยะบนแผนที่ย่อ ย่อตามขนาดแผนที่จริงของจอนี้
        self_px = 9 * ms                 # รัศมีจุดตัวเรา (ตัดออกจากรายชื่อมอน)
        search_px = max(8, int(self.AIM_SEARCH * ms))   # หน้าต่างเกาะเป้าเดิม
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
        # เรียนรูปมอนเอง: เช็คหลอดเลือดมอนเป็นระยะ หลอดขึ้น = ชี้โดนตัวมอนจริง
        # จังหวะนั้นเก็บภาพรอบเม้าส์ไว้เป็นต้นแบบ (ดู MonsterLearner)
        learn_on = cfg.get("learn_mon", False)
        hpbar_reg = target_hpbar_region(self.winfo_screenwidth(), self.winfo_screenheight())
        hp_on = scale_len(80)
        learn_next = 0.0
        last_hit = None       # จุดที่ตรวจเจอตัวมอนรอบก่อน (ไว้ดูว่าอยู่นิ่งจริงไหม)
        stable_n = 0
        hp_ok_t = -9.0        # เวลาล่าสุดที่ 'หลอดเลือดมอนขึ้น' = กำลังตีมอนตัวจริงอยู่
        hp_next = 0.0
        # เช็ค relog_active ด้วย — ลูปนี้เขียนตำแหน่งเม้าส์ ~20 ครั้ง/วิ ถ้าไม่หยุด
        # จะแย่งเม้าส์กับ _login_click ตอนเธรดเกิดใหม่เริ่มออกจากระบบ ทำคลิกหลุดเป้า
        while (self.aim_running.is_set() and not self.relog_active.is_set()
                and time.time() < deadline):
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
                    if abs(x + off[0] - cx) > self_px or abs(y + off[1] - cy) > self_px]
            # ตัดสัตว์เลี้ยงตามตำแหน่งที่จับตาไว้ (ภาพนี้เป็นแค่ส่วนเล็กๆ ไม่พออัปเดตสถานะ)
            dots = self._pet_tracker.filter(dots)
            now = time.time()
            pick = pick_target(dots, tgt, cx, cy, cfg["reach"], search_px)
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
                R = self.aim_refine_r()
                gx = max(0, min(sw - 2 * R, ((int(px) >> 5) << 5) - R))
                gy = max(0, min(sh - 2 * R, ((int(py) >> 5) << 5) - R))
                org = (gx, gy)
                if t0 - ref_t >= 0.12:
                    hit = None
                    from_learned = False
                    try:
                        curf = grab_bgr((gx, gy, gx + 2 * R, gy + 2 * R))
                        # จุดห้ามเล็ง/ห้ามเรียน: ตัวเรา (กลางจอ) + 'สัตว์เลี้ยงเก็บของ'
                        # สัตว์เลี้ยงกลิ้งไปมาตลอด = ก้อนที่ขยับเด่นสุด ถ้าไม่กันไว้บอทจะ
                        # เล็ง/เรียนรูปสัตว์เลี้ยงตัวเองแทนมอน (เจอจริงจากผู้ใช้ 2026-07-27)
                        avoid_pts = [center]
                        pet = self._pet_tracker.pet
                        if pet:
                            avoid_pts.append(self._aim_screen_point(
                                cfg, center, pet[0] - cx, pet[1] - cy))
                        mbox = None
                        if ref_org == org and ref_frame is not None and t0 - ref_t <= 0.8:
                            # 1) จับ 'ก้อนที่ขยับ' — วิธีหลัก (มอนมีอนิเมชันตลอด ฉากนิ่ง)
                            mv = find_moving_box(ref_frame, curf, org, (px, py),
                                                 avoid=avoid_pts)
                            if mv:
                                hit, mbox = (mv[0], mv[1]), mv[2:]
                        if hit is None:
                            # 2) ไม่เจอก้อนขยับ (มอนยืนนิ่ง/เฟรมกระตุก) — ใช้รูปมอนที่เรียนไว้
                            #    เป็นตัวช่วยรอง เกณฑ์เข้มและต้องใกล้จุดที่ฉายจากแผนที่
                            m = self._mon_learner.find(curf, org, (px, py), R * 0.6)
                            if m is not None and m[2] >= 0.75:
                                hit, from_learned = (m[0], m[1]), True
                        # เรียนรูปมอน: ครอปรอบ 'จุดที่ตรวจเจอตัวมอน' (ไม่ใช่รอบเม้าส์ ซึ่งชี้
                        # พื้นใต้ตัวมอน) เฉพาะช่วงที่ 'กำลังตีมอนอยู่จริง' — ดูจากหลอดเลือด
                        # มอนที่เพิ่งขึ้นภายใน 1 วิ (เช็คแยกรอบ ไม่ต้องบังเอิญตรงเฟรมเดียวกัน)
                        if hit is not None and not from_learned:
                            if last_hit and ((hit[0] - last_hit[0]) ** 2
                                             + (hit[1] - last_hit[1]) ** 2) < (R * 0.35) ** 2:
                                stable_n += 1
                            else:
                                stable_n = 0
                            last_hit = hit
                            if (learn_on and stable_n >= 1 and t0 >= learn_next
                                    and t0 - hp_ok_t < 1.0
                                    and minimap_visible(grab_bgr(region))):
                                # ต้องเห็นแผนที่ย่อด้วย = อยู่หน้าเกมจริง ไม่ใช่หน้าร้าน/
                                # เมนูบังจอ (เจอจริงตอนทดสอบ: เรียนภาพไอเทมในร้านมาแทนมอน)
                                learn_next = t0 + 0.5
                                if self._mon_learner.learn(curf, org, hit, box=mbox, save=True):
                                    stable_n = 0
                        ref_frame, ref_org, ref_t = curf, org, t0
                    except Exception:
                        curf = None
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
                mx_, my_ = int(round(sm[0])), int(round(sm[1]))
                self.mouse_ctl.position = (mx_, my_)
                # กดสกิลตามรอบของมัน — เม้าส์ชี้เป้าค้างอยู่แล้ว ไม่ต้องรอเล็งใหม่
                if now >= next_press:
                    self._press_attack_key(keys[i % len(keys)])
                    i += 1
                    next_press = now + 0.22 + random.random() * 0.1
                # อ่านหลอดเลือดมอนเป็นระยะ — ใช้เป็น 'ครู' ยืนยันว่ากำลังตีมอนตัวจริง
                if learn_on and now >= hp_next:
                    hp_next = now + 0.25
                    try:
                        if self._read_hpbar(hpbar_reg) > hp_on:
                            hp_ok_t = now
                    except Exception:
                        pass
            elapsed = time.time() - t0
            self._sleep_unless_stopped(self.aim_running,
                                       max(0.01, self.AIM_HZ - elapsed))

    def _farm_loop(self, cfg):
        region = cfg["region"]
        rw, rh = region[2] - region[0], region[3] - region[1]
        # ระยะบน "พิกัดแผนที่ย่อ" ทุกค่าวัดจากแผนที่กว้าง 320px (จอ 2560x1440) —
        # จอเล็กแผนที่เล็กตาม เดินเท่ากันแต่จุดบนแผนที่เลื่อนน้อย px ลง ถ้าไม่ย่อเกณฑ์
        # บอทจะเข้าใจว่า "ติดกำแพง" ตลอดและระยะตี/หลบกว้างเกินจริง
        ms = map_scale(rw)
        stuck_px = 2 * ms         # ขยับน้อยกว่านี้ใน 1 ช่วง = ติดกำแพง
        self_px = 9 * ms          # รัศมีจุดตัวเราบนแผนที่ (ตัดออกจากรายชื่อมอน)
        near_px2 = (12 * ms) ** 2   # ระยะถือว่า "มอนตัวเดิม" (blacklist)
        center = window_center(cfg["hwnd"]) if cfg["hwnd"] else None
        if center is None:
            center = (self.winfo_screenwidth() // 2, self.winfo_screenheight() // 2)
        held = []

        # โหมดจอย: เดินด้วยสติ๊กอนาล็อกแทน WASD — ได้ทุกองศา (WASD ได้แค่ 8 ทิศ)
        # เดินตรงเข้าหามอนกว่า ไม่ต้องเดินซิกแซ็กเข้าหาเป้าที่อยู่เฉียงๆ
        pad_on = bool(cfg.get("pad_mode")) and self._pad.pad is not None
        pad_vec = [None]   # ทิศละเอียด (ตั้งไว้ก่อนเรียก hold_keys ในจุดที่รู้ทิศจริง)

        def keys_to_vec(keys):
            """แปลงปุ่ม WASD -> เวกเตอร์ทิศ (พิกัดแบบแผนที่: y ชี้ลง)"""
            vx = (1.0 if "d" in keys else 0.0) - (1.0 if "a" in keys else 0.0)
            vy = (1.0 if "s" in keys else 0.0) - (1.0 if "w" in keys else 0.0)
            return vx, vy

        def map_to_pad_vec(dx, dy):
            """ทิศบนแผนที่ -> ทิศสติ๊ก โดยใช้ค่าจูนตัวเดียวกับที่ใช้เลือกปุ่ม WASD

            cal เก็บ 'ตัวละครเลื่อนบนแผนที่ไปทางไหนเมื่อกดปุ่ม d / ปุ่ม s' —
            สติ๊กแกนขวา = ปุ่ม d, สติ๊กแกนลง = ปุ่ม s จึงหาแรงดันสติ๊กแต่ละแกนได้ด้วย
            การฉายทิศเป้าลงบนสองแกนนั้น (แผนที่หมุนกี่องศาก็เดินถูกทิศ) — ต่างจาก
            WASD ตรงที่ได้ค่าต่อเนื่อง เดินเฉียงกี่องศาก็ได้ ไม่ต้องปัดเป็น 8 ทิศ"""
            pc_ = self._pad_cal
            if pc_:
                return PadController.vec_from_cal(pc_, dx, dy)
            # ยังไม่ได้จูนสติ๊ก — ใช้ทิศจากระบบ WASD ไปก่อน (8 ทิศ แต่ถูกทิศแน่นอน)
            return keys_to_vec(dirs_to_keys(farm_direction(dx, dy, 3.0),
                                            cfg["swap_lr"], cfg["swap_ud"]))

        def release():
            if pad_on:
                self._pad.move(0, 0)   # ปล่อยสติ๊ก = หยุดเดิน
            for k in held:
                try:
                    pydirectinput.keyUp(k)
                except Exception:
                    pass
            held.clear()

        _DIR_VEC = {"up": (0.0, -1.0), "down": (0.0, 1.0),
                    "left": (-1.0, 0.0), "right": (1.0, 0.0)}

        def want_keys(dirs, dx=None, dy=None):
            """ทิศที่จะไป -> ปุ่ม WASD ที่ต้องกด และตั้งเวกเตอร์สติ๊กไว้ให้โหมดจอย

            โหมดจอยต้องได้ทิศเป็นเวกเตอร์จริง (เดินได้ทุกองศา) ไม่ใช่ 8 ทิศของ WASD —
            ก่อนหน้านี้มีแค่ตอนเดินเข้าหามอนที่ตั้งเวกเตอร์ให้ ส่วนลาดตระเวน/กลับจุดยืน/
            หนีบอส ยังคำนวณแบบ WASD ล้วน ซึ่งในโหมดจอยไม่มีค่าจูน WASD ให้ใช้ =
            เดินผิดทิศ (audit เจอ 2026-07-29)"""
            if pad_on:
                if dx is None or dy is None:
                    vx = vy = 0.0
                    for d in dirs:
                        v = _DIR_VEC.get(d)
                        if v:
                            vx, vy = vx + v[0], vy + v[1]
                    dx, dy = vx, vy
                pad_vec[0] = map_to_pad_vec(dx, dy)
            if cfg["cal"]:
                return walk_keys_from_cal(cfg["cal"], dirs)
            return dirs_to_keys(dirs, cfg["swap_lr"], cfg["swap_ud"])

        def hold_keys(want):
            if pad_on:
                v = pad_vec[0] or keys_to_vec(want)
                pad_vec[0] = None
                self._pad.move(v[0], v[1])
                return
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
        blocked = None       # แผนที่พื้นที่เดินไม่ได้ (หิน/หน้าผา) อัปเดตทุก ~1 วิ
        blocked_next = 0.0
        roam_gray = None   # ภาพแผนที่ไว้จับติดกำแพงระหว่างลาดตระเวน
        roam_pc = None     # ตำแหน่งวงผู้เล่นคู่กับ roam_gray
        roam_t = 0.0
        death_next = 0.0   # เวลาถัดไปที่จะสแกนหาปุ่มเกิดใหม่ (ตรวจตายในโหมดฟาร์ม)
        death_times = []   # เวลาที่ตายล่าสุด — กันลูปตายซ้ำถี่ไม่จบ
        leash_home = None  # (เลิกใช้แล้ว — เก็บไว้กันโค้ดเก่าอ้างถึง)
        farm_home = HomeTracker(self._map_speed_val(), gate=self._move_cmd_active)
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
        # เกณฑ์ความกว้างหลอดเลือดมอน (px) — ย่อตามจอ ไม่งั้นบนจอเล็กหลอดเต็มยังไม่ถึงเกณฑ์
        hp_on = scale_len(80)    # กว้างกว่านี้ = เล็งโดนมอนจริง
        hp_off = scale_len(20)   # แคบกว่านี้ = หลอดหาย (มอนตาย)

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
                if not self.aim_running.is_set() or self.relog_active.is_set():
                    return
                if pad_on:   # โหมดจอย: สะบัดออกจากกำแพงด้วยสติ๊กเหมือนกัน
                    vx, vy = self.keys_to_vec((k,))
                    self._pad.move(vx, vy)
                    self._sleep_unless_stopped(self.aim_running, dur)
                    self._pad.move(0, 0)
                    continue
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
            # โหมดจอย: ต้องจูน "ทิศสติ๊ก" เอง ห้ามไปพึ่งค่าจูนของ WASD
            # (เกมที่ตั้ง input เป็นจอยจะไม่รับ WASD เลย จูนแบบเดิมจึงล้มเหลวเงียบๆ แล้ว
            #  ตกไปใช้ค่าเดา ทำให้บอทเดินผิดทิศ ติดกำแพงตลอด = ใช้งานจริงไม่ได้
            #  — audit เจอ 2026-07-29) ทิศสติ๊กอิงมุมกล้อง เพี้ยนจาก WASD ได้ 38-71°
            if pad_on and self._pad_cal is None and self.aim_running.is_set():
                self._set_aim_status("🎮 จูนทิศสติ๊กก่อนเริ่ม (เดินสั้นๆ 2 ครั้ง)...", ORANGE)
                try:
                    pcal = self._pad.tune_walk_by_map(lambda: grab_bgr(region))
                except Exception:
                    pcal = None
                if pcal:
                    self._pad_cal = pcal
                    self.after(0, self._save_config)
                    self._set_aim_status("🎮 จูนทิศสติ๊กเรียบร้อย — เดินตรงเข้าหามอนได้ทุกองศา",
                                         GREEN)
                else:
                    self._set_aim_status(
                        "⚠️ จูนทิศสติ๊กไม่สำเร็จ (ติดกำแพง/เกมไม่รับจอย?) — เดินแบบ 8 ทิศไปก่อน",
                        ORANGE)
            # ยังไม่เคยจูนทิศเดิน/เล็ง — จูนอัตโนมัติให้เลยก่อนเริ่ม (เดินสั้นๆ 4 ครั้ง)
            # โหมดจอยข้ามไป: จูนแบบนี้กด WASD ซึ่งเกมโหมดจอยไม่รับ เสียเวลาเปล่า
            if not cfg["cal"] and not pad_on and self.aim_running.is_set():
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
            errs = 0
            while self.aim_running.is_set():
              try:
                frame = grab_bgr(region)
                now = time.time()
                # อ่าน 'พื้นที่เดินไม่ได้' จากแผนที่ทุก ~1 วิ (หิน/หน้าผา/ขอบแมพ)
                # ใช้เลี่ยงตั้งแต่ก่อนชน แทนที่จะรอชนแล้วค่อยสะบัดออก
                if now >= blocked_next:
                    blocked_next = now + 1.0
                    try:
                        blocked = find_blocked_mask(frame)
                    except Exception:
                        blocked = None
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
                # อัปเดตสถิติทุก ~2 วิ + เก็บกวาดรูปมอนที่ไม่ได้ใช้แล้ว (เปลี่ยนแมพ)
                if now - stat_ui_t > 2:
                    stat_ui_t = now
                    mn = (now - farm_start) / 60
                    nmon = self._mon_learner.size()
                    self._mon_learner.prune()
                    self.after(0, lambda k=stat_kills, d=stat_deaths, m=mn, nm=nmon:
                               self.farm_stat_label.configure(
                                   text=f"📊 ฟาร์มมา {m:.0f} นาที | ตีมอน {k} ครั้ง | ตาย {d} ครั้ง"
                                        + (f" | 🧠 รูปมอน {nm}" if nm else "")))
                    self.after(0, self._refresh_learn_mon_label)
                if self.relog_active.is_set():
                    # กำลังออก-เข้าเกม (ตาย/หลุดเซิฟ) — ปล่อยปุ่มทั้งหมด หยุดฟาร์มรอกลับเข้าเกม
                    release()
                    prog_gray = None
                    idle_t = roam_dir = roam_gray = roam_pc = None
                    axis_key = axis_gray = axis_pc = None
                    while self.relog_active.is_set() and self.aim_running.is_set():
                        time.sleep(0.3)
                    # เกมอาจถูกเปิดหน้าต่างใหม่ระหว่างออก-เข้าเกม — hwnd เดิมใช้ไม่ได้แล้ว
                    wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
                    if wins:
                        cfg["hwnd"] = wins[0][0]
                    continue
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
                    death_next = now + 0.6
                    if find_respawn_button(grab_bgr((0, 0,
                            self.winfo_screenwidth(), self.winfo_screenheight())))                             and self._confirm_dead():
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
                # ตัดจุดแดงที่ทับไอคอนตัวเราเอง — find_red_dots เว้นแค่ "กลางกรอบ" แต่
                # หลายแมพตัวเราไม่ได้อยู่กลางกรอบ และไอคอนผู้เล่นมีแถบเลือดแดงติดมาด้วย
                # ผลคือบอทเห็นตัวเองเป็นมอนแล้วยืนตีที่ว่างไม่ไปไหน (เจอจากจอจริง 2026-07-29:
                # ยืนนิ่ง 13px/50วิ ขึ้นสถานะ 'กำลังตี' ตลอดทั้งที่ไม่มีมอนสักตัว)
                dots = [d for d in dots
                        if (d[0] - pc[0]) ** 2 + (d[1] - pc[1]) ** 2 > self_px ** 2]
                # ตัดจุดสัตว์เลี้ยงเก็บของที่วิ่งตามเราออก — ไม่ใช่มอน อย่าไปไล่ตีมัน
                dots = self._pet_tracker.update(dots, pc[0], pc[1], now)
                if blacklist:   # ข้ามมอนที่พิสูจน์แล้วว่าเดินไม่ถึง/ตีไม่เข้า (มีหมดอายุ)
                    blacklist[:] = [b for b in blacklist if b[2] > now]
                    dots = [d for d in dots
                            if all((d[0] - b[0]) ** 2 + (d[1] - b[1]) ** 2 > near_px2
                                   for b in blacklist)]
                # (ย้ายบล็อกฮีลมาไว้ตรงนี้ 2026-07-29: เดิมอยู่ก่อนการอ่านแผนที่ แต่ใช้
                # dots/pc ที่ยังไม่ถูกคำนวณ — พอเลือดต่ำถึงเกณฑ์หนีครั้งแรกจะ error
                # แล้ว except ก้อนใหญ่กินทั้งลูป = บอทหยุดทำงานทั้งระบบ)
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
                            fx, fy = pc[0] - mxc, pc[1] - myc   # หนีจากมอน
                            want = want_keys(farm_direction(fx, fy, 3.0), fx, fy)
                            hold_keys(want)
                            for r in cfg["heal_rows"]:   # กดฮีลไปพร้อมหนี
                                if pcts.get(r["bar"], 100) < r["pct"]:
                                    self._press_attack_key(r["key"])
                            self._set_aim_status(f"🏃 เลือด {hp_pct:.0f}% วิกฤต — ถอยหนีจากมอน+ฮีล", RED)
                            self._sleep_unless_stopped(self.aim_running, 0.15)
                            continue
                    if pcts.get("hp", 100) <= 1:
                        pass          # ตายแล้ว — ไม่ต้องกดยา ปล่อยให้ระบบเกิดใหม่ทำงาน
                    elif any(pcts.get(r["bar"], 100) < r["pct"] for r in cfg["heal_rows"]):
                        release()
                        self._heal_burst(cfg, heal_bars, heal_peaks)
                        prog_gray = None
                        idle_t = roam_dir = roam_gray = roam_pc = None
                        axis_key = axis_gray = axis_pc = None
                        continue
                # โหมดปักหลัก: ยืนจุดเริ่ม เดินหามอนแค่รอบๆ ในรัศมี แล้วกลับจุดเดิม
                # (ไม่ไล่มอนไกล/หลังกำแพง — แก้ปัญหาเดินติดขอบ)
                if cfg["leash_r"]:
                    # วัดระยะจากจุดเริ่มด้วยการสะสมการเลื่อนของแผนที่ทีละก้าว —
                    # เดิมเทียบตำแหน่งวงตัวเรา แต่แผนที่เกมนี้เลื่อนตามตัวเรา วงจึงอยู่กลาง
                    # เฟรมเสมอ ระยะเลยเป็น 0 ตลอด = ขอบเขตฟาร์มไม่เคยทำงานจริง
                    # (บั๊กเดียวกับที่เจอในระบบเฝ้าจุดยืน แก้ไปแล้วใน v1.42.0)
                    hdx, hdy = farm_home.update(frame)
                    hdist = farm_home.dist()
                    if True:
                        if hdist > tuner.leash_r:
                            # ห่างจุดเริ่มเกินรัศมี → เดินกลับจุดเริ่มก่อน (ไม่สนใจมอน)
                            want = want_keys(farm_direction(-hdx, -hdy, 3.0), -hdx, -hdy)
                            hold_keys(want)
                            self._set_aim_status(
                                f"↩️ ออกนอกกรอบฟาร์ม (ห่าง {hdist:.0f}/{tuner.leash_r:.0f}px)"
                                f" — เดินกลับเข้ากรอบ", ORANGE)
                            idle_t = roam_dir = roam_gray = roam_pc = None
                            self._sleep_unless_stopped(self.aim_running, 0.12)
                            continue
                        # เลือกตีเฉพาะมอนที่ยังอยู่ในกรอบ — จุดเริ่มอยู่ที่ (ตัวเรา - ระยะที่
                        # เดินออกมา) บนแผนที่ ตัวไหนไกลกว่ากรอบไม่ต้องไล่ (กันหลุดขอบเขต)
                        hx, hy = pc[0] - hdx, pc[1] - hdy
                        dots = [d for d in dots
                                if (d[0] - hx) ** 2 + (d[1] - hy) ** 2
                                <= tuner.leash_r ** 2]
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
                            want = want_keys(dirs, -bx, -by)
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
                        self._play_events(self._channel_macro,
                                          lambda: (self.aim_running.is_set()
                                                   and not self.relog_active.is_set()))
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
                    dirs = steer_around_blocked(dirs, blocked, pc, cfg["reach"])
                    want = want_keys(dirs)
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
                        if moved < stuck_px:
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
                    if hp_w > hp_on:
                        hp_seen = True
                    # จับคิลแม่นจากหลอด: เคยเห็นหลอด แล้วหาย = มอนตายจริง -> เปลี่ยนเป้าทันที
                    if hp_seen and hp_w < hp_off:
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
                    tag = "✅ เลือดมอนขึ้น (เล็งโดน)" if hp_w > hp_on else "(ยังไม่เห็นหลอด)"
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
                    want = want_keys(dirs)
                else:   # "walk"
                    dirs, tgt, dist = data
                    # เลี่ยงหิน/หน้าผาก่อนชน (ประเมินจากแผนที่ย่อ)
                    dirs = steer_around_blocked(dirs, blocked, pc, cfg["reach"])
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
                        if moved < stuck_px:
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
                    if cfg["aim_mode"] and not pad_on:
                        # เดินไปก็เอาเม้าส์ชี้มอนเป้าหมายตามไปด้วย — ถึงระยะแล้วกดสกิลได้ทันที
                        px, py = self._aim_screen_point(cfg, center,
                                                        tgt[0] - pc[0], tgt[1] - pc[1])
                        self.mouse_ctl.position = (int(px), int(py))
                        note = "🚶🎯 เดิน+เม้าส์ชี้มอน ห่าง " + f"{dist:.0f}px"
                    if pad_on and action == "walk" and tgt is not None:
                        # โหมดจอย: เดินตรงเข้าหามอนแบบอนาล็อก (ไม่ต้องปัดเป็น 8 ทิศ)
                        pad_vec[0] = map_to_pad_vec(tgt[0] - pc[0], tgt[1] - pc[1])
                        note = f"🚶🎮 เดินด้วยสติ๊กเข้าหามอน ห่าง {dist:.0f}px"
                hold_keys(want)
                self._set_aim_status(f"{note} ({' '.join(sorted(want)).upper()})",
                                     ORANGE if action == "flee" else GREEN)
                # มีค่าจูนแล้วเดินก้าวถี่ (ตอบสนองไว เม้าส์ชี้ตามลื่น) ไม่งั้นตามจังหวะก้าวเดิม
                self._sleep_unless_stopped(self.aim_running,
                                           0.12 if cfg["cal"] else cfg["step_secs"])
                errs = 0
              except Exception as e:
                # พลาดรอบเดียวไม่ควรทำให้บอทหยุดทั้งระบบ (เจอมาแล้วกับระบบเฝ้าตาย)
                # — ปล่อยปุ่ม ตั้งหลัก แล้วไปรอบใหม่ พลาดติดกันหลายรอบค่อยยอมหยุด
                errs += 1
                release()
                self._set_aim_status(
                    f"⚠️ รอบนี้พลาด ({str(e) or type(e).__name__}) — ลองใหม่ {errs}/15", ORANGE)
                if errs >= 15:
                    self._push_mini_log("🛑 บอทพลาดติดกัน 15 รอบ — หยุดแล้ว")
                    self._notify("🛑 บอทเจอปัญหาซ้ำ 15 รอบติด — หยุดทำงานแล้ว มาดูหน่อย")
                    raise
                prog_gray = None
                self._sleep_unless_stopped(self.aim_running, 0.4)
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
            self.aim_btn.configure(text=f"⏹  หยุดบอท{suffix}", fg_color=RED, hover_color="#c04545")
        else:
            self.aim_btn.configure(text=f"▶  เริ่มบอท{suffix}", fg_color=GREEN, hover_color="#268c60")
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
               "learn_mon": bool(self.learn_mon.get()),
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
        ms = map_scale(rw)               # ระยะบนแผนที่ย่อ ย่อตามขนาดแผนที่จริงของจอนี้
        self_px = 9 * ms
        search_px = max(8, int(self.AIM_SEARCH * ms))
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
        # เรียนรูปมอนเอง (เหมือนโหมดฟาร์ม) — ยืนยันด้วยหลอดเลือดมอนกลางบนจอ
        learn_on = cfg.get("learn_mon", False)
        hpbar_reg = target_hpbar_region(self.winfo_screenwidth(), self.winfo_screenheight())
        hp_on = scale_len(80)
        learn_next = 0.0
        last_hit = None
        stable_n = 0
        try:
            while self.point_running.is_set():
                if self.relog_active.is_set():
                    # กำลังออก-เข้าเกม — หยุดขยับเม้าส์ (เดี๋ยวแย่งเม้าส์กับตัวคลิกล็อกอิน)
                    self._sleep_unless_stopped(self.point_running, 0.3)
                    continue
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
                        if abs(x + off[0] - cx) > self_px or abs(y + off[1] - cy) > self_px]
                dots = self._point_tracker.update(dots, cx, cy, t0) if off == (0, 0) \
                    else self._point_tracker.filter(dots)
                pick = pick_target(dots, tgt, cx, cy, cfg["reach"], search_px)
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
                    R = self.aim_refine_r()
                    gx = max(0, min(sw - 2 * R, ((int(px) >> 5) << 5) - R))
                    gy = max(0, min(sh - 2 * R, ((int(py) >> 5) << 5) - R))
                    org = (gx, gy)
                    if t0 - ref_t >= 0.12:
                        hit = None
                        try:
                            curf = grab_bgr((gx, gy, gx + 2 * R, gy + 2 * R))
                            # กันเล็ง/เรียนโดนตัวเรา + สัตว์เลี้ยงเก็บของ (กลิ้งไปมาตลอด)
                            avoid_pts = [center]
                            pet = self._point_tracker.pet
                            if pet:
                                avoid_pts.append(self._aim_screen_point(
                                    cfg, center, pet[0] - cx, pet[1] - cy))
                            mbox = None
                            from_learned = False
                            if ref_org == org and ref_frame is not None \
                                    and t0 - ref_t <= 0.8:
                                mv = find_moving_box(ref_frame, curf, org, (px, py),
                                                     avoid=avoid_pts)
                                if mv:
                                    hit, mbox = (mv[0], mv[1]), mv[2:]
                            if hit is None:
                                m = self._mon_learner.find(curf, org, (px, py), R * 0.6)
                                if m is not None and m[2] >= 0.75:
                                    hit, from_learned = (m[0], m[1]), True
                            # เรียนรูปมอนจากก้อนที่ตรวจเจอ (นิ่งพอ = ตัวมอนจริง ไม่ใช่
                            # เอฟเฟกต์แวบเดียว) + หลอดเลือดมอนขึ้น + เห็นแผนที่ (อยู่ในเกมจริง)
                            if hit is not None and not from_learned:
                                if last_hit and ((hit[0] - last_hit[0]) ** 2
                                                 + (hit[1] - last_hit[1]) ** 2) \
                                        < (R * 0.35) ** 2:
                                    stable_n += 1
                                else:
                                    stable_n = 0
                                last_hit = hit
                                if (learn_on and stable_n >= 1 and t0 >= learn_next
                                        and self._read_hpbar(hpbar_reg) > hp_on
                                        and minimap_visible(grab_bgr(region))):
                                    learn_next = t0 + 0.5
                                    if self._mon_learner.learn(curf, org, hit, box=mbox, save=True):
                                        stable_n = 0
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
                        nmon = self._mon_learner.size()
                        self._set_point_status(
                            f"🎯 เล็งมอนอยู่ (ห่าง {d:.0f}px บนแผนที่, มอนแถวนี้ {len(dots)})"
                            + (f" | 🧠 รูปมอนที่เรียนไว้ {nmon}" if nmon else ""),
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
                              "แยกจากระบบฟาร์ม — เปิดคู่กับฟาร์มได้ ตายเมื่อไหร่ระบบนี้จัดการ ฟาร์มทำต่อเอง\n"
                              "หรือเปิดโหมด 🔁 ด้านล่าง: ตายแล้วออกเกมเข้าใหม่แทน — เกิดจุดเดิมเลือดเต็ม",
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

        # ---- โหมดออกเกมเข้าใหม่: ใช้บั๊กเกิดจุดเดิมเลือดเต็ม (ตายแล้วปิดเกมก่อนกดเกิดใหม่) ----
        ctk.CTkFrame(box, height=2, fg_color="#3a3a3a").pack(fill="x", pady=(10, 4))
        self.relog_on = ctk.CTkSwitch(
            box, text="🔁 ตายแล้วออกเกมเข้าใหม่แทนกดเกิดใหม่ (เกิดจุดเดิม เลือดเต็ม)",
            font=ctk.CTkFont(size=14, weight="bold"), command=self._save_config)
        self.relog_on.pack(anchor="w", padx=8, pady=(4, 2))
        ctk.CTkLabel(box, text="ตายปุ๊บ: หยุดทุกอย่าง → ออกเกม (ก่อนเซิฟบันทึกการตาย) → ล็อกอินกลับ\n"
                              "→ เลือกเซิฟ SEA → เลือกตัวละคร → เข้าเกม → เกิดจุดเดิมเลือดเต็ม\n"
                              "→ ร่ายบัพใหม่ (ถ้าเปิดสวิตช์ 🛡 ด้านล่าง) → เปิดฟังก์ชันที่ติ๊กไว้ → ฟาร์มต่อ",
                     text_color="#aaaaaa", justify="left").pack(anchor="w", padx=8, pady=(0, 4))

        # วิธีออกเกม: ออกจากระบบในเกม (หาปุ่มจากภาพจอเอง) หรือ ปิดเกมเปิดใหม่ (มาโครที่อัด)
        self.relog_mode = ctk.StringVar(value="logout")
        rm_row = ctk.CTkFrame(box)
        rm_row.pack(fill="x", pady=2)
        ctk.CTkLabel(rm_row, text="วิธีออกเกม:", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 6), pady=6)
        ctk.CTkRadioButton(rm_row, text="🚪 ออกจากระบบในเกม (ไว หาปุ่มเอง — แนะนำ)",
                           variable=self.relog_mode, value="logout",
                           command=self._save_config).pack(side="left", padx=4)
        ctk.CTkRadioButton(rm_row, text="🔌 ปิดเกมเปิดใหม่ (ใช้มาโครที่อัดไว้)",
                           variable=self.relog_mode, value="kill",
                           command=self._save_config).pack(side="left", padx=4)

        # เลือกตัวละครที่จะใช้ตอนล็อกอินกลับ — สแกนรายชื่อทั้งหมดจากหน้าเลือกตัวละครมาให้เลือก
        chr_row = ctk.CTkFrame(box)
        chr_row.pack(fill="x", pady=2)
        ctk.CTkButton(chr_row, text="👤 สแกน+เลือกตัวละคร", width=170, fg_color="#444444",
                      hover_color="#555555", command=self._scan_login_chars
                      ).pack(side="left", padx=(10, 6), pady=6)
        self.login_char_label = ctk.CTkLabel(chr_row, text="", text_color="#888888")
        self.login_char_label.pack(side="left", padx=8)
        # เลือกเซิฟเวอร์: รายชื่อเซิฟเหมือนกันทุกคน ใส่ไว้ในโปรแกรมแล้ว เลือกได้เลย
        # ไม่ต้องออกไปสแกนหน้าเลือกเซิฟก่อน (ยังมีปุ่มสแกนไว้เผื่อเกมเพิ่มเซิฟใหม่)
        srv_row = ctk.CTkFrame(box)
        srv_row.pack(fill="x", pady=2)
        ctk.CTkLabel(srv_row, text="🌏 เซิร์ฟเวอร์", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(10, 6), pady=6)
        self.relog_server = ctk.CTkOptionMenu(srv_row, values=list(SERVERS), width=210,
                                              command=self._pick_server_name)
        self.relog_server.set(SERVERS[0])
        self.relog_server.pack(side="left", padx=2)
        ctk.CTkLabel(srv_row, text="🔀 แชนแนล", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(14, 4))
        self.relog_channel = ctk.CTkOptionMenu(srv_row, values=["ไม่เปลี่ยน"] + list(CHANNELS),
                                               width=110, command=lambda _v: self._save_config())
        self.relog_channel.set("ไม่เปลี่ยน")
        self.relog_channel.pack(side="left", padx=2)
        ctk.CTkButton(srv_row, text="🌏 สแกนใหม่", width=110, fg_color="#444444",
                      hover_color="#555555", command=self._scan_login_servers
                      ).pack(side="left", padx=(10, 6))
        self.login_server_label = ctk.CTkLabel(box, text="", text_color="#888888")
        self.login_server_label.pack(anchor="w", padx=12)
        ctk.CTkLabel(box, text="สแกนตัวละครกดตอนอยู่ในเกมได้เลย — บอทออกไปดูหน้าเลือกตัวละคร แล้วพากลับที่เดิมเอง\n"
                              "เซิร์ฟเวอร์ไม่ต้องออกไปสแกนแล้ว (รายชื่อเหมือนกันทุกคน อยู่ในโปรแกรมให้แล้ว)\n"
                              "ตั้งแชนแนลไว้ = ล็อกอินกลับเสร็จจะสลับไปแชนแนลนั้นให้เอง",
                     text_color="#888888", justify="left").pack(anchor="w", padx=8, pady=(0, 2))

        # เข้าเกมกลับมาแล้วเปิดฟังก์ชันไหนต่อ (ตัวที่เปิดค้างไว้อยู่แล้วกลับมาทำงานเองเสมอ)
        rs_row = ctk.CTkFrame(box)
        rs_row.pack(fill="x", pady=2)
        ctk.CTkLabel(rs_row, text="เข้าเกมแล้วเปิดต่อ:", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 6), pady=6)
        self.relog_start_buff = ctk.CTkCheckBox(rs_row, text="⏰ กดบัพ", width=90,
                                                command=self._save_config)
        self.relog_start_buff.select()
        self.relog_start_buff.pack(side="left", padx=4)
        self.relog_start_spam = ctk.CTkCheckBox(rs_row, text="⌨️ กดปุ่มรัว", width=104,
                                                command=self._save_config)
        self.relog_start_spam.select()
        self.relog_start_spam.pack(side="left", padx=4)
        self.relog_start_walk = ctk.CTkCheckBox(rs_row, text="🚶 เดินออโต้", width=104,
                                                command=self._save_config)
        self.relog_start_walk.select()
        self.relog_start_walk.pack(side="left", padx=4)

        # หลุดเซิฟ/เกมปิดเอง (ไม่ได้ตาย) — เปิดเกมกลับเข้าไปเอง (ระบบเปิดอัตโนมัติแนว fARMER)
        self.autoopen_on = ctk.CTkSwitch(
            box, text="🚀 เกมหาย/หลุดเซิฟ → เปิดเกมใหม่ผ่าน Steam แล้วล็อกอินกลับให้เอง",
            font=ctk.CTkFont(size=14), command=self._save_config)
        self.autoopen_on.select()
        self.autoopen_on.pack(anchor="w", padx=8, pady=(4, 2))
        ctk.CTkLabel(box, text="ทำงานตอนเปิด ▶ เฝ้าตาย อยู่: หน้าต่างเกมหาย = เปิดเกมใหม่ผ่าน Steam |\n"
                              "เด้งมาค้างหน้าเลือกเซิฟ/ตัวละคร = คลิกล็อกอินกลับเข้าเกมให้เลย",
                     text_color="#888888", justify="left").pack(anchor="w", padx=8, pady=(0, 4))
        self._refresh_login_char_label()
        self._refresh_login_server_label()

        rl_row = ctk.CTkFrame(box)
        rl_row.pack(fill="x", pady=4)
        self.relog_rec_btn = ctk.CTkButton(rl_row, text="🔴 อัดมาโครล็อกอิน", width=170,
                                           fg_color="#444444", hover_color="#555555",
                                           command=self._toggle_relog_record)
        self.relog_rec_btn.pack(side="left", padx=(10, 6), pady=8)
        ctk.CTkButton(rl_row, text="🗑 ล้าง", width=70, fg_color="#444444",
                      hover_color="#555555", command=self._clear_relog_macro).pack(side="left", padx=4)
        self.relog_macro_label = ctk.CTkLabel(rl_row, text="", text_color="#888888")
        self.relog_macro_label.pack(side="left", padx=8)
        ctk.CTkLabel(box, text="มาโคร/ไฟล์เกมด้านล่างใช้กับวิธี 🔌 ปิดเกมเปิดใหม่เท่านั้น — วิธีอัด: ปิดเกมเอง 1 รอบ\n"
                              "→ เปิดเกมใหม่ รอจนหน้าแรกขึ้น → กด 🔴 อัด → คลิกเลือกเซิฟ → ตัวละคร → เข้าเกม → ⏹ หยุดอัด",
                     text_color="#888888", justify="left").pack(anchor="w", padx=8, pady=(0, 4))
        rl2 = ctk.CTkFrame(box)
        rl2.pack(fill="x", pady=4)
        ctk.CTkLabel(rl2, text="🎮 ไฟล์เกม (.exe)", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 6), pady=8)
        self.relog_exe = ctk.CTkEntry(rl2, placeholder_text="เว้นว่างได้ — จะดึงจากหน้าต่างเกมให้เอง")
        self.relog_exe.pack(side="left", fill="x", expand=True, padx=(0, 6))
        ctk.CTkButton(rl2, text="🔍 ดึงจากเกมที่เปิดอยู่", width=150, fg_color="#444444",
                      hover_color="#555555", command=self._detect_relog_exe).pack(side="left", padx=(0, 10))
        rl3 = ctk.CTkFrame(box)
        rl3.pack(fill="x", pady=4)
        ctk.CTkLabel(rl3, text="⏱️ รอเกมเปิดสูงสุด", font=ctk.CTkFont(size=14)
                     ).pack(side="left", padx=(12, 6), pady=8)
        self.relog_wait = ctk.CTkEntry(rl3, width=56, justify="center")
        self.relog_wait.insert(0, "90")
        self.relog_wait.pack(side="left")
        ctk.CTkLabel(rl3, text="วิ  |  รอหน้าแรกโหลดก่อนคลิก").pack(side="left", padx=6)
        self.relog_pre = ctk.CTkEntry(rl3, width=56, justify="center")
        self.relog_pre.insert(0, "8")
        self.relog_pre.pack(side="left")
        ctk.CTkLabel(rl3, text="วิ").pack(side="left", padx=6)
        self._refresh_relog_label()
        ctk.CTkFrame(box, height=2, fg_color="#3a3a3a").pack(fill="x", pady=(6, 4))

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

    # ---- มาโครล็อกอิน (โหมดออกเกมเข้าใหม่): เลือกเซิฟ Asia → ตัวละคร → เข้าเกม ----
    def _toggle_relog_record(self):
        if self._relog_recording:
            self._relog_recording = False
            for lis in self._relog_rec_listeners:
                lis.stop()
            self._relog_rec_listeners = []
            try:
                with open(RELOG_MACRO_FILE, "w", encoding="utf-8") as f:
                    json.dump(self._relog_macro, f)
            except Exception:
                pass
            self.relog_rec_btn.configure(text="🔴 อัดมาโครล็อกอิน", fg_color="#444444",
                                         hover_color="#555555")
            self._refresh_relog_label()
            return
        if self.revive_running.is_set() or self.aim_running.is_set():
            return
        self._relog_macro = []
        self._relog_recording = True
        self._relog_rec_listeners = self._macro_listeners(self._relog_macro)
        self.relog_rec_btn.configure(text="⏹ หยุดอัด (คลิกเลือกเซิฟ+ตัวละครให้ครบ)",
                                     fg_color=ORANGE, hover_color="#c78a2e")
        self._refresh_relog_label()

    def _clear_relog_macro(self):
        self._relog_macro = []
        try:
            with open(RELOG_MACRO_FILE, "w", encoding="utf-8") as f:
                json.dump([], f)
        except Exception:
            pass
        self._refresh_relog_label()

    def _refresh_relog_label(self):
        n = len(self._relog_macro)
        if self._relog_recording:
            self.relog_macro_label.configure(text=f"🔴 กำลังอัด... ({n} จังหวะ)",
                                             text_color=ORANGE)
        elif n:
            self.relog_macro_label.configure(text=f"✅ มีมาโครล็อกอิน {n} จังหวะ",
                                             text_color=GREEN)
        else:
            self.relog_macro_label.configure(text="ยังไม่มีมาโครล็อกอิน (ต้องอัดก่อนถึงใช้โหมดนี้ได้)",
                                             text_color="#888888")

    def _load_relog_macro(self):
        try:
            with open(RELOG_MACRO_FILE, encoding="utf-8") as f:
                self._relog_macro = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self._relog_macro = []
        if hasattr(self, "relog_macro_label"):
            self._refresh_relog_label()

    def _detect_relog_exe(self):
        """ดึง path ไฟล์เกมจากหน้าต่างเกมที่เปิดอยู่ตอนนี้ ใส่ช่องให้เลย"""
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        exe = get_hwnd_exe(wins[0][0]) if wins else None
        if exe:
            self.relog_exe.delete(0, tk.END)
            self.relog_exe.insert(0, exe)
            self._save_config()
        else:
            self.relog_exe.delete(0, tk.END)
            self.relog_exe.insert(0, "")
            self.relog_exe.configure(placeholder_text="❌ ไม่เจอหน้าต่างเกม — เปิดเกมก่อนแล้วกดใหม่")

    def _relog_wait_val(self):
        try:
            return max(15, int(self.relog_wait.get()))
        except ValueError:
            return 90

    def _relog_pre_val(self):
        try:
            return max(0, int(self.relog_pre.get()))
        except ValueError:
            return 8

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

    # ---------------------------------------- 🩺 เฝ้าสุขภาพบอท ----
    # ทำเพราะผู้ใช้ออกไปข้างนอกแล้วไม่รู้ว่าบอทยังฟาร์มอยู่จริงไหม — ปุ่มขึ้นว่า
    # "กำลังทำงาน" ไม่ได้แปลว่าทำงานจริง (เคยเจอธงพักค้างจนนิ่งทั้งชุด)
    HL_TICK = 20.0          # เก็บสัญญาณชีพทุกกี่วิ
    HL_ALERT_GAP = 600.0    # อาการเดิม เตือนซ้ำได้ทุกกี่วิ (กันสแปมมือถือ)
    HL_STUCK = 300.0        # ไม่ขยับเลยนานเท่านี้ = ผิดปกติ (ติดกำแพง/ค้าง)
    HL_NOFIGHT = 900.0      # ไม่ได้แตะมอนเลยนานเท่านี้ ทั้งที่เปิดบอท = ผิดปกติ
    HL_DEAD = 180.0         # เลือดหมดค้างนานเท่านี้ = เกิดใหม่ไม่สำเร็จ
    HL_OFFGAME = 180.0      # อยู่นอกเกม (หน้าเมนู/เกมปิด) นานเท่านี้ = ผิดปกติ

    def _toggle_health(self):
        if self.health_on.get():
            if getattr(self, "_hl_thread", None) is not None and self._hl_thread.is_alive():
                return   # เฝ้าอยู่แล้ว (เช่นเปิดค้างจาก config แล้วผู้ใช้กดซ้ำ) อย่าเริ่มซ้อน
            self._hl = {"t0": time.time(), "move": 0.0, "dot": None, "fight": 0,
                        "deaths": 0, "checks": 0, "last_report": time.time(),
                        "since_move": time.time(), "since_fight": time.time(),
                        "since_dead": None, "since_off": None, "alerts": {}}
            self._hl_thread = threading.Thread(target=self._health_loop, daemon=True)
            self._hl_thread.start()
            self.health_label.configure(
                text="🩺 กำลังเฝ้า — จะสรุปเข้า Discord ตามเวลาที่ตั้ง และเด้งทันทีถ้าผิดปกติ",
                text_color=GREEN)
            self._notify("🩺 เริ่มเฝ้าสุขภาพบอทแล้ว — จะรายงานเป็นระยะ ออกไปข้างนอกได้เลย")
        else:
            self.health_label.configure(text="ปิดอยู่", text_color="#888888")
        self._save_config()

    def _health_mins_val(self):
        try:
            return max(1.0, float(self.health_mins.get()))
        except (ValueError, AttributeError):
            return 30.0

    def _health_vitals(self):
        """อ่านสัญญาณชีพรอบเดียว -> dict (ค่าที่อ่านไม่ได้เป็น None ไม่ใช่ 0)"""
        v = {"win": False, "in_game": False, "dot": None, "hp": None, "fighting": False,
             "menu": None}
        title = self.bg_title.get().strip() or "SpiritVale"
        wins = find_game_windows(title)
        v["win"] = bool(wins)
        if not wins:
            return v
        origin = window_origin(wins[0][0])
        mm = grab_bgr(self.aim_region)
        v["in_game"] = minimap_visible(mm)
        if v["in_game"]:
            v["dot"] = find_player_dot(mm)
        else:
            v["menu"] = self._at_login_menu()
        bar = find_hp_bar(origin)
        if bar is not None:
            # กรอบที่หาเจอกว้างกว่าแถบจริง (เผื่อขอบ) — คิด % จากความกว้างกรอบจะได้
            # ~59% ทั้งที่เลือดเต็ม จึงเทียบกับความยาวสุดที่เคยเห็นแทน (เลือดเต็ม = ยาวสุด)
            w = hp_green_width(grab_bgr(bar))
            self._hp_full = max(getattr(self, "_hp_full", 0), w)
            if self._hp_full > scale_len(40):
                v["hp"] = max(0.0, min(100.0, w * 100.0 / self._hp_full))
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        reg = target_hpbar_region(sw, sh)
        tw = find_target_hpbar_width(grab_bgr(reg), (0, 0, reg[2] - reg[0], reg[3] - reg[1]))
        v["fighting"] = tw > scale_len(60)   # เห็นหลอดเลือดมอนเป้าหมาย = กำลังตีอยู่จริง
        return v

    def _health_loop(self):
        while self.health_on.get():
            try:
                self._health_tick()
            except Exception:
                pass
            time.sleep(self.HL_TICK)

    def _health_tick(self):
        hl = self._hl
        now = time.time()
        v = self._health_vitals()
        hl["checks"] += 1
        if v["dot"] is not None:
            if hl["dot"] is not None:
                d = ((v["dot"][0] - hl["dot"][0]) ** 2
                     + (v["dot"][1] - hl["dot"][1]) ** 2) ** 0.5
                hl["move"] += d
                if d > 3:
                    hl["since_move"] = now
            hl["dot"] = v["dot"]
        if v["fighting"]:
            hl["fight"] += 1
            hl["since_fight"] = now
        # --- ตรวจอาการผิดปกติ (หนักก่อน รอบละอาการเดียวพอ) ---
        busy = self._relog_busy.is_set()
        if not v["win"]:
            hl["since_off"] = hl["since_off"] or now
            if now - hl["since_off"] > self.HL_OFFGAME:
                self._health_alert("dead_game", "❌ หน้าต่างเกมหายไปแล้ว (เกมปิด/ค้าง) "
                                                "บอททำอะไรต่อไม่ได้", shot=False)
            return
        if not v["in_game"]:
            hl["since_off"] = hl["since_off"] or now
            if now - hl["since_off"] > self.HL_OFFGAME and not busy:
                where = {"server": "หน้าเลือกเซิฟเวอร์", "char": "หน้าเลือกตัวละคร"}.get(
                    v["menu"], "นอกเกม")
                self._health_alert("off_game", f"⚠️ ตัวละครค้างอยู่{where}มา "
                                               f"{int((now - hl['since_off']) / 60)} นาทีแล้ว")
            return
        hl["since_off"] = None
        if v["hp"] is not None and v["hp"] <= 0.5:
            hl["since_dead"] = hl["since_dead"] or now
            if now - hl["since_dead"] > self.HL_DEAD and not busy:
                self._health_alert("dead", f"☠️ ตัวละครเลือดหมดค้างมา "
                                           f"{int((now - hl['since_dead']) / 60)} นาที "
                                           f"— เกิดใหม่ไม่สำเร็จ")
            return
        if hl["since_dead"] is not None:
            hl["deaths"] += 1        # เพิ่งฟื้นจากรอบที่เลือดหมด = นับว่าตายไป 1 ครั้ง
            hl["since_dead"] = None
        if busy:
            return                   # กำลังออก-เข้าเกม นิ่งเป็นเรื่องปกติ ไม่ต้องเตือน
        moving_on = self.walk_running.is_set() or self.aim_running.is_set()
        if moving_on and now - hl["since_move"] > self.HL_STUCK:
            self._health_alert("stuck", f"🧱 ตัวละครไม่ขยับเลย "
                                        f"{int((now - hl['since_move']) / 60)} นาที "
                                        f"— น่าจะติดกำแพง/มุมแมพ")
            return
        if self.aim_running.is_set() and now - hl["since_fight"] > self.HL_NOFIGHT:
            self._health_alert("nofight", f"⚔️ ไม่ได้แตะมอนเลย "
                                          f"{int((now - hl['since_fight']) / 60)} นาที "
                                          f"— แมพอาจไม่มีมอน หรือเล็งไม่โดน")
            return
        if now - hl["last_report"] >= self._health_mins_val() * 60:
            self._health_report()

    def _health_alert(self, key, msg, shot=True):
        """เตือนอาการผิดปกติ — อาการเดิมเว้นระยะก่อนเตือนซ้ำ กันมือถือเด้งรัว"""
        hl = self._hl
        now = time.time()
        if now - hl["alerts"].get(key, 0) < self.HL_ALERT_GAP:
            return
        hl["alerts"][key] = now
        self._push_mini_log(msg)
        frame = None
        if shot:
            try:
                sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
                frame = grab_bgr((0, 0, sw, sh))
            except Exception:
                frame = None
        text = msg + "\n" + self._health_summary()
        if frame is not None:
            self._notify_image(text, frame)
        else:
            self._notify(text)

    # ฟังก์ชันทั้งหมดที่นับว่า "กำลังทำงาน" — ทุกที่ที่รายงานสถานะต้องใช้ตัวนี้ตัวเดียว
    # (บั๊กเดิม: บรรทัดสถานะทีมกับรายงานสุขภาพต่างคนต่างมีลิสต์ แล้วลืมใส่ 'คลิกรัว'
    #  ทั้งคู่ — เปิดคลิกรัวฟาร์มอยู่แท้ๆ แต่รายงานขึ้นว่า 'ว่าง')
    FUNC_FLAGS = (("คลิกรัว", "clicker_running"), ("กดรัว", "spammer_running"),
                  ("บัพ", "buff_running"), ("เดิน", "walk_running"),
                  ("บอท", "aim_running"), ("เกิดใหม่", "revive_running"),
                  ("ฮีล", "heal_running"), ("เล็งมอน", "point_running"))

    def _active_funcs(self):
        """ชื่อฟังก์ชันที่เปิดอยู่ตอนนี้ -> ['คลิกรัว', 'บัพ', ...]"""
        out = []
        for name, attr in self.FUNC_FLAGS:
            ev = getattr(self, attr, None)
            if ev is not None and ev.is_set():
                out.append(name)
        return out

    def _health_summary(self):
        hl = self._hl
        up = int(time.time() - hl["t0"])
        h, m = up // 3600, (up % 3600) // 60
        on = self._active_funcs()
        fight_pct = hl["fight"] * 100 // max(1, hl["checks"])
        return (f"⏱ เฝ้ามา {h} ชม {m} นาที | 🏃 เดินไปแล้ว {hl['move']:,.0f}px | "
                f"⚔️ เจอมอนเป้าหมาย {fight_pct}% ของรอบที่เช็ค | ☠️ ตาย {hl['deaths']} ครั้ง | "
                f"⚙️ เปิดอยู่: {' + '.join(on) if on else 'ไม่มีเลย'}")

    def _health_report(self):
        """สรุปตามรอบ — ส่งข้อความล้วน (ภาพเก็บไว้ใช้ตอนผิดปกติ จะได้ไม่รก)"""
        hl = getattr(self, "_hl", None)
        if hl is None:
            self._notify("🩺 ยังไม่ได้เปิดเฝ้าสุขภาพบอท")
            return
        hl["last_report"] = time.time()
        v = self._health_vitals()
        if not v["win"]:
            head = "❌ ไม่เจอหน้าต่างเกม"
        elif not v["in_game"]:
            head = "⚠️ ตัวละครอยู่นอกเกม (หน้าเมนู)"
        elif v["hp"] is not None and v["hp"] <= 0.5:
            head = "☠️ ตัวละครตายอยู่"
        else:
            hp = f"{v['hp']:.0f}%" if v["hp"] is not None else "อ่านไม่ได้"
            head = f"🩺 บอทปกติ — อยู่ในเกม เลือด {hp}"
        self._notify(head + "\n" + self._health_summary())

    def _notify_image(self, msg, frame_bgr):
        """ส่งข้อความ + ภาพจอเข้า Discord (ให้เห็นกับตาว่าค้างตรงไหน)"""
        url = self.notify_url.get().strip() if hasattr(self, "notify_url") else ""
        if not url.startswith("http"):
            return

        def send():
            try:
                import cv2
                # ภาพเล็ก (เช่นครอปเลขเงิน) ห้ามยืดเป็น 1280x720 — เลขจะเบลอจนอ่านไม่ออก
                h, w = frame_bgr.shape[:2]
                small = (cv2.resize(frame_bgr, (1280, 720)) if w > 1280 or h > 720
                         else frame_bgr)
                # ภาพเล็ก (ครอปเลขเงิน) ส่งเป็น PNG ไม่บีบอัด — ตัวเลขสูงแค่ ~10px
                # JPEG จะทำลายรูปทรงจนอ่านผิด/สอนต้นแบบจากภาพนี้ไม่ได้
                sh_, sw_ = small.shape[:2]
                ext = ".png" if sw_ * sh_ <= 400 * 300 else ".jpg"
                ok, buf = cv2.imencode(
                    ext, small,
                    [] if ext == ".png" else [int(cv2.IMWRITE_JPEG_QUALITY), 70])
                if not ok:
                    self._notify(msg)
                    return
                bound = "----EasyMacroBoundary"
                head = ('--%s\r\nContent-Disposition: form-data; name="content"\r\n\r\n'
                        '🎮 [EasyMacro] %s\r\n' % (bound, msg))
                mid = ('--%s\r\nContent-Disposition: form-data; name="file"; '
                       'filename="screen%s"\r\nContent-Type: image/%s\r\n\r\n'
                       % (bound, ext, "png" if ext == ".png" else "jpeg"))
                body = (head.encode("utf-8") + mid.encode("utf-8") + buf.tobytes()
                        + ("\r\n--%s--\r\n" % bound).encode("utf-8"))
                req = urllib.request.Request(
                    url, data=body,
                    headers={"Content-Type": "multipart/form-data; boundary=" + bound,
                             "User-Agent": "EasyMacro"})
                urllib.request.urlopen(req, timeout=20)
            except Exception:
                self._notify(msg)   # ส่งภาพไม่ได้ อย่างน้อยข้อความต้องถึง
        threading.Thread(target=send, daemon=True).start()

    # ---------------------------------------- 🤖 บอท Discord (สั่งงานจากมือถือ) ----
    # Webhook ส่งออกได้อย่างเดียว — จะสั่งกลับต้องใช้ Bot Token แล้วคอยอ่านข้อความในห้อง
    # (ใช้ REST API ตรงๆ ผ่าน urllib ไม่ต้องลงไลบรารีเพิ่ม แถมไปกับ .exe ได้เลย)
    DC_API = "https://discord.com/api/v10"
    DC_POLL = 5.0        # อ่านข้อความใหม่ทุกกี่วิ
    DC_HELP = (
        "**คำสั่งที่ใช้ได้** (ทุกเครื่องในห้องทำตามพร้อมกัน — คำตอบมีชื่อเครื่องกำกับ)\n"
        "`!สถานะ` / `!status` — สรุปว่าบอทเป็นยังไง (เลือด/เดิน/เจอมอน/ตาย)\n"
        "`!จอ` / `!shot` — ส่งภาพหน้าจอเกมตอนนี้\n"
        "`!เริ่ม` / `!start` — เริ่มชุดคอมโบ (กดรัว+บัพ+เดิน+บอท+เกิดใหม่)\n"
        "`!หยุด` / `!stop` — หยุดทุกฟังก์ชันทันที\n"
        "`!กลับ` / `!relog` — ล็อกอินกลับเข้าเกม (ตอนหลุด/ตายค้าง)\n"
        "`!แชนแนล 2` / `!ch 2` — สลับไปแชนแนลที่ 2 (ไม่ใส่เลข = แชนแนลถัดไป)\n"
        "`!ตั้งเกม sea 5 ล่าสุด` — ตั้งเซิฟ+แชนแนล+ตัวละครให้ทุกเครื่องในทีเดียว\n"
        "      (เซิฟ sea/oce/eu/na/sa · แชนแนล 1-20 หรือ `-` · ตัวละคร 1-8 หรือ `ล่าสุด`)\n"
        "`!ทีม` / `!team` — ดูสถานะทุกเครื่องที่เชื่อมกันอยู่\n"
        "`!อัพเดท` / `!update` — ให้ทุกเครื่องอัพเดทเป็นเวอร์ชันล่าสุดแล้วเปิดกลับมาเอง\n"
        "`!<ชื่อเครื่อง> <คำสั่ง>` — สั่งเฉพาะเครื่องนั้น เช่น `!โน้ต1 หยุด`\n"
        "`!แผง` / `!panel` — โชว์แผงปุ่มกด (แตะอิโมจิสั่งงาน ไม่ต้องพิมพ์)\n"
        "`!รายงานทุก 15` — ตั้งให้รายงานสถานะทุก 15 นาที (`0` = ปิดรายงานอัตโนมัติ)\n"
        "`!เช็คเงิน` / `!money` — เปิดกระเป๋าดูเงิน แล้วรวมยอดทุกเครื่องให้\n"
        "`!<ชื่อเครื่อง> สอนเงิน 123456` — สอนเลขที่ยังอ่านไม่ออก (ต้องเจาะจงเครื่องเสมอ)\n"
        "`!ตรวจเครื่อง` — เช็คสาเหตุอาการเปิดไม่ขึ้น (ดิสก์/ไฟล์ค้าง/VC++ Runtime)\n"
        "`!ช่วย` / `!help` — รายการคำสั่งนี้")

    # ---- แผงปุ่มกด: แตะอิโมจิใต้ข้อความแทนการพิมพ์คำสั่ง (ใช้ได้ดีบนมือถือ) ----
    # ใช้ระบบรีแอคชั่นล้วน ไม่ต้องต่อ Gateway/เปิดพอร์ต — เข้ากับลูป polling เดิม
    DC_PANEL = (("▶️", "เริ่ม"), ("⏹️", "หยุด"), ("📊", "สถานะ"), ("📸", "จอ"),
                ("💰", "เช็คเงิน"), ("🔄", "กลับ"), ("🔀", "แชนแนล"), ("⬆️", "อัพเดท"))

    def _dc_headers(self):
        return {"Authorization": "Bot " + self.dc_token.get().strip(),
                "Content-Type": "application/json", "User-Agent": "EasyMacro"}

    def _dc_send(self, text, frame_bgr=None):
        """ส่งข้อความ (แนบภาพได้) เข้าห้องที่ตั้งไว้ผ่าน Bot API"""
        cid = self.dc_channel.get().strip()
        if not cid or not self.dc_token.get().strip():
            return
        url = f"{self.DC_API}/channels/{cid}/messages"
        try:
            if frame_bgr is None:
                data = json.dumps({"content": text[:1900]}).encode("utf-8")
                req = urllib.request.Request(url, data=data, headers=self._dc_headers())
            else:
                import cv2
                # ภาพเล็ก (เช่นครอปเลขเงิน) ห้ามยืดเป็น 1280x720 — เลขจะเบลอจนอ่านไม่ออก
                h, w = frame_bgr.shape[:2]
                small = (cv2.resize(frame_bgr, (1280, 720)) if w > 1280 or h > 720
                         else frame_bgr)
                # ภาพเล็ก (ครอปเลขเงิน) ส่งเป็น PNG ไม่บีบอัด — ตัวเลขสูงแค่ ~10px
                # JPEG จะทำลายรูปทรงจนอ่านผิด/สอนต้นแบบจากภาพนี้ไม่ได้
                sh_, sw_ = small.shape[:2]
                ext = ".png" if sw_ * sh_ <= 400 * 300 else ".jpg"
                ok, buf = cv2.imencode(
                    ext, small,
                    [] if ext == ".png" else [int(cv2.IMWRITE_JPEG_QUALITY), 70])
                if not ok:
                    return self._dc_send(text)
                bound = "----EasyMacroBoundary"
                head = ('--%s\r\nContent-Disposition: form-data; name="content"\r\n\r\n'
                        '%s\r\n' % (bound, text[:1900]))
                mid = ('--%s\r\nContent-Disposition: form-data; name="file"; '
                       'filename="screen%s"\r\nContent-Type: image/%s\r\n\r\n'
                       % (bound, ext, "png" if ext == ".png" else "jpeg"))
                body = (head.encode("utf-8") + mid.encode("utf-8") + buf.tobytes()
                        + ("\r\n--%s--\r\n" % bound).encode("utf-8"))
                hd = dict(self._dc_headers())
                hd["Content-Type"] = "multipart/form-data; boundary=" + bound
                req = urllib.request.Request(url, data=body, headers=hd)
            urllib.request.urlopen(req, timeout=20)
        except Exception:
            pass

    def _dc_fetch(self):
        """ดึงข้อความใหม่ในห้อง -> [(id, ผู้ส่ง, ข้อความ)] เรียงเก่า->ใหม่"""
        cid = self.dc_channel.get().strip()
        url = f"{self.DC_API}/channels/{cid}/messages?limit=10"
        if self._dc_last:
            url += "&after=" + self._dc_last
        req = urllib.request.Request(url, headers=self._dc_headers())
        with urllib.request.urlopen(req, timeout=15) as r:
            msgs = json.loads(r.read().decode("utf-8"))
        out = []
        for m in reversed(msgs):
            out.append((m.get("id"), (m.get("author") or {}).get("id"),
                        (m.get("author") or {}).get("username", "?"),
                        m.get("content", "")))
        if out:
            self._dc_last = out[-1][0]
        return out

    def _dc_allowed(self, uid):
        """รับคำสั่งเฉพาะเจ้าของ — ไม่งั้นใครอยู่ในห้องก็สั่งเครื่องเราได้"""
        owner = self.dc_owner.get().strip()
        return bool(owner) and str(uid) == owner

    def _dc_handle(self, text):
        """ตีความคำสั่ง -> ข้อความตอบกลับ (คืน (ข้อความ, แนบภาพไหม))"""
        t = text.strip().lower().lstrip("!/ ")
        arg = ""
        if " " in t:
            t, arg = t.split(" ", 1)
        if t in ("ทีม", "team"):
            self._dc_send(self._team_status_line())
            warn = self._team_review()
            return ("🤝 สถานะทีม:\n" + (warn or "ทุกเครื่องดูปกติดี")), False
        if t in ("ช่วย", "help", "คำสั่ง"):
            return self.DC_HELP, False
        if t in ("สถานะ", "status", "stat"):
            hl = getattr(self, "_hl", None)
            if hl is None:
                v = self._health_vitals()
                where = ("อยู่ในเกม" if v["in_game"] else
                         ("ไม่เจอหน้าต่างเกม" if not v["win"] else "อยู่นอกเกม (หน้าเมนู)"))
                hp = f"{v['hp']:.0f}%" if v["hp"] is not None else "อ่านไม่ได้"
                return f"🩺 {where} | เลือด {hp} (ยังไม่ได้เปิดเฝ้าสุขภาพบอท)", False
            self._health_report()
            return "🩺 ส่งสรุปให้แล้ว", False
        if t in ("จอ", "shot", "ภาพ", "screen"):
            sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
            return "📸 หน้าจอเกมตอนนี้", True
        if t in ("เริ่ม", "start", "go"):
            self.after(0, self.toggle_combo)
            return "▶️ สั่งเริ่มชุดคอมโบแล้ว", False
        if t in ("หยุด", "stop", "พัก"):
            self.after(0, self._stop_all_actions)
            return "⏹ สั่งหยุดทุกฟังก์ชันแล้ว", False
        if t in ("กลับ", "relog", "login"):
            threading.Thread(target=self._dc_relog, daemon=True).start()
            return "🔌 กำลังพาตัวละครกลับเข้าเกม...", False
        if t in ("แชนแนล", "ch", "channel"):
            idx = None
            if arg.strip().isdigit():
                idx = max(0, int(arg.strip()) - 1)
            threading.Thread(target=self._dc_switch_ch, args=(idx,), daemon=True).start()
            return "🔀 กำลังสลับแชนแนล...", False
        if t in ("ตั้งเกม", "setgame", "ตั้งค่าเกม"):
            return self._dc_set_game(arg)
        if t in ("อัพเดท", "update", "up", "อัพ"):
            threading.Thread(target=self._dc_update, daemon=True).start()
            return "🔎 กำลังเช็คเวอร์ชันใหม่...", False
        if t in ("ตรวจเครื่อง", "diag", "ตรวจระบบ"):
            return self._diag_report(), False
        if t in ("แผง", "panel", "ปุ่ม"):
            threading.Thread(target=self._dc_panel_post, daemon=True).start()
            return "🎛️ กำลังวางแผงปุ่มให้...", False
        if t in ("เช็คเงิน", "เงิน", "money", "zeny"):
            self._money_round_start()
            threading.Thread(target=self._money_check, daemon=True).start()
            return "💰 กำลังเปิดกระเป๋าเช็คเงิน (พักฟาร์มแป๊บนึง)...", False
        if t in ("สอนเงิน", "learnmoney"):
            return self._money_learn(arg)
        if t in ("รายงานทุก", "every", "ถี่"):
            a = arg.strip()
            if not a.replace(".", "", 1).isdigit():
                cur = self._team_every_secs()
                now = f"{cur / 60:g} นาที" if cur else "ปิดอยู่ (ไม่รายงานเอง)"
                return (f"⏱️ ตอนนี้รายงานทุก: {now}\n"
                        "ตั้งใหม่: `!รายงานทุก 15` (นาที) หรือ `!รายงานทุก 0` = ปิดรายงานอัตโนมัติ"), False
            self.after(0, lambda: (self.team_mins.delete(0, tk.END),
                                   self.team_mins.insert(0, a), self._save_config()))
            self._team_next = time.time() + (max(30.0, float(a) * 60) if float(a) > 0 else 0)
            return (f"⏱️ ตั้งรายงานทุก {a} นาทีแล้ว" if float(a) > 0
                    else "🔕 ปิดรายงานอัตโนมัติแล้ว — เรียกดูเมื่อต้องการด้วย `!ทีม`"), False
        return None, False

    # ==================== 💰 เช็คเงินในเกม (สั่งจาก Discord) ====================
    # เปิดกระเป๋า -> แคปมุมขวาบน -> อ่านเลข -> ปิดกระเป๋า -> รายงาน แล้วรวมยอดทุกเครื่อง
    MONEY_TAG = "[EM$]"          # บรรทัดยอดของแต่ละเครื่อง (เครื่องอื่นอ่านไปรวม)
    MONEY_SUM_TAG = "[EM$รวม]"   # บรรทัดสรุปยอดรวม — มีได้ครั้งเดียวต่อรอบ
    MONEY_WAIT = 25.0            # รอเก็บยอดจากเครื่องอื่นกี่วินาทีก่อนสรุป

    def _pick_money_region(self):
        """ลากคลุมเฉพาะ 'ตัวเลขเงิน' ตอนเปิดกระเป๋าอยู่ — คลุมแคบๆ อ่านแม่นกว่า"""
        def done(reg):
            if not reg:
                return
            self._money_reg = reg
            self._money_screen = [self.winfo_screenwidth(), self.winfo_screenheight()]
            self._save_config()
            self._refresh_money_label()
        self._select_region_overlay(done)

    def _refresh_money_label(self):
        have = os.path.isdir(MONEY_DIGITS_DIR) and len(
            [d for d in "0123456789"
             if os.path.exists(os.path.join(MONEY_DIGITS_DIR, f"{d}.png"))])
        reg = getattr(self, "_money_reg", None)
        self.money_label.configure(
            text=("กรอบเลขเงิน: " + (f"ตั้งไว้แล้ว {reg}" if reg else "ยังไม่ได้ตั้ง (ใช้มุมขวาบนอัตโนมัติ)")
                  + f" | ต้นแบบเลขที่รู้จัก {len(self._money_templates())}/10 ตัว"
                  + "\nสั่ง !เช็คเงิน ในห้อง Discord: บอทพักฟาร์ม 2 วิ → เปิดกระเป๋า → "
                    "แคปเลข → ปิดกระเป๋า → รายงาน แล้วรวมยอดทุกเครื่องให้เอง"),
            text_color=GREEN if (reg and have == 10) else "#888888")

    def _money_key_val(self):
        k = self.money_key.get().strip().lower() if hasattr(self, "money_key") else ""
        return k or "f1"

    def _money_region(self):
        """กรอบที่เงินโชว์ตอนเปิดกระเป๋า — ไม่ได้ตั้งเองก็ใช้มุมขวาบนตามสัดส่วนจอ"""
        r = getattr(self, "_money_reg", None)
        if r and len(r) == 4:
            return tuple(int(v) for v in r)
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        return (int(sw * 0.55), int(sh * 0.02), int(sw * 0.99), int(sh * 0.12))

    def _money_send_key(self, key):
        """ส่งปุ่มเข้าเกม — โหมด 🎯 ส่งตรงไม่ต้องแย่งโฟกัส ไม่งั้นค่อยดึงเกมขึ้นก่อน"""
        hwnd = self._bg_target() if self.bg_switch.get() else None
        if hwnd:
            bg_key_press(hwnd, key)
            return True
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        if not wins:
            return False
        focus_window(wins[0][0])
        time.sleep(0.5)
        if key == "esc":
            # โหมดจอยของเกมเมิน Esc จนกว่าเมาส์จะขยับ (บทเรียนตัวละครนอนตายทั้งคืน)
            self._mouse_wiggle()
        pydirectinput.press(key)
        return True

    MONEY_TPL_SIZE = (20, 28)     # ขนาดมาตรฐานต้นแบบ (ย่อทุก blob มาเท่านี้ก่อนเทียบ)
    MONEY_MIN_CONF = 0.60         # ต่ำกว่านี้ = ไม่เชื่อ (เช่นเจอเลขที่ยังไม่มีต้นแบบ)
    MONEY_MIN_MARGIN = 0.12       # อันดับ 1 ต้องนำอันดับ 2 เท่านี้ ไม่งั้นถือว่าไม่ชัวร์

    def _money_boxes(self, bgr, all_runs=False, strict=False):
        """หา 'ชุดตัวเลขเงิน' ในภาพครอป -> (ภาพขาวดำ, [(x,y,w,h) เรียงซ้าย->ขวา])

        ไม่ต้องตั้งกรอบให้พอดีเป๊ะ: กรอบกว้างๆ ที่มีทั้งไอคอนเหรียญ ยอดเพชร และแถบ
        ไอคอนกระเป๋าก็ใช้ได้ — คัดเอาเฉพาะแถวบนสุด แล้วเลือกชุดตัวเลขซ้ายสุดที่ยาว
        ตั้งแต่ 2 หลักขึ้นไป (ไอคอนเหรียญกลายเป็นชุดเดี่ยวจึงถูกข้าม)"""
        import cv2
        g = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        H = g.shape[0]
        _t, bw = cv2.threshold(g, 170, 255, cv2.THRESH_BINARY)   # เลขเป็นตัวสว่างบนพื้นเข้ม
        num, _l, st, _c = cv2.connectedComponentsWithStats(bw, connectivity=8)
        cand = []
        for i in range(1, num):
            x, y, w, h, a = (int(st[i, k]) for k in
                             (cv2.CC_STAT_LEFT, cv2.CC_STAT_TOP, cv2.CC_STAT_WIDTH,
                              cv2.CC_STAT_HEIGHT, cv2.CC_STAT_AREA))
            if h < 8 or h > H * 0.85 or a < 12:
                continue
            if w > h * 1.15 or a < w * h * 0.18:
                continue                     # กว้างเกิน/โปร่งเกิน = ไอคอน ไม่ใช่ตัวเลข
            cand.append((x, y, w, h))
        if not cand:
            return bw, ([] if not all_runs else [])
        hs = sorted(c[3] for c in cand)
        mh = hs[len(hs) // 2]
        if strict:
            # โหมดเข้ม (ใช้ตอนอ่านเลขที่ปนกับตัวหนังสือ เช่น "Channel 15 (74)"):
            # ตัวเลขชุดเดียวกันสูงเท่ากันเป๊ะ — ตัวอักษรเล็กกว่า วงเล็บสูงกว่า
            # และตัดของที่ผอมเกินจะเป็นตัวเลข (ขีด/ตัว l) ออกด้วย
            cand = [c for c in cand
                    if 0.85 * mh <= c[3] <= 1.15 * mh and c[2] >= c[3] * 0.25]
        else:
            cand = [c for c in cand if 0.72 * mh <= c[3] <= 1.35 * mh]   # สูงไล่เลี่ยกัน
        if not cand:
            return bw, []
        rows = []
        for c in sorted(cand, key=lambda c: c[1] + c[3] / 2):
            cy = c[1] + c[3] / 2
            if rows and abs(cy - rows[-1][0]) <= mh * 0.6:
                rows[-1][1].append(c)
            else:
                rows.append([cy, [c]])
        row = sorted(rows[0][1], key=lambda c: c[0])                 # แถวบนสุด = แถบเงิน
        ws = sorted(c[2] for c in row)
        mw = ws[len(ws) // 2]
        # โหมดปกติ (ยอดเงิน) ต้องใจกว้าง เพราะลูกน้ำถูกกรองทิ้งแล้วเหลือช่องว่างกลางเลข
        # โหมดเข้ม (แถบแชนแนล) ไม่มีลูกน้ำ ใช้เกณฑ์แคบเพื่อแยก "15" ออกจาก "(74)"
        # (วัดจากจอจริง: ในเลขเดียวกันห่าง 1-5 px ข้ามกลุ่มห่าง 16 px, กว้างกลาง 12)
        gap_max = mw * (0.9 if strict else 1.6)
        runs, cur = [], [row[0]]
        for prev, c in zip(row, row[1:]):
            if c[0] - (prev[0] + prev[2]) > gap_max:                 # ห่างมาก = คนละชุด
                runs.append(cur)
                cur = [c]
            else:
                cur.append(c)
        runs.append(cur)
        if all_runs:
            return bw, runs
        multi = [r for r in runs if len(r) >= 2]
        return bw, (multi[0] if multi else max(runs, key=len))

    def _money_templates(self):
        """ต้นแบบเลข: ของที่ติดมากับโปรแกรม + ที่สอนเองในเครื่อง (ที่สอนเองทับของเดิม)"""
        import cv2
        import numpy as np
        cached = getattr(self, "_money_tpl_cache", None)
        if cached is not None:
            return cached
        out = {}
        for d, b64s in MONEY_TPL_B64.items():
            for b64 in (b64s if isinstance(b64s, (list, tuple)) else [b64s]):
                try:
                    buf = np.frombuffer(base64.b64decode(b64), np.uint8)
                    img = cv2.imdecode(buf, cv2.IMREAD_GRAYSCALE)
                    if img is not None:
                        out.setdefault(d, []).append(img)
                except Exception:
                    pass
        for d in "0123456789":
            p = os.path.join(MONEY_DIGITS_DIR, f"{d}.png")
            if os.path.exists(p):
                img = cv2.imread(p, cv2.IMREAD_GRAYSCALE)
                if img is not None:
                    if (img.shape[1], img.shape[0]) != self.MONEY_TPL_SIZE:
                        img = cv2.resize(img, self.MONEY_TPL_SIZE,
                                         interpolation=cv2.INTER_AREA)
                    out.setdefault(d, []).insert(0, img)   # ที่สอนเองไว้หน้าสุด
        self._money_tpl_cache = out
        return out

    def _read_digit_run(self, bw, boxes):
        """อ่านตัวเลขจาก blob ชุดหนึ่ง -> (จำนวน|None, คะแนนต่ำสุด) — ไม่ชัวร์คืน None"""
        import cv2
        tpl = self._money_templates()
        if not tpl or not boxes:
            return None, 0.0
        s, worst = "", 1.0
        for (x, y, w, h) in boxes:
            blob = cv2.resize(bw[y:y + h, x:x + w], self.MONEY_TPL_SIZE,
                              interpolation=cv2.INTER_AREA)
            scores = sorted(
                ((max(float(cv2.matchTemplate(blob, t, cv2.TM_CCOEFF_NORMED)[0, 0])
                      for t in lst), d)
                 for d, lst in tpl.items() if lst), reverse=True)
            if not scores:
                return None, 0.0
            bs, best = scores[0]
            second = scores[1][0] if len(scores) > 1 else -1.0
            if bs < self.MONEY_MIN_CONF or (bs - second) < self.MONEY_MIN_MARGIN:
                return None, max(0.0, bs)
            s += best
            worst = min(worst, bs)
        return (int(s) if s else None), worst

    def _read_channel_now(self):
        """อ่าน 'เลขแชนแนลที่อยู่ตอนนี้' จากมุมขวาบนของเกม -> int หรือ None

        แถบนั้นเขียนว่า `Channel 15 (74)` — ตัวหนังสือ el ท้ายคำและ (74) จำนวนคนก็ถูก
        ตัดเป็น blob ด้วย จึงไล่อ่านทีละกลุ่มจากซ้ายไปขวา แล้วเอากลุ่มแรกที่อ่านเป็น
        ตัวเลขได้ชัดเจน (ตัวอักษรจะไม่ผ่านเกณฑ์ความมั่นใจอยู่แล้ว)"""
        try:
            btn = self._channel_button()
            if btn is None:
                return None
            s = ui_scale()
            box = (int(btn[0] + 20 * s), int(btn[1] - 16 * s),
                   int(btn[0] + 170 * s), int(btn[1] + 16 * s))
            bw, runs = self._money_boxes(grab_bgr(box), all_runs=True,
                                         strict=True)
            for run in runs:
                if len(run) > 2:
                    continue          # แชนแนลมีไม่เกิน 2 หลัก — กลุ่มยาวกว่านั้นคือ (จำนวนคน)
                v, _c = self._read_digit_run(bw, run)
                if v is not None and 1 <= v <= 99:
                    return v
        except Exception:
            pass
        return None

    def _money_read(self, crop_bgr):
        """อ่านตัวเลขเงินจากภาพครอป -> (จำนวน|None, ความมั่นใจต่ำสุดต่อหลัก)

        เจอหลักที่คะแนนต่ำ (เช่นเลขที่ยังไม่มีต้นแบบ) = คืน None ทั้งก้อน —
        ยอมไม่รายงาน ดีกว่ารายงานเลขผิดแล้วเอาไปรวมยอด"""
        try:
            import cv2
            tpl = self._money_templates()
            if not tpl:
                return None, 0.0
            bw, boxes = self._money_boxes(crop_bgr)
            if not boxes:
                return None, 0.0
            s, worst = "", 1.0
            for (x, y, w, h) in boxes:
                blob = cv2.resize(bw[y:y + h, x:x + w], self.MONEY_TPL_SIZE,
                                  interpolation=cv2.INTER_AREA)
                # เลขเดียวกันมีต้นแบบหลายแบบ (คนละเครื่อง/คนละความละเอียด) — เอาแบบที่
                # ใกล้ที่สุดของเลขนั้นมาเป็นคะแนนของเลขนั้น
                scores = sorted(
                    ((max(float(cv2.matchTemplate(blob, t, cv2.TM_CCOEFF_NORMED)[0, 0])
                          for t in lst), d)
                     for d, lst in tpl.items() if lst), reverse=True)
                if not scores:
                    return None, 0.0
                bs, best = scores[0]
                second = scores[1][0] if len(scores) > 1 else -1.0
                # ตัวเลขในเกมสูงแค่ ~10 พิกเซล เลขบางคู่ (3/9, 5/6) หน้าตาใกล้กันมาก
                # ถ้าอันดับ 1 ไม่ทิ้งห่างอันดับ 2 ชัดเจน = เสี่ยงอ่านผิด -> ไม่เดา
                if bs < self.MONEY_MIN_CONF or (bs - second) < self.MONEY_MIN_MARGIN:
                    return None, max(0.0, bs)
                s += best
                worst = min(worst, bs)
            return (int(s) if s else None), worst
        except Exception:
            return None, 0.0

    def _money_learn(self, text):
        """สอนต้นแบบเลขจากภาพครอปล่าสุด: `!<ชื่อเครื่อง> สอนเงิน 123456`

        ต้องระบุชื่อเครื่องเสมอ — ยอดเงินแต่ละเครื่องไม่เท่ากัน ถ้าสั่งรวมทุกเครื่อง
        เครื่องอื่นจะเอาเลขของเราไปแปะทับภาพของมันเอง = ต้นแบบเพี้ยนทั้งเครื่อง"""
        if not getattr(self, "_dc_targeted", False):
            return ("⚠️ คำสั่งสอนเงินต้องเจาะจงเครื่อง ไม่งั้นเครื่องอื่นจะเรียนเลขผิด\n"
                    f"พิมพ์แบบนี้: `!{self._team_name()} สอนเงิน <ยอดของเครื่องนี้>`"), False
        digits = "".join(c for c in text if c.isdigit())
        crop = getattr(self, "_money_last_crop", None)
        if crop is None:
            return "⚠️ ยังไม่มีภาพให้สอน — สั่ง `!เช็คเงิน` ก่อน 1 ครั้ง แล้วค่อยสอน", False
        if not digits:
            return "รูปแบบ: `!สอนเงิน 123456` (พิมพ์เลขเงินที่เห็นในภาพล่าสุดให้ตรงเป๊ะ)", False
        try:
            import cv2
            bw, boxes = self._money_boxes(crop)
            if len(boxes) != len(digits):
                return (f"⚠️ ในภาพแยกตัวเลขได้ {len(boxes)} หลัก แต่พิมพ์มา {len(digits)} หลัก "
                        "— พิมพ์ยอดของเครื่องนี้ให้ตรงกับในภาพ (ไม่ต้องใส่ยอดเพชร)"), False
            os.makedirs(MONEY_DIGITS_DIR, exist_ok=True)
            saved = set()
            for (x, y, w, h), ch in zip(boxes, digits):
                cv2.imwrite(os.path.join(MONEY_DIGITS_DIR, f"{ch}.png"),
                            cv2.resize(bw[y:y + h, x:x + w], self.MONEY_TPL_SIZE,
                                       interpolation=cv2.INTER_AREA))
                saved.add(ch)
            self._money_tpl_cache = None            # โหลดต้นแบบใหม่รอบหน้า
            have = sorted(self._money_templates())
            miss = [d for d in "0123456789" if d not in have]
            ok, conf = self._money_read(crop)
            self.after(0, self._refresh_money_label)
            return (f"✅ สอนแล้ว {len(saved)} หลัก · ตอนนี้รู้จักเลข {''.join(have)}"
                    + (f" · ยังขาด {''.join(miss)}" if miss else " · ครบทุกตัวแล้ว")
                    + (f"\nลองอ่านภาพเดิมได้: **{ok:,}** (มั่นใจ {conf:.0%})"
                       if ok is not None else "\n⚠️ ยังอ่านภาพเดิมไม่ผ่าน — ลองสอนใหม่")), False
        except Exception as e:
            return f"⚠️ สอนไม่สำเร็จ: {str(e) or type(e).__name__}", False

    def _money_check(self):
        """เปิดกระเป๋า -> แคป -> อ่านเลข -> ปิด -> รายงานเข้าห้อง (แนบภาพเสมอ)"""
        me = f"🖥️ **{self._team_name()}** — "
        was_paused = self.relog_active.is_set()
        self.relog_active.set()          # ทุกลูป (คลิก/กดรัว/บัพ/เดิน/บอท) หยุดรอเอง
        crop = None
        try:
            time.sleep(2.0)              # ให้ลูปที่กำลังกดค้างปล่อยปุ่มจนนิ่งก่อน
            if not self._money_send_key(self._money_key_val()):
                self._dc_send(me + "⚠️ ไม่เจอหน้าต่างเกม — เช็คเงินไม่ได้")
                return
            time.sleep(1.2)              # รอกระเป๋าเปิดจนสุด
            crop = grab_bgr(self._money_region())
            self._money_send_key("esc")  # ปิดกระเป๋ากลับไปฟาร์มต่อ
        except Exception as e:
            self._dc_send(me + f"⚠️ เช็คเงินไม่สำเร็จ: {str(e) or type(e).__name__}")
            return
        finally:
            if not was_paused:
                self.relog_active.clear()
        if crop is None:
            return
        self._money_last_crop = crop
        amount, conf = self._money_read(crop)
        if amount is None:
            self._dc_send(me + "💰 นี่คือภาพเงินตอนนี้ (ยังอ่านเลขเองไม่ได้ — "
                               "พิมพ์ `!สอนเงิน <เลขที่เห็น>` ครั้งเดียว แล้วรอบหน้าจะอ่านให้เอง)",
                          crop)
        else:
            self._dc_send(me + f"💰 มีเงิน **{amount:,}**", crop)
            self._dc_send(f"{self.MONEY_TAG} {self._team_name()} | {amount}")
            self._money_round_start()

    # ---- รวมยอดจากทุกเครื่อง ----
    def _money_round_start(self):
        """เริ่มจับเวลารอบรวมยอด (ทุกเครื่องเริ่มพร้อมกันเพราะเห็นคำสั่งเดียวกัน)"""
        r = getattr(self, "_money_round", None)
        if r is None or time.time() - r["t0"] > self.MONEY_WAIT * 2:
            self._money_round = {"t0": time.time(), "vals": {}, "done": False}

    def _money_parse(self, text):
        """แกะบรรทัดยอดของเครื่องอื่น -> (ชื่อ, จำนวน) หรือ None"""
        if not text.startswith(self.MONEY_TAG):
            return None
        try:
            name, amt = text[len(self.MONEY_TAG):].split("|", 1)
            return name.strip(), int(amt.strip().replace(",", ""))
        except Exception:
            return None

    def _money_tick(self, msgs):
        """เก็บยอดจากข้อความในห้อง แล้วพอครบเวลาก็ให้เครื่องเดียวสรุปยอดรวม"""
        r = getattr(self, "_money_round", None)
        for _mid, _uid, _un, text in msgs:
            got = self._money_parse(text)
            if got:
                self._money_round_start()
                r = self._money_round
                r["vals"][got[0]] = got[1]
            elif text.startswith(self.MONEY_SUM_TAG) and r:
                r["done"] = True          # เครื่องอื่นสรุปไปแล้ว — เราไม่ต้องสรุปซ้ำ
        r = getattr(self, "_money_round", None)
        if not r or r["done"] or not r["vals"]:
            return
        if time.time() - r["t0"] < self.MONEY_WAIT:
            return
        # ตกลงกันเองว่าใครสรุป: เครื่องที่ชื่อมาก่อนตามตัวอักษร (ทุกเครื่องเห็นชุดเดียวกัน
        # จึงได้คำตอบเดียวกัน) — ไม่ต้องคุยกันเพิ่ม ไม่มีสรุปซ้ำซ้อน
        r["done"] = True
        if sorted(r["vals"])[0] != self._team_name():
            return
        rows = "\n".join(f"• {n}: {v:,}" for n, v in sorted(r["vals"].items()))
        total = sum(r["vals"].values())
        self._dc_send(f"{self.MONEY_SUM_TAG}\n💰 **ยอดเงินรวมทุกเครื่อง: {total:,}**\n"
                      f"{rows}\n_(รวมจาก {len(r['vals'])} เครื่อง)_")

    # ------------------------------------------------ แผงปุ่มกด (รีแอคชั่น) ----
    def _dc_req(self, method, path, body=None):
        """ยิง REST ไป Discord — คืน dict/list หรือ None (ไม่โยน exception ออกไป)"""
        url = self.DC_API + path
        data = json.dumps(body).encode("utf-8") if body is not None else None
        req = urllib.request.Request(url, data=data, headers=self._dc_headers(),
                                     method=method)
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                raw = r.read()
            return json.loads(raw.decode("utf-8")) if raw else {}
        except Exception:
            return None

    def _dc_panel_post(self):
        """โพสต์แผงปุ่มของเครื่องนี้ (ลบแผงเก่าทิ้งก่อน) แล้วติดอิโมจิให้ครบ"""
        cid = self.dc_channel.get().strip()
        if not cid:
            return None
        old = getattr(self, "_dc_panel_id", None)
        if old:
            self._dc_req("DELETE", f"/channels/{cid}/messages/{old}")
        lines = "   ".join(f"{e} {name}" for e, name in self.DC_PANEL)
        msg = self._dc_req("POST", f"/channels/{cid}/messages", {
            "content": f"🎛️ **แผงควบคุม — {self._team_name()}** · v{APP_VERSION}\n{lines}\n"
                       f"_แตะอิโมจิด้านล่างเพื่อสั่งงานเครื่องนี้_"})
        if not msg or "id" not in msg:
            return None
        self._dc_panel_id = msg["id"]
        self._dc_panel_seen = set()
        for e, _ in self.DC_PANEL:
            self._dc_req("PUT", f"/channels/{cid}/messages/{msg['id']}"
                                f"/reactions/{urllib.parse.quote(e)}/@me")
            time.sleep(0.35)      # เว้นจังหวะกัน rate limit ของ Discord
        return msg["id"]

    def _dc_panel_tick(self):
        """เช็คว่ามีใครแตะอิโมจิบนแผงของเครื่องนี้ไหม — มีก็ทำคำสั่งนั้นแล้วโพสต์แผงใหม่

        ขอข้อความเดียวต่อรอบ (ดู count ของแต่ละอิโมจิ) ถึงจะยิงถามรายชื่อคนแตะ
        — ประหยัดคำขอ ไม่ชน rate limit ตอนเปิดหลายเครื่องพร้อมกัน"""
        pid = getattr(self, "_dc_panel_id", None)
        cid = self.dc_channel.get().strip()
        if not pid or not cid:
            return
        msg = self._dc_req("GET", f"/channels/{cid}/messages/{pid}")
        if msg is None:
            self._dc_panel_id = None      # แผงโดนลบ/หาไม่เจอ — เลิกเฝ้า
            return
        for r in msg.get("reactions") or []:
            name = (r.get("emoji") or {}).get("name")
            if r.get("count", 0) < 2:
                continue                  # มีแต่ของบอทเอง = ยังไม่มีใครแตะ
            cmd = dict(self.DC_PANEL).get(name)
            if not cmd:
                continue
            users = self._dc_req("GET", f"/channels/{cid}/messages/{pid}"
                                        f"/reactions/{urllib.parse.quote(name)}?limit=10")
            tapper = next((u for u in (users or [])
                           if not u.get("bot") and self._dc_allowed(u.get("id"))), None)
            if tapper is None:
                continue
            me = f"🖥️ **{self._team_name()}** — "
            try:
                reply, want_shot = self._dc_handle("!" + cmd)
            except Exception as e:
                reply, want_shot = f"⚠️ ทำคำสั่งไม่สำเร็จ: {str(e) or type(e).__name__}", False
            frame = None
            if want_shot:
                try:
                    frame = grab_bgr((0, 0, self.winfo_screenwidth(),
                                      self.winfo_screenheight()))
                except Exception:
                    frame = None
            self._dc_send(me + (reply or "✅"), frame)
            # ไม่มีสิทธิ์ "จัดการข้อความ" ก็ลบรีแอคชั่นคนอื่นไม่ได้ — โพสต์แผงใหม่แทน
            # (ได้ผลพลอยได้: แผงลอยอยู่ล่างสุดของห้องเสมอ กดต่อได้ทันทีบนมือถือ)
            self._dc_panel_post()
            return

    def _dc_update(self):
        """อัพเดทตัวเองตามคำสั่งจากห้อง Discord — เสร็จแล้วโปรแกรมรีสตาร์ทกลับมาเอง"""
        me = f"🖥️ **{self._team_name()}** — "
        try:
            info = fetch_update_info()
        except Exception as e:
            self._dc_send(me + f"⚠️ เช็คอัพเดทไม่ได้: {str(e) or type(e).__name__}")
            return
        if not info:
            self._dc_send(me + f"✅ เป็นเวอร์ชันล่าสุดอยู่แล้ว (v{APP_VERSION})")
            return
        self._dc_send(me + f"⬇️ กำลังอัพเดท v{APP_VERSION} → v{info['version']} — "
                           "เสร็จแล้วโปรแกรมเปิดกลับมาเอง")
        try:
            if getattr(sys, "frozen", False):
                self._update_exe(info)
            else:
                self._update_source(info)
        except Exception as e:
            self._dc_send(me + f"⚠️ อัพเดทไม่สำเร็จ: {str(e) or type(e).__name__} — "
                               "ใช้เวอร์ชันเดิมต่อไปก่อน")

    def _dc_set_game(self, arg):
        """ตั้งเซิฟ/แชนแนล/ช่องตัวละครจากคำสั่งเดียว — ใช้สั่งพร้อมกันทุกเครื่องในห้อง

        ตายแล้วระบบล็อกอินกลับจะพาไปตามค่านี้ ไม่ต้องไล่ตั้งทีละเครื่องอีก"""
        parts = arg.split()
        if not parts:
            return ("รูปแบบ: `!ตั้งเกม <เซิฟ> <แชนแนล> <ตัวละคร>` เช่น `!ตั้งเกม sea 5 ล่าสุด`\n"
                    "เซิฟ: sea/oce/eu/na/sa · แชนแนล: 1-20 หรือ `-` (ไม่เปลี่ยน) · "
                    "ตัวละคร: 1-8 หรือ `ล่าสุด`"), False
        key = parts[0].lower()
        sidx = next((i for i, s in enumerate(SERVERS) if key in s.lower()), None)
        if sidx is None:
            return f"❓ ไม่รู้จักเซิฟ '{parts[0]}' — ใช้ sea / oce / eu / na / sa", False
        changed = [f"เซิฟ {SERVERS[sidx]}"]
        self.after(0, lambda: (self.relog_server.set(SERVERS[sidx]),
                               self._pick_server_name(SERVERS[sidx])))
        if len(parts) >= 2 and parts[1] not in ("-", "ไม่เปลี่ยน"):
            if not (parts[1].isdigit() and parts[1] in CHANNELS):
                return f"❓ แชนแนล '{parts[1]}' ไม่ถูก — ใช้ 1-{CHANNELS[-1]} หรือ `-`", False
            ch = parts[1]
            self.after(0, lambda: (self.relog_channel.set(ch), self._save_config()))
            changed.append(f"แชนแนล {ch}")
        if len(parts) >= 3:
            c = parts[2].lower()
            if c in ("ล่าสุด", "last", "-"):
                self._relog_char_idx = -1
                changed.append("ตัวละคร: ตัวล่าสุดที่เล่น")
            elif c.isdigit() and 1 <= int(c) <= 8:
                self._relog_char_idx = int(c) - 1
                changed.append(f"ตัวละคร: ช่องที่ {int(c)}")
            else:
                return f"❓ ตัวละคร '{parts[2]}' ไม่ถูก — ใช้ 1-8 หรือ `ล่าสุด`", False
            self.after(0, lambda: (self._refresh_login_char_label(), self._save_config()))
        return "⚙️ ตั้งแล้ว: " + " · ".join(changed) + " — ตาย/หลุดเมื่อไหร่จะกลับมาตามนี้", False

    def _dc_route(self, text):
        """คัดคำสั่งตามชื่อเครื่อง: คืนข้อความคำสั่งที่ควรทำ หรือ None = ของเครื่องอื่น

        `!ชื่อเครื่อง คำสั่ง` — ตรงชื่อเรา: ตัดชื่อออกแล้วทำ / ตรงชื่อเครื่องอื่นในทีม: เงียบไว้
        ไม่ตรงชื่อใครเลย = คำสั่งรวม ทุกเครื่องทำพร้อมกัน"""
        body = text.strip().lstrip("!/ ")
        first = body.split(" ", 1)[0].strip().lower()
        if not first:
            return text
        mine = self._team_name().strip().lower()
        if first == mine:
            rest = body.split(" ", 1)[1].strip() if " " in body else ""
            self._dc_targeted = True     # เจาะจงเครื่องนี้ (คำสั่งบางอย่างบังคับให้ต้องเจาะจง)
            return "!" + (rest or "ช่วย")
        if first in {n.strip().lower() for n in self._team}:
            return None
        self._dc_targeted = False
        return text

    def _dc_relog(self):
        cfg = {"hwnd": None}
        try:
            ok = self._relog_logout_do(cfg, self.revive_running if
                                       self.revive_running.is_set() else threading.Event(),
                                       lambda t, c=None: self._push_mini_log(t))
        except Exception as e:
            ok = False
            self._dc_send(f"⚠️ ล็อกอินกลับไม่สำเร็จ: {str(e) or type(e).__name__}")
        self._dc_send("✅ กลับเข้าเกมแล้ว" if ok else "⚠️ ล็อกอินกลับไม่สำเร็จ")

    def _dc_switch_ch(self, idx):
        ok = self.switch_channel(idx, lambda t, c=None: self._push_mini_log(t))
        self._dc_send("✅ สลับแชนแนลแล้ว" if ok else "⚠️ สลับแชนแนลไม่สำเร็จ")

    def _dc_loop(self):
        """คอยอ่านคำสั่งในห้อง Discord แล้วทำตาม (รันเป็นเธรดพื้นหลัง)"""
        self._dc_send("🤖 บอทพร้อมรับคำสั่งแล้ว — พิมพ์ `!ช่วย` ดูคำสั่ง หรือ `!แผง` เอาปุ่มกด")
        self._dc_panel_post()          # วางแผงปุ่มให้เลยตั้งแต่เปิดบอท
        fails = 0
        while self.dc_on.get():
            time.sleep(self.DC_POLL)
            try:
                msgs = self._dc_fetch()
                fails = 0
                self._dc_panel_tick()      # มีใครแตะปุ่มบนแผงไหม
                self._money_tick(msgs)     # เก็บยอดเงินจากเครื่องอื่น + สรุปยอดรวม
                if bool(self.dc_team.get()):
                    self._team_tick(msgs)
            except Exception as e:
                fails += 1
                if fails == 3:
                    self._push_mini_log(f"⚠️ บอท Discord อ่านข้อความไม่ได้: "
                                        f"{str(e) or type(e).__name__}")
                continue
            for _mid, uid, uname, text in msgs:
                if not text.startswith(("!", "/")):
                    continue
                if not self._dc_allowed(uid):
                    self._dc_send(f"⛔ ไม่รับคำสั่งจาก {uname} (ตั้งรับเฉพาะเจ้าของเครื่อง)")
                    continue
                text = self._dc_route(text)
                if text is None:
                    continue        # คำสั่งเจาะจงเครื่องอื่น — เครื่องนั้นตอบเอง
                me = f"🖥️ **{self._team_name()}** — "
                try:
                    reply, want_shot = self._dc_handle(text)
                except Exception as e:
                    reply, want_shot = f"⚠️ ทำคำสั่งไม่สำเร็จ: {str(e) or type(e).__name__}", False
                if reply is None:
                    self._dc_send(me + "❓ ไม่รู้จักคำสั่งนี้ — พิมพ์ `!ช่วย` ดูรายการคำสั่ง")
                    continue
                frame = None
                if want_shot:
                    try:
                        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
                        frame = grab_bgr((0, 0, sw, sh))
                    except Exception:
                        frame = None
                self._dc_send(me + reply, frame)

    # ---- 🔗 เชื่อมหลายเครื่องผ่านห้อง Discord (ไม่ต้องเปิดพอร์ต/หา IP) ----
    TEAM_TAG = "[EM]"       # ขึ้นต้นข้อความสถานะ ใช้แยกจากข้อความคนคุยกัน
    TEAM_EVERY = 60.0       # ค่าเริ่มต้นถ้าอ่านช่องตั้งเวลาไม่ได้ (วินาที)
    TEAM_STALE = 240.0      # ไม่ได้ข่าวจากเครื่องอื่นนานเท่านี้ = ถือว่าเงียบไปแล้ว

    def _team_every_secs(self):
        """ระยะเวลารายงานสถานะทีมเข้าห้อง (วินาที) — 0 = ไม่รายงานเอง"""
        try:
            mins = float(self.team_mins.get())
        except (ValueError, AttributeError, tk.TclError):
            return self.TEAM_EVERY
        if mins <= 0:
            return 0.0
        return max(30.0, mins * 60.0)      # ต่ำกว่า 30 วิ ถี่เกินจน Discord จำกัดคำขอ

    def _team_stale_secs(self):
        """ตั้งรายงานห่าง = ต้องรอเครื่องอื่นนานขึ้นด้วย ไม่งั้นขึ้นว่าเงียบทั้งที่ปกติ"""
        every = self._team_every_secs()
        return max(self.TEAM_STALE, every * 2.5) if every else self.TEAM_STALE

    def _team_name(self):
        n = self.dc_node.get().strip() if hasattr(self, "dc_node") else ""
        return n or "เครื่องนี้"

    def _team_status_line(self):
        """สถานะย่อของเครื่องนี้ 1 บรรทัด — ให้เครื่องอื่นอ่านแล้วรู้ว่าเราเป็นยังไง"""
        v = self._health_vitals()
        where = ("ในเกม" if v["in_game"] else ("เกมปิด" if not v["win"] else "นอกเกม"))
        hp = f"{v['hp']:.0f}%" if v["hp"] is not None else "?"
        on = self._active_funcs()
        ch = self._read_channel_now() if v["in_game"] else None
        where = f"{where} ch{ch}" if ch else where
        return (f"{self.TEAM_TAG} {self._team_name()} | {where} | เลือด {hp} | "
                f"ทำงาน: {'+'.join(on) if on else 'ว่าง'}")

    def _team_parse(self, text):
        """แกะข้อความสถานะของเครื่องอื่น -> (ชื่อ, ที่อยู่, เลือด, งาน) หรือ None"""
        if not text.startswith(self.TEAM_TAG):
            return None
        parts = [p.strip() for p in text[len(self.TEAM_TAG):].split("|")]
        if len(parts) < 4:
            return None
        return parts[0], parts[1], parts[2], parts[3]

    def _team_review(self):
        """ดูสถานะเพื่อนร่วมทีมแล้วประเมินว่าควรทำอะไร -> ข้อความเตือน (หรือ None)"""
        now = time.time()
        live = {k: v for k, v in self._team.items() if now - v["t"] < self._team_stale_secs()}
        if not live:
            return None
        warn = []
        for name, st in live.items():
            if "เกมปิด" in st["where"]:
                warn.append(f"❌ {name} เกมปิดอยู่ — ต้องเปิดเกมใหม่")
            elif "นอกเกม" in st["where"]:
                warn.append(f"⚠️ {name} หลุดออกนอกเกม (ค้างหน้าเมนู?)")
            elif st["hp"] not in ("?",) and st["hp"].rstrip("%").isdigit()                     and int(st["hp"].rstrip("%")) <= 1:
                warn.append(f"☠️ {name} เลือดหมด — ยังไม่ได้เกิดใหม่")
            elif st["job"] == "ว่าง":
                warn.append(f"💤 {name} ไม่ได้เปิดฟังก์ชันอะไรเลย")
        return "\n".join(warn) if warn else None

    def _team_tick(self, msgs):
        """เรียกจากลูปบอท Discord ทุกครั้งที่ดึงข้อความใหม่มา"""
        for _mid, _uid, _uname, text in msgs:
            got = self._team_parse(text)
            if not got:
                continue
            name, where, hp, job = got
            if name == self._team_name():
                continue                      # ข้อความของเราเอง
            self._team[name] = {"where": where, "hp": hp, "job": job.replace("ทำงาน:", "").strip(),
                                "t": time.time()}
            self.after(0, self._refresh_team_label)
        every = self._team_every_secs()
        if every and time.time() >= self._team_next:
            self._team_next = time.time() + every
            self._dc_send(self._team_status_line())
            warn = self._team_review()
            if warn:
                self._dc_send("🤝 ตรวจทีมแล้วเจอปัญหา:\n" + warn)

    def _refresh_team_label(self):
        now = time.time()
        rows = [f"• {n}: {v['where']} เลือด {v['hp']} ({v['job']})"
                for n, v in self._team.items() if now - v["t"] < self._team_stale_secs()]
        self.team_label.configure(
            text=("เครื่องอื่นในทีม:\n" + "\n".join(rows)) if rows
            else "ยังไม่เห็นเครื่องอื่นในห้องนี้ (เปิดบอท Discord ที่อีกเครื่องด้วย)",
            text_color=GREEN if rows else "#888888")

    def _toggle_dc_bot(self):
        if self.dc_on.get():
            if not self.dc_token.get().strip() or not self.dc_channel.get().strip():
                self.dc_on.deselect()
                self.dc_label.configure(text="⚠️ ต้องใส่ Bot Token และ Channel ID ก่อน",
                                        text_color=ORANGE)
                return
            if getattr(self, "_dc_thread", None) is not None and self._dc_thread.is_alive():
                return
            self._dc_last = None
            self._dc_thread = threading.Thread(target=self._dc_loop, daemon=True)
            self._dc_thread.start()
            self.dc_label.configure(text="🤖 รับคำสั่งจาก Discord อยู่ — พิมพ์ !ช่วย ในห้องนั้น",
                                    text_color=GREEN)
        else:
            self.dc_label.configure(text="ปิดอยู่", text_color="#888888")
        self._save_config()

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
        wst = {}   # ตัวนับของระบบเฝ้าหลุดเซิฟ/เกมหาย (นับข้ามรอบ)
        errs = 0   # จำนวนรอบที่สะดุดติดกัน (แคปจอไม่ได้ ฯลฯ)
        stop_msg = None
        while self.revive_running.is_set():
            # กันทั้งลูปตายเพราะสะดุดรอบเดียว: ห่อทีละรอบ สะดุดก็ข้ามไปรอบหน้า
            # (เดิมห่อทั้งลูป — แคปจอพลาดครั้งเดียวตอนจอล็อก = ระบบดับเงียบทั้งคืน)
            try:
                now = time.time()
                if wst.get("retry_at") and now >= wst["retry_at"]:
                    # ถึงเวลาลองกู้เกมใหม่ — ปลดธงพักให้ระบบตรวจกลับมาทำงาน
                    wst["retry_at"] = 0
                    self.relog_active.clear()
                    self._relog_busy.clear()
                    self.walk_paused.clear()
                if now < wst.get("retry_at", 0):
                    # กำลังรอลองกู้เกมใหม่ — ระบบอื่นพักอยู่ (relog_active ค้างไว้)
                    left = int(wst["retry_at"] - now)
                    self._set_revive_status(
                        f"⏳ กู้เกมไม่สำเร็จ (ครั้งที่ {wst.get('fail', 0)}) — "
                        f"รออีก {left} วิ แล้วลองใหม่", ORANGE)
                elif find_respawn_button(grab_bgr((0, 0, sw, sh))) is not None \
                        and self._confirm_dead():
                    death_times[:] = [t for t in death_times if now - t < 60]
                    death_times.append(now)
                    if len(death_times) >= 5:
                        stop_msg = ("🛑 ตายซ้ำถี่เกินไป (5 ครั้ง/นาที) — "
                                    "จุดฟาร์มอันตรายไป? หยุดเฝ้าแล้ว")
                        break
                    ok = self._revive_do(cfg)
                    if ok is False:
                        # ล็อกอินกลับล้ม — ตั้งคิวลองใหม่แบบเว้นระยะ "ที่นี่" เอง
                        # (flow เดิมหวังพึ่งสาขา _watch_disconnect แต่สาขานั้นถูกกั้น
                        #  ด้วย relog_active ที่เพิ่งตั้งไป = ไม่มีใครตั้ง retry เลย
                        #  บอทจึงรีลองรัวๆ ไม่เว้น 60 วิ หรือถ้าหลุดไปหน้าเมนูแล้ว
                        #  ก็ค้างสถานะ "ยังไม่ตาย" ถาวร — หลักฐาน: stuck_shots
                        #  17 ใบใน 3 นาที 2026-07-30)
                        if not self._retry_later(wst, "ล็อกอินกลับไม่สำเร็จ"):
                            break   # _retry_later แจ้งเตือน+หยุดทุกระบบให้แล้ว
                    # ตั้งใจไม่ล้าง death_times ตอนสำเร็จ — เดิมล้างทุกครั้งทำให้กันชน
                    # "เกิดปุ๊บโดนรุมตายปั๊บวนไม่จบ" (5 ครั้ง/นาที) ไม่มีวันทำงานจริง
                elif (bool(self.autoopen_on.get()) and not self.relog_active.is_set()
                        and not self._login_busy.is_set()
                        and not self._watch_disconnect(cfg, wst)):
                    stop_msg = ("🛑 กู้เกมกลับไม่สำเร็จหลายครั้งติดกัน — หยุดเฝ้าแล้ว "
                                "(เกมปิด/เซิฟล่มนาน?)")
                    break
                elif self._revive_home is None:
                    self._set_revive_status(
                        "👀 เฝ้าอยู่ — ยังไม่มาร์คจุดฟาร์ม (ตายจะเกิดใหม่แต่ไม่เดินกลับ)", ORANGE)
                else:
                    self._set_revive_status("👀 เฝ้าอยู่ — ตัวละครยังไม่ตาย", GREEN)
                errs = 0
            except Exception as e:
                errs += 1
                msg = str(e) or type(e).__name__
                self._set_revive_status(
                    f"⚠️ สะดุดชั่วคราว {errs}/15 ({msg}) — ยังเฝ้าต่ออยู่", ORANGE)
                if errs >= 15:   # สะดุดติดกันนานจริง (จอดับ/เกมปิด) ค่อยยอมหยุด
                    stop_msg = f"🛑 แคปหน้าจอไม่ได้ติดกัน 15 ครั้ง ({msg}) — หยุดเฝ้าแล้ว"
                    break
                self._sleep_unless_stopped(self.revive_running, 2.0)
            # สแกนถี่ขึ้น (เดิม 1.0 วิ) — ผู้ใช้บอกว่ากว่าจะรู้ว่าตายช้าเกินไป
            self._sleep_unless_stopped(self.revive_running, 0.35)
        if wst.get("retry_at"):
            # จบลูปทั้งที่ยังพักรอกู้อยู่ — ปลดธงพักคืน ไม่งั้นเดิน/กดรัว/บัพค้างถาวร
            self.relog_active.clear()
            self._relog_busy.clear()
            self.walk_paused.clear()
        if stop_msg:
            # หยุดเองเมื่อไหร่ต้องบอกให้รู้เสมอ — ทั้งบนจอ, Discord และ log ในโปรแกรม
            self._set_revive_status(stop_msg, RED)
            self._push_mini_log(stop_msg)
            self._notify(stop_msg)
        self.revive_running.clear()
        self.after(0, self._update_revive_ui)

    def _confirm_dead(self):
        """ยืนยันว่า 'ตายจริง' ก่อนสั่งเกิดใหม่/ล็อกอินกลับ

        เห็นปุ่มเกิดใหม่อย่างเดียวเชื่อไม่ได้ — เอฟเฟกต์สกิลสีฟ้าสว่างกลางจอ (สาย
        Wizard: Ice/Chain Lightning) เข้าเกณฑ์เดียวกันได้ ทำให้บอทเข้าใจว่าตายทั้งที่
        ยังเล่นอยู่ แล้วออกจากระบบทิ้งกลางคัน (ผู้ใช้เจอจริง 2026-07-28)
        จึงยืนยัน 2 ชั้น: (1) เลือดหมดจริง หรือ (2) เห็นปุ่มค้างอยู่จริงอีก 0.6 วิ
        (เอฟเฟกต์สกิลแวบเดียวก็หาย ปุ่มจริงค้างจนกว่าจะกด)"""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        try:
            wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
            origin = window_origin(wins[0][0]) if wins else (0, 0)
            bar = find_hp_bar(origin)
            if bar is not None and hp_green_width(grab_bgr(bar)) <= 0:
                return True   # เลือดหมด = ตายจริงแน่นอน
        except Exception:
            pass
        time.sleep(0.35)   # รอสั้นลง (เดิม 0.6) — พอกันเอฟเฟกต์สกิลแวบเดียวแล้ว
        try:
            return find_respawn_button(grab_bgr((0, 0, sw, sh))) is not None
        except Exception:
            return False

    def _relog_do(self, cfg, rev, st):
        """ใช้บั๊กเกิดจุดเดิม: ตายแล้วไม่กดเกิดใหม่ — ปิดเกมทันที เปิดใหม่ เล่นมาโครล็อกอิน

        เซิฟยังไม่ทันบันทึกการตาย พอล็อกอินกลับเข้าตัวละครเดิมจะเกิดจุดเดิมเลือดเต็ม
        คืน True เมื่อกลับเข้าเกมสำเร็จ (เห็นแผนที่ย่อ), False เมื่อล้มเหลว"""
        title = self.bg_title.get().strip() or "SpiritVale"
        wins = find_game_windows(title)
        hwnd = wins[0][0] if wins else cfg.get("hwnd")
        exe = get_hwnd_exe(hwnd) if hwnd else None
        if exe:
            # จำ path จากหน้าต่างจริงใส่ช่องไว้ (รอบหน้าเกมปิดไปแล้วจะได้ยังเปิดถูก)
            self.after(0, lambda p=exe: (self.relog_exe.delete(0, tk.END),
                                         self.relog_exe.insert(0, p)))
        else:
            exe = self.relog_exe.get().strip()
        if not exe or not os.path.isfile(exe):
            st("⚠️ ไม่รู้ path ไฟล์เกม — เปิดเกมแล้วกด 🔍 ดึงจากเกมที่เปิดอยู่ ก่อน", RED)
            return False
        self.relog_active.set()   # บอกบัพ/ฮีล/เดิน: พักก่อน ห้ามกดปุ่มระหว่างออก-เข้าเกม
        self._relog_busy.set()
        self.walk_paused.set()
        try:
            # 1) ปิดเกมทันที — ต้องเร็ว ก่อนเซิฟบันทึกว่าตาย
            st("🔌 ตายแล้ว — ปิดเกมทันที (ใช้บั๊กเกิดจุดเดิมเลือดเต็ม)", ORANGE)
            if hwnd:
                kill_hwnd_process(hwnd)
            for _ in range(20):   # รอหน้าต่างเกมหายจริง (สูงสุด ~10 วิ)
                if not find_game_windows(title):
                    break
                time.sleep(0.5)
            self._sleep_unless_stopped(rev, 2.0)   # เว้นจังหวะให้เซิฟรับรู้ว่าหลุด
            if not rev.is_set():
                return False
            # 2) เปิดเกมใหม่ รอหน้าต่างขึ้น
            st("🚀 เปิดเกมใหม่ — รอหน้าต่างเกมขึ้น...", ORANGE)
            try:
                subprocess.Popen([exe], cwd=os.path.dirname(exe) or None)
            except OSError as e:
                st(f"⚠️ เปิดเกมไม่ได้: {e}", RED)
                return False
            new_hwnd = None
            deadline = time.time() + self._relog_wait_val()
            while rev.is_set() and time.time() < deadline:
                wins = find_game_windows(title)
                if wins:
                    new_hwnd = wins[0][0]
                    break
                time.sleep(1.0)
            if not new_hwnd:
                st("⚠️ รอจนหมดเวลาแล้วหน้าต่างเกมก็ไม่ขึ้น", RED)
                return False
            cfg["hwnd"] = new_hwnd   # dict ใบเดียวกับที่โหมดฟาร์มถือ — อัปเดตถึงกัน
            pre = self._relog_pre_val()
            st(f"⏳ เกมเปิดแล้ว — รอหน้าแรกโหลด {pre} วิ ก่อนเล่นมาโครล็อกอิน", ORANGE)
            self._sleep_unless_stopped(rev, pre)
            # 3) เล่นมาโครล็อกอิน (เลือกเซิฟ Asia → ตัวละคร → เข้าเกม) — โหลดช้าคลิกหลุดก็ลองซ้ำ
            region = cfg["region"]
            for attempt in range(1, 4):
                if not rev.is_set():
                    return False
                st(f"🖱 เล่นมาโครล็อกอิน (เลือกเซิฟ+ตัวละคร) รอบ {attempt}/3", ORANGE)
                focus_window(new_hwnd)
                time.sleep(0.3)
                self._play_events(self._relog_macro, rev.is_set)
                deadline = time.time() + 25   # รอจนเห็นแผนที่ย่อ = เข้าเกมแล้วจริง
                while rev.is_set() and time.time() < deadline:
                    if minimap_visible(grab_bgr(region)):
                        st("✅ กลับเข้าเกมแล้ว — เกิดจุดเดิม เลือดเต็ม", GREEN)
                        time.sleep(1.0)
                        return True
                    time.sleep(1.0)
            st("⚠️ เล่นมาโครล็อกอิน 3 รอบแล้วยังไม่เข้าเกม (จอโหลดช้า/มาโครคลิกพลาด?)", RED)
            return False
        finally:
            self.relog_active.clear()
            self._relog_busy.clear()
            self.walk_paused.clear()   # ขอพักไว้ตอนเริ่ม — คืนให้เดินออโต้ทำงานต่อ

    # -------- ล็อกอินกลับอัตโนมัติ: ออกจากระบบแบบไม่ปิดเกม + เปิดเกมใหม่เมื่อหลุด --------
    def _login_click(self, x, y, dodge_ms=4000):
        """คลิกซ้ายด้วยเม้าส์จริงที่พิกัดจอ (หน้าเมนู/ล็อกอินต้องคลิกจริง คลิกจำลองไม่ติด)"""
        self._dodge_own_window(x, y, dodge_ms)
        self.mouse_ctl.position = (int(x), int(y))
        time.sleep(0.15)
        self.mouse_ctl.click(Button.left, 1)

    def _post_relog_burst(self):
        """เพิ่งเกิดกลางดงมอน — รีบฮีล+บัพให้ 1 รอบทันที ก่อนลูปปกติจะหมุนมาถึง

        ผู้ใช้ชี้ 2026-07-31: เกิดจุดเดิม = กลางดงมอนสเตอร์ ถ้ารอคิวบัพปกติ
        (ทีละตัว + ยืนยันไอคอน 1.4 วิ/ตัว) ตายซ้ำก่อนบัพครบ  รอบด่วนนี้กดเลย
        ไม่รอยืนยัน — ลูปบัพปกติจะตามเก็บตกตัวที่ไม่ติดเองทีหลัง  กดตอนที่
        กดรัวยังพักอยู่ (relog_active ยังไม่เคลียร์) ปุ่มบัพเลยไม่ถูกกลืน"""
        try:
            did = []
            # ฮีลก่อน — เอาชีวิตรอดเป็นอันดับแรก
            if self.heal_running.is_set():
                for r in (self._heal_row_values() or []):
                    self._press_token(r.get("key"), None)
                    time.sleep(0.25)
                    did.append("ฮีล")
            # แล้วไล่บัพทุกช่องที่ติ๊กใช้ (บัพหลักก่อน)
            if self.buff_running.is_set():
                rows = []
                for row in self.buff_rows:
                    try:
                        if row["enabled"].get() and row["key"].get().strip():
                            rows.append((bool(row["main"].get()),
                                         row["key"].get().strip().lower()))
                    except Exception:
                        continue
                for _is_main, key in sorted(rows, key=lambda t: not t[0]):
                    self._press_token(key, None)
                    time.sleep(0.45)
                    did.append(key)
            if did:
                self._push_mini_log(f"⚡ เกิดกลางดงมอน — ฮีล+บัพด่วน 1 รอบ ({len(did)} ปุ่ม) "
                                    "แล้วปล่อยกดรัวต่อทันที")
        except Exception:
            pass

    def _mouse_wiggle(self):
        """ขยับเมาส์สั้นๆ ให้เกมสลับกลับ 'โหมดเมาส์/คีย์บอร์ด' ก่อนกด Esc

        เกมจำโหมดจากอุปกรณ์ล่าสุด: บอทเล่นด้วยจอยจำลอง -> โหมดจอย -> เมิน Esc
        ทั้งแผง (ต้นเหตุตัวละครนอนตายทั้งคืน 2026-07-30) วัดจริง 2026-07-31:
        ขยับเมาส์ 5 จังหวะสั้นๆ แล้ว Esc กลับมาเปิดเมนูติดทันที — ขยับกลางจอ
        เหนือป๊อปอัพตาย (แค่เลื่อน ไม่คลิก จึงไม่ไปโดนปุ่มอะไร)"""
        try:
            cx, cy = self.winfo_screenwidth() // 2, self.winfo_screenheight() // 2
            for dx, dy in ((0, 0), (24, 18), (0, 36), (-24, 18), (0, 0)):
                self.mouse_ctl.position = (cx + dx, cy + dy)
                time.sleep(0.06)
            time.sleep(0.4)
        except Exception:
            pass

    def _dodge_own_window(self, x, y, restore_ms=4000):
        """หน้าต่างโปรแกรม (topmost) ทับจุดที่จะคลิกอยู่ไหม — ทับก็ขยับหลบชั่วคราว

        เจอจริง 2026-07-31: หน้าต่างโปรแกรมวางทับไอคอน ⚙️ มุมขวาล่างของเกมพอดี
        คลิกเลยโดนหน้าต่างตัวเองแทนปุ่มของเกม (topmost บังตลอด) — ย้ายไปฝั่งตรงข้าม
        ของจุดที่จะคลิกแป๊บนึงแล้วกลับที่เดิมเอง"""
        try:
            wx, wy = self.winfo_rootx(), self.winfo_rooty()
            ww, wh = self.winfo_width(), self.winfo_height()
            if not (wx - 8 <= x <= wx + ww + 8 and wy - 8 <= y <= wy + wh + 8):
                return
            if getattr(self, "_dodge_orig", None) is None:
                self._dodge_orig = (wx, wy)
            sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
            nx = 8 if x > sw / 2 else max(8, sw - ww - 8)
            ny = 8 if y > sh / 2 else max(8, sh - wh - 48)
            self.after(0, lambda: self.geometry(f"+{nx}+{ny}"))

            def restore():
                pos = getattr(self, "_dodge_orig", None)
                if pos is not None:
                    self._dodge_orig = None
                    self.geometry(f"+{pos[0]}+{pos[1]}")
            self.after(restore_ms, restore)
            time.sleep(0.5)   # รอหน้าต่างขยับพ้นก่อนค่อยคลิก
        except Exception:
            pass

    def _wait_login_cue(self, name, rev, timeout, threshold=0.75):
        """รอจนเห็นภาพ cue บนจอ -> (x, y) กลาง cue หรือ None (หมดเวลา/ถูกสั่งหยุด)"""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        deadline = time.time() + timeout
        while rev.is_set() and time.time() < deadline:
            hit = find_cue_any(grab_bgr((0, 0, sw, sh)), name, threshold)
            if hit:
                return hit[0], hit[1]
            time.sleep(1.0)
        return None

    def _login_pick_char_row(self, rev, st):
        """อยู่หน้าเลือกตัวละคร: คลิกช่องตัวละครที่ล็อคไว้ (เทียบภาพชื่อก่อน พลาดค่อยใช้เลขช่อง)"""
        idx = self._relog_char_idx
        if idx is None or idx < 0:
            return   # ไม่ได้ล็อค — เกมเลือกตัวล่าสุดที่เล่นให้อยู่แล้ว
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        tpl = None
        try:
            import numpy as np
            from PIL import Image
            img = Image.open(LOGIN_CHAR_FILE).convert("RGB")
            tpl = np.array(img)[:, :, ::-1].copy()
        except Exception:
            pass
        if tpl is not None:
            # เทียบภาพชื่อในแถบรายชื่อฝั่งซ้าย — ทนต่อการเพิ่ม/ลบตัวละครจนลำดับช่องเลื่อน
            hit = find_cue(grab_bgr((0, 0, int(sw * 0.26), sh)), tpl, 0.70)
            if hit:
                self._login_click(hit[0], hit[1])
                time.sleep(0.8)
                return
            st(f"⚠️ ไม่เจอชื่อตัวละครที่ล็อคไว้บนจอ — คลิกช่องที่ {idx + 1} ตามเดิมแทน", ORANGE)
        x1, y1, x2, y2 = char_row_box(idx, sw, sh)
        self._login_click((x1 + x2) // 2, (y1 + y2) // 2)
        time.sleep(0.8)

    def _login_char_screen_to_game(self, rev, st, load_secs=45):
        """หน้าเลือกตัวละคร -> เข้าเกม: เลือกตัวละครที่ล็อค -> เล่นตัวละคร -> รอเห็นแผนที่ย่อ"""
        hit = self._wait_login_cue("play", rev, 30, threshold=0.78)
        if not hit:
            st("⚠️ ไม่เจอปุ่มเล่นตัวละคร (ไม่ได้อยู่หน้าเลือกตัวละคร?)", RED)
            return False
        self._login_pick_char_row(rev, st)
        st("▶️ กดเล่นตัวละคร — รอโหลดเข้าเกม...", ORANGE)
        self._login_click(hit[0], hit[1])
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        t0 = time.time()
        deadline = t0 + load_secs
        relocated = False
        off_menu_since = None   # เวลาที่พ้นหน้าเมนูล็อกอิน (= โหลดเข้าโลกในเกมแล้ว)
        while rev.is_set() and time.time() < deadline:
            if minimap_visible(grab_bgr(self.aim_region)):
                time.sleep(1.0)
                return True
            frame = grab_bgr((0, 0, sw, sh))
            at_menu = (find_cue_any(frame, "play", 0.78)
                       or find_cue_any(frame, "connect", 0.78))
            now = time.time()
            if at_menu:
                off_menu_since = None
            else:
                if off_menu_since is None:
                    off_menu_since = now
                # พ้นหน้าเมนูแล้ว (เข้าเกมอยู่) แต่มองไม่เห็นแผนที่ในกรอบเดิม —
                # กรอบอาจล้าสมัย (จอ/หน้าต่างขยับ) ลองหากรอบแผนที่ใหม่ให้เอง
                if not relocated and now - off_menu_since > 8:
                    relocated = True
                    if self._relocate_map_region():
                        st("🔍 เข้าเกมแล้ว — ปรับกรอบแผนที่ใหม่ให้แล้ว", GREEN)
                        time.sleep(1.0)
                        return True
                if now - off_menu_since > 20:
                    relocated = False   # จอโหลดหาไอคอนไม่เจอ — ลองใหม่เรื่อยๆ จนหมดเวลา
                    off_menu_since = now
            time.sleep(1.0)
        # หมดเวลาแล้วยังไม่เห็นแผนที่ — ถ้าพ้นหน้าเมนูมานาน ถือว่าเข้าเกมแล้วแต่กรอบ
        # แผนที่ตั้งผิดที่ (ยังทำงานต่อได้) ; ถ้ายังค้างหน้าเมนูอยู่ = ล็อกอินไม่สำเร็จจริง
        if off_menu_since is not None and time.time() - off_menu_since > 8:
            st("✅ เข้าเกมแล้ว — แต่มองไม่เห็นแผนที่ย่อ (กรอบแผนที่ตั้งผิดที่?)", ORANGE)
            return True
        st("⚠️ กดเล่นตัวละครแล้วแต่ยังไม่เข้าเกม (ค้างหน้าเมนู?)", RED)
        return False

    # ป๊อปอัพ 'Are you sure you want to quit the game?' — เด้งเมื่อกด Esc ตอนอยู่หน้าเมนู
    # ปุ่ม Close (ม่วงอ่อน) กับ Ok (ฟ้าสว่าง) อยู่ติดกัน กดพลาดไปโดน Ok = เกมปิดทันที
    OK_BLUE = (150, 60)   # เกณฑ์สีปุ่ม Ok: ค่าน้ำเงินขั้นต่ำ, ค่าน้ำเงิน-แดงขั้นต่ำ

    def _is_ok_button_px(self, x, y):
        """จุดที่กำลังจะคลิกเป็นปุ่ม Ok (ฟ้าสว่าง) ไหม — เป็นก็ห้ามคลิกเด็ดขาด"""
        try:
            sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
            x, y = int(max(0, min(sw - 3, x))), int(max(0, min(sh - 3, y)))
            px = grab_bgr((x - 2, y - 2, x + 3, y + 3))
            b, g, r = [float(px[:, :, i].mean()) for i in range(3)]
            bmin, gap = self.OK_BLUE
            return b > bmin and (b - r) > gap and g > r
        except Exception:
            return True   # อ่านสีไม่ได้ = ถือว่าเสี่ยง ไม่คลิกดีกว่า

    def _close_quit_popup(self):
        """ป๊อปอัพถามปิดเกมค้างอยู่ = ปิดทิ้งให้ปลอดภัย — คืน True ถ้าเจอและจัดการแล้ว

        เจอจริง 2026-07-28 (ผู้ใช้ทดสอบบนโน้ตบุ๊ก): วิธีเดิมคลิกจาก "ระยะเยื้องคงที่"
        จากข้อความแล้วคูณตามความละเอียดจอ — บนจอที่ UI เกมสเกลไม่เท่ากัน จุดคลิกเลื่อน
        ไปโดนปุ่ม Ok ที่อยู่ติดกัน เกมเลยถูกปิดทิ้งทั้งที่แค่จะปิดป๊อปอัพ

        กติกาใหม่: คลิกได้เฉพาะตอนมั่นใจจริงเท่านั้น
          1) เจอปุ่ม Close จากภาพด้วยคะแนนสูง + จุดที่จะคลิก "ไม่ใช่สีฟ้าแบบปุ่ม Ok"
          2) นอกนั้นกด Esc ปิด dialog (ไม่คลิกอะไรเลย = ไม่มีทางไปโดน Ok)
          3) ยังไม่หายก็ปล่อยค้างไว้ แล้วรายงาน + เก็บภาพจอ ดีกว่าเสี่ยงปิดเกมของผู้ใช้"""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        if not find_cue_any(grab_bgr((0, 0, sw, sh)), "quit", 0.75):
            return False
        close = find_cue_any(grab_bgr((0, 0, sw, sh)), "close", 0.80)
        if close and not self._is_ok_button_px(close[0], close[1]):
            self._login_click(close[0], close[1])
            time.sleep(0.6)
            if not find_cue_any(grab_bgr((0, 0, sw, sh)), "quit", 0.75):
                return True
        for _ in range(3):
            pydirectinput.press("esc")
            time.sleep(0.7)
            if not find_cue_any(grab_bgr((0, 0, sw, sh)), "quit", 0.75):
                return True
        shot = self._save_stuck_shot("quitpopup")
        self._push_mini_log("⚠️ ป๊อปอัพถามปิดเกมค้างอยู่ ปิดให้ไม่ได้ — ไม่กดอะไรต่อ "
                            "(กันเผลอกด Ok ปิดเกม)" + (f" ภาพ: {shot}" if shot else ""))
        return True

    # ---------------------------------------- 🔀 สลับแชนแนลจากภาพจอ ----
    # ปุ่ม "Channel N (จำนวนคน)" อยู่มุมขวาบนเหนือแผนที่ย่อ คลิกแล้วมีรายการแชนแนลไหลลงมา
    # วัดจากจอจริง 2560x1440 (2026-07-29): ปุ่มสูง ~34px, รายการเริ่มใต้ปุ่ม ~52px
    # แต่ละแถวสูง ~45.5px  ทุกค่าย่อตามจอด้วย ui_scale()
    CH_ROW_H = 45.5      # ระยะห่างระหว่างแถวในรายการ (px ที่จอ 2560x1440)
    CH_FIRST_DY = 52     # ระยะจากกลางปุ่มถึงกลางแถวแรก
    CH_MAX = 8           # รองรับสูงสุดกี่แชนแนล (เกมมี 4 แต่เผื่อเพิ่ม)

    def _ui_click(self, x, y):
        """คลิก UI ในเกม (ปุ่ม Channel ฯลฯ) — หน่วงนานกว่า _login_click

        วัดจากจอจริง 2026-07-29: หน่วง 0.15 วิ ของ _login_click สั้นเกินไปสำหรับ UI
        ในเกม (เมาส์ยังไม่ทันหยุดนิ่ง เกมไม่รับคลิก) 0.3 วิ กดติดทุกครั้ง"""
        self.mouse_ctl.position = (int(x), int(y))
        time.sleep(0.3)
        self.mouse_ctl.click(Button.left, 1)

    def _channel_button(self):
        """หาปุ่ม Channel มุมขวาบน -> (x, y) กลางคำว่า Channel หรือ None"""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        # สแกนเฉพาะมุมขวาบน (เร็วกว่าเต็มจอ และกันไปเจอคำว่า Channel ในแชท)
        x0, y0 = int(sw * 0.78), 0
        hit = find_cue_any(grab_bgr((x0, y0, sw, int(sh * 0.12))), "channel", 0.70)
        return (hit[0] + x0, hit[1] + y0) if hit else None

    def _channel_rows_visible(self):
        """รายการแชนแนลเปิดอยู่ไหม -> จำนวนแถวที่เห็น (0 = ยังไม่เปิด)

        ดูจาก 'แถบทึบสีเข้มเรียงกันใต้ปุ่ม' — ไม่ต้องอ่านตัวอักษร จึงใช้ได้ทุกภาษา"""
        import numpy as np
        btn = self._channel_button()
        if btn is None:
            return 0
        s = ui_scale()
        x, y = btn
        n = 0
        for i in range(self.CH_MAX):
            cy = int(y + (self.CH_FIRST_DY + i * self.CH_ROW_H) * s)
            box = (int(x - 20 * s), cy - int(6 * s), int(x + 120 * s), cy + int(6 * s))
            try:
                px = grab_bgr(box)
            except Exception:
                break
            if px is None or px.size == 0:
                break
            m = float(np.mean(px))
            sd = float(np.std(px))
            # วัดจากจอจริง: แถวรายการเป็นแผ่นเทาสว่าง + ตัวอักษรขาว -> mean 136-144
            # std ~81 ส่วนนอกรายการ (แผนที่ย่อ/พื้นดำ) mean 33-51 std 16-23 แยกกันชัด
            if m > 100 and sd > 45:
                n += 1
            else:
                break
        return n

    def _channel_open(self, tries=3):
        """เปิดรายการแชนแนล -> (x, y ของปุ่ม, จำนวนแถว) หรือ (None, 0)"""
        for _ in range(tries):
            btn = self._channel_button()
            if btn is None:
                return None, 0
            if self._channel_rows_visible() >= 2:
                return btn, self._channel_rows_visible()
            self._ui_click(btn[0], btn[1])
            time.sleep(0.7)
            n = self._channel_rows_visible()
            if n >= 2:
                return btn, n
        return None, 0

    def _channel_close(self):
        """ปิดรายการแชนแนลถ้ายังค้างอยู่ (กดปุ่มเดิมซ้ำ = ปิด)"""
        if self._channel_rows_visible() >= 2:
            btn = self._channel_button()
            if btn:
                self._ui_click(btn[0], btn[1])
                time.sleep(0.4)

    def scan_channels(self, st=None):
        """สแกนว่าตอนนี้มีกี่แชนแนลให้เลือก — คืนจำนวน (0 = หาไม่เจอ)"""
        st = st or (lambda t, c=None: None)
        btn, n = self._channel_open()
        if not n:
            st("⚠️ ไม่เจอปุ่ม Channel มุมขวาบน (อยู่ในเกมไหม? แผนที่ถูกบังหรือเปล่า)", RED)
            return 0
        st(f"🔀 เจอ {n} แชนแนลให้เลือก", GREEN)
        self._channel_close()
        return n

    def switch_channel(self, idx=None, st=None):
        """สลับไปแชนแนลที่ต้องการ (idx เริ่มจาก 0) — ไม่ระบุ = แชนแนลถัดไปวนไปเรื่อยๆ

        ทำแทนการอัดมาโครเปลี่ยนห้องแบบเดิม: หาปุ่มจากภาพเอง คลิกเลือกแถวให้เลย
        คืน True เมื่อกดเลือกแล้ว"""
        st = st or (lambda t, c=None: None)
        btn, n = self._channel_open()
        if not n:
            st("⚠️ เปิดรายการแชนแนลไม่ได้", RED)
            return False
        if idx is None:
            idx = (self._last_channel + 1) % n
        idx = max(0, min(n - 1, int(idx)))
        s = ui_scale()
        cy = int(btn[1] + (self.CH_FIRST_DY + idx * self.CH_ROW_H) * s)
        self._ui_click(btn[0] + int(40 * s), cy)
        time.sleep(0.8)
        # เกมถามยืนยันอีกชั้น "Switch to Channel N?" (ปุ่ม Close ซ้าย / Ok ขวา) —
        # ไม่กด Ok ก็ไม่เปลี่ยนอะไรเลย (เจอจากจอจริง 2026-07-29 กว่าจะรู้ว่าติดตรงนี้)
        if not self._confirm_switch(st):
            st("⚠️ คลิกแชนแนลแล้วแต่ไม่เจอกล่องยืนยัน — ยังอยู่แชนแนลเดิม", ORANGE)
            self._channel_close()
            return False
        self._last_channel = idx
        st(f"🔀 สลับไปแชนแนลที่ {idx + 1} แล้ว — รอโหลดแมพใหม่", GREEN)
        time.sleep(4.0)   # เปลี่ยนแชนแนล = โหลดแมพใหม่ รอให้เข้าเกมก่อน
        # ตรวจจากเลขบนแถบมุมขวาบนว่าเข้าถูกห้องจริง — เดิมคลิกแล้วเชื่อเลย พอคลิก
        # เหลื่อมแถว (จอคนละความละเอียด/รายการเลื่อน) ก็ไปอยู่คนละห้องโดยไม่มีใครรู้
        # (ผู้ใช้เจอจริง: ตั้งเลขเดียวกันทั้ง 3 เครื่องแต่ไม่เคยเข้าตรงกันสักที)
        for _ in range(6):
            got = self._read_channel_now()
            if got is None:
                time.sleep(1.0)
                continue
            if got == idx + 1:
                st(f"✅ ยืนยันแล้ว: อยู่แชนแนล {got}", GREEN)
                return True
            st(f"⚠️ สั่งไปแชนแนล {idx + 1} แต่เข้าไปอยู่ {got} — แก้ให้", ORANGE)
            return self._channel_fix_to(idx, got, st)
        return True      # อ่านเลขไม่ได้ (แถบโดนบัง) — ถือว่าผ่าน ดีกว่าวนสลับมั่ว

    def _channel_fix_to(self, idx, got, st, tries=2):
        """เข้าผิดห้อง — คลิกใหม่โดยชดเชยระยะที่เหลื่อมไป แล้วตรวจซ้ำ"""
        for _ in range(tries):
            btn, n = self._channel_open()
            if not n:
                return False
            # เหลื่อมไปกี่แถว ก็ขยับกลับเท่านั้น (นับจากห้องที่ไปโผล่จริง)
            row = max(0, min(n - 1, idx + (idx + 1 - got)))
            s = ui_scale()
            cy = int(btn[1] + (self.CH_FIRST_DY + row * self.CH_ROW_H) * s)
            self._ui_click(btn[0] + int(40 * s), cy)
            time.sleep(0.8)
            if not self._confirm_switch(st):
                self._channel_close()
                return False
            time.sleep(4.0)
            got = self._read_channel_now()
            if got == idx + 1:
                st(f"✅ แก้แล้ว: อยู่แชนแนล {got}", GREEN)
                self._last_channel = idx
                return True
            if got is None:
                return True
            st(f"⚠️ ยังไม่ตรง (อยู่ {got}) — ลองอีกครั้ง", ORANGE)
        st(f"⚠️ สลับไปแชนแนล {idx + 1} ไม่สำเร็จ (ติดอยู่ {got}) — ห้องเต็ม?", RED)
        return False

    def _confirm_switch(self, st=None):
        """กด Ok ในกล่อง "Switch to Channel N?" — คืน True เมื่อกดแล้วกล่องหายไป

        กล่องนี้หน้าตาเหมือนกล่องถามปิดเกมเป๊ะ (Close ซ้าย / Ok ขวา) จึงต้องยืนยันจาก
        ข้อความ "Switch to" ก่อนเสมอ ห้ามกด Ok มั่ว ไม่งั้นวันดีคืนดีไปกด Ok ของกล่อง
        ถามปิดเกมเข้า = เกมปิดทิ้ง"""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        for _ in range(3):
            frame = grab_bgr((0, 0, sw, sh))
            if not find_cue_any(frame, "switch", 0.70):
                return False
            ok = find_cue_any(frame, "ok", 0.70)
            if not ok:
                return False
            self._ui_click(ok[0], ok[1])
            time.sleep(1.0)
            if not find_cue_any(grab_bgr((0, 0, sw, sh)), "switch", 0.70):
                return True
        return False

    def _save_stuck_shot(self, tag):
        """เก็บภาพจอตอนบอทค้างหาปุ่มไม่เจอ ไว้ให้ผู้ใช้ส่งมาดู -> path หรือ None

        เจอจริง 2026-07-28: เกมเปลี่ยนเป็นภาษาอังกฤษแล้วบอทหาปุ่มไทยไม่เจอ ค้างเงียบ
        จนตัวละครนอนตายทิ้งไว้ — มีภาพให้ดูจะรู้สาเหตุทันทีแทนที่จะต้องเดา"""
        try:
            import cv2
            os.makedirs(STUCK_SHOT_DIR, exist_ok=True)
            sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
            path = os.path.join(STUCK_SHOT_DIR,
                                f"{tag}_{time.strftime('%m%d_%H%M%S')}.png")
            cv2.imwrite(path, grab_bgr((0, 0, sw, sh)))
            for old in sorted(glob.glob(os.path.join(STUCK_SHOT_DIR, "*.png")))[:-20]:
                try:
                    os.remove(old)   # เก็บ 20 ภาพล่าสุดพอ ไม่ให้กินดิสก์
                except Exception:
                    pass
            return path
        except Exception:
            return None

    def _at_login_menu(self):
        """ตอนนี้ค้างอยู่หน้าเมนูล็อกอินไหม -> "server" / "char" / None (อยู่ในเกม)"""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        frame = grab_bgr((0, 0, sw, sh))
        if find_cue_any(frame, "connect", 0.78):
            return "server"
        if find_cue_any(frame, "play", 0.78):
            return "char"
        return None

    def _in_game_now(self):
        """อยู่ในโลกเกมตอนนี้ไหม — เห็นแผนที่ย่อในกรอบ, หากรอบใหม่แล้วเห็น, หรือ (กรอบ
        ตั้งผิดที่/แผนที่ถูกปิด) หน้าต่างเกมเปิดอยู่แต่ไม่ได้ค้างหน้าเมนูล็อกอิน"""
        if minimap_visible(grab_bgr(self.aim_region)):
            return True
        if self._relocate_map_region(commit=False):   # แค่ตรวจ ไม่ย้ายกรอบ/ไม่ล้างจุดยึด
            return True
        return (self._at_login_menu() is None
                and bool(find_game_windows(self.bg_title.get().strip() or "SpiritVale")))

    def _login_goto_server_screen(self, rev, st, tries=3):
        """อยู่หน้าเลือกตัวละคร -> กดปุ่ม 'กลับ' ไปหน้าเลือกเซิฟ (กดซ้ำจนถึงจริง)

        คลิกครั้งเดียวไม่พอ: หน้าต่างเกมไม่ได้โฟกัสอยู่ คลิกแรกมักโดนกินไปกับการโฟกัส
        หน้าต่าง (เจอจากทดสอบจริง 2026-07-27 — ค้างหน้าเลือกตัวละครทั้งที่คลิกไปแล้ว)"""
        for attempt in range(1, tries + 1):
            if not rev.is_set():
                return False
            if self._wait_login_cue("connect", rev, 1, threshold=0.78):
                return True   # ถึงหน้าเลือกเซิฟแล้ว
            hit = self._wait_login_cue("back", rev, 5)
            if not hit:
                st("⚠️ ไม่เจอปุ่มกลับบนหน้าเลือกตัวละคร", RED)
                return False
            if attempt > 1:
                st(f"↩️ กดปุ่มกลับไปหน้าเลือกเซิฟ (รอบ {attempt}/{tries})", ORANGE)
            self._login_click(hit[0], hit[1])
            if self._wait_login_cue("connect", rev, 8, threshold=0.78):
                return True
        st("⚠️ กดปุ่มกลับแล้วไม่ถึงหน้าเลือกเซิฟเวอร์", RED)
        return False

    def _login_server_tpl(self):
        """ภาพชื่อเซิฟที่ล็อคไว้ (สแกนเองจากจอ) หรือ None ถ้ายังไม่เคยล็อค

        ยังไม่ล็อค = ห้ามเดาว่าเป็น SEA เด็ดขาด — คนเล่นเซิฟอื่นจะโดนพาไปผิดเซิฟ
        (เซิฟที่เกมเลือกค้างไว้คือเซิฟที่ผู้ใช้เพิ่งเล่นอยู่แล้ว กดเชื่อมต่อเฉยๆ ถูกเสมอ)

        สำคัญ: ภาพนี้ใช้ได้เฉพาะตอนที่มันเป็นภาพของ "เซิฟที่เลือกอยู่ตอนนี้" เท่านั้น —
        เคยสแกนล็อกเซิฟ A ไว้ แล้วมาเปลี่ยนเป็นเซิฟ B (จากเมนูหรือคำสั่ง !ตั้งเกม)
        ภาพเก่าจะชนะและพาไปเซิฟ A เงียบๆ = ตั้งแล้วไม่ตรงสักที (ผู้ใช้เจอจริง)"""
        if getattr(self, "_login_server_tpl_idx", None) != self._relog_server_idx:
            return None
        try:
            import numpy as np
            from PIL import Image
            img = Image.open(LOGIN_SERVER_FILE).convert("RGB")
            return np.array(img)[:, :, ::-1].copy()
        except Exception:
            return None

    def _login_server_screen_to_game(self, rev, st, first_wait=25, stop_at_char=False):
        """หน้าเลือกเซิฟ -> เข้าเกม: เลือกเซิฟที่ล็อค -> เชื่อมต่อ -> ตัวละคร -> เล่นตัวละคร

        เกมเพิ่งเปิดใหม่จอโหลดทีละส่วน (ปุ่มขึ้นก่อน รายชื่อเซิฟ/ping ตามมา) — คลิกเร็ว
        เกินไปเชื่อมต่อไม่ติด (เจอจากทดสอบจริง) จึงรอจอนิ่งก่อน แล้วเช็คผลทุกรอบ:
        คลิกแล้วยังค้างหน้าเลือกเซิฟ = คลิกไม่ติด ลองใหม่สูงสุด 3 รอบ
        stop_at_char=True หยุดแค่ถึงหน้าเลือกตัวละคร (ไม่กดเข้าเกม — ใช้ตอนสแกนเซิฟ)"""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        srv_tpl = self._login_server_tpl()   # None = ยังไม่เคยล็อคเซิฟ
        sidx = max(0, min(4, self._relog_server_idx))

        def to_char_screen():
            if stop_at_char:
                return self._wait_login_cue("play", rev, 30, threshold=0.78) is not None
            return self._login_char_screen_to_game(rev, st)

        def pick_row(attempt):
            """เลือกแถวเซิฟตามที่ล็อคไว้ — ยังไม่ล็อค = ไม่แตะแถว ใช้เซิฟที่เกมเลือกค้างไว้"""
            frame = grab_bgr((0, 0, sw, sh))
            if srv_tpl is not None:
                hit = find_cue(frame, srv_tpl, 0.66)
                if hit:
                    st(f"🌏 เลือกเซิฟที่ล็อคไว้ (เทียบภาพชื่อ) รอบ {attempt}/3", ORANGE)
                    self._login_click(hit[0], hit[1])
                    return
                # เทียบภาพไม่เจอ — อาจเป็นเพราะเกมสลับภาษา (ชื่อที่ล็อคเป็นไทย
                # แต่จอเป็นอังกฤษ) ลองแถว SEA ที่ฝังไว้ทั้งสองภาษาก่อน
                hit = find_cue_any(frame, "sea", 0.70)
                if hit:
                    st(f"🌏 เลือกเซิฟ SEA (คนละภาษากับที่ล็อค) รอบ {attempt}/3", ORANGE)
                    self._login_click(hit[0], hit[1])
                    return
                # ยังไม่เจออีก (รายชื่อยังไม่ขึ้น/สีแถวต่างตอนถูกเลือกไว้) —
                # ตารางเซิฟ 5 แถวตำแหน่งคงที่ คลิกช่องที่จำไว้แทน
                st(f"🌏 เลือกเซิฟช่องที่ {sidx + 1} รอบ {attempt}/3", ORANGE)
            elif attempt == 1:
                st("🌏 ใช้เซิฟที่เกมเลือกค้างไว้ (ยังไม่ได้ล็อคเซิฟ)", ORANGE)
                return
            else:
                # รอบแรกกดเชื่อมต่อเฉยๆ แล้วไม่ขยับ (เกมยังไม่ได้เลือกเซิฟให้) —
                # ค่อยลองคลิกช่องที่จำไว้
                st(f"🌏 เลือกเซิฟช่องที่ {sidx + 1} รอบ {attempt}/3", ORANGE)
            x1, y1, x2, y2 = server_row_box(sidx, sw, sh)
            self._login_click((x1 + x2) // 2, (y1 + y2) // 2)

        deadline = time.time() + first_wait
        seen = False
        while rev.is_set() and time.time() < deadline:
            # ปุ่ม 'เชื่อมต่อ' คือตัวชี้ว่าอยู่หน้าเลือกเซิฟ (ไม่ผูกกับว่าเป็นเซิฟไหน)
            if find_cue_any(grab_bgr((0, 0, sw, sh)), "connect", 0.78):
                seen = True
                break
            time.sleep(1.0)
        if not seen:
            st("⚠️ ไม่เจอหน้าเลือกเซิฟเวอร์ (ปุ่มเชื่อมต่อ)", RED)
            return False
        time.sleep(2.0)   # จอเพิ่งขึ้น — รอรายชื่อเซิฟ/ping โหลดครบก่อนค่อยคลิก
        for attempt in range(1, 4):
            if not rev.is_set():
                return False
            pick_row(attempt)
            time.sleep(0.8)
            hit = self._wait_login_cue("connect", rev, 8, threshold=0.78)
            if hit:
                st("🔌 กดเชื่อมต่อ — รอโหลดหน้าตัวละคร...", ORANGE)
                self._login_click(hit[0], hit[1])
            # เชื่อมต่อติดแล้วหน้าเลือกเซิฟต้องหายไป — ยังเห็นปุ่มเชื่อมต่ออยู่ = ลองใหม่
            gone = False
            t_end = time.time() + 12
            while rev.is_set() and time.time() < t_end:
                frame = grab_bgr((0, 0, sw, sh))
                if find_cue_any(frame, "play", 0.78):
                    gone = True
                    break
                if not find_cue_any(frame, "connect", 0.78):
                    gone = True   # หน้าเลือกเซิฟหายแล้ว (กำลังโหลดหน้าตัวละคร)
                    break
                time.sleep(1.0)
            if gone:
                if to_char_screen():
                    return True
                if not rev.is_set():
                    return False
                # เชื่อมต่อไม่ติดจริง (เซิฟเด้งกลับ) — เจอตอนล็อกอินถี่ๆ ติดกัน
                if not find_cue_any(grab_bgr((0, 0, sw, sh)), "connect", 0.78):
                    return False   # ไม่ได้เด้งกลับหน้าเซิฟ = ค้างที่อื่น เลิกลอง
                st("⚠️ เด้งกลับหน้าเลือกเซิฟ — ลองเชื่อมต่อใหม่", ORANGE)
                time.sleep(2.0)
                continue
            st("⚠️ กดเชื่อมต่อแล้วยังค้างหน้าเลือกเซิฟ — ลองใหม่", ORANGE)
        st("⚠️ เชื่อมต่อเซิฟไม่สำเร็จ (ลองครบ 3 รอบ)", RED)
        return False

    def _relog_logout_do(self, cfg, rev, st):
        """ตายแล้ว 'ออกจากระบบ' แล้วล็อกอินกลับ — ล้มกลางทางก็กู้ให้กลับเข้าเกมเสมอ

        เจอจริง 2026-07-28: flow ล้มตอนค้างอยู่หน้าเลือกเซิฟ/เลือกตัวละคร แล้วคืน False
        เฉยๆ ตัวละครเลยนอนค้างนอกเกมยาว — ล้มแล้วต้องดูว่าค้างจอไหนและพากลับเข้าไป"""
        ok = self._relog_logout_try(cfg, rev, st)
        if ok or not rev.is_set():
            return ok
        try:
            menu = self._at_login_menu()
            if menu is None:
                return False
            st("🔧 ล็อกอินกลับไม่สำเร็จ — ค้างหน้าเมนู กำลังพากลับเข้าเกม", ORANGE)
            self.relog_active.set()
            self._relog_busy.set()
            self.walk_paused.set()
            try:
                if menu == "char" and not self._login_goto_server_screen(rev, st):
                    return False
                if not self._login_server_screen_to_game(rev, st):
                    return False
            finally:
                self.relog_active.clear()
                self._relog_busy.clear()
                self.walk_paused.clear()
            wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
            if wins:
                cfg["hwnd"] = wins[0][0]
            self._post_relog_burst()   # เกิดกลางดงมอน — ฮีล+บัพด่วนทันที
            st("✅ กู้กลับเข้าเกมได้แล้ว", GREEN)
            return True
        except Exception:
            return False

    def _relog_logout_try(self, cfg, rev, st):
        """ตายแล้ว 'ออกจากระบบ' แทนปิดเกม: Esc -> ออกจากระบบ -> กลับ -> เซิฟ SEA -> ตัวละคร

        เซิฟยังไม่ทันบันทึกการตายเหมือนวิธีปิดเกม (ทดสอบจอจริง 2026-07-27: ตาย HP 0
        ออกจากระบบ-เข้าใหม่ เกิดจุดเดิมเลือดเกือบเต็ม) แต่ไวกว่ามากและไม่ต้องอัดมาโคร —
        หาปุ่มจากภาพจอเองทุกขั้น  คืน True เมื่อกลับเข้าเกมสำเร็จ"""
        title = self.bg_title.get().strip() or "SpiritVale"
        self.relog_active.set()   # บอกบัพ/ฮีล/กดรัว/เดิน/ฟาร์ม: พักก่อน ห้ามกดปุ่มใส่หน้าเมนู
        self._relog_busy.set()
        self.walk_paused.set()
        try:
            wins = find_game_windows(title)
            if wins:
                cfg["hwnd"] = wins[0][0]
                focus_window(wins[0][0])
                # 1.2 วิ ไม่ใช่ 0.4: เกมเพิ่งได้โฟกัสจะกลืนคีย์ช่วงแรก — วัดจริง
                # 2026-07-31: กด Esc หลังโฟกัส 0.4 วิ จอไม่ขยับเลย, รอ 1.0-1.2 วิ ติดทันที
                time.sleep(1.2)
            # ไม่ได้อยู่ในเกมแล้ว (หลุดมาค้างหน้าเมนูก่อนหน้านี้) — ห้ามกด Esc เด็ดขาด
            # เพราะ Esc ที่หน้าเมนูเด้งป๊อปอัพ 'ปิดเกมไหม?' (ปุ่ม Ok = เกมปิดจริง)
            # ดูซ้ำหลายรอบ: จอกำลังสลับ (โหลด/เฟด) จะไม่เห็นทั้งเมนูและแผนที่ย่อ
            # ถ้าฟันธงตอนนั้นว่า "อยู่ในเกม" จะไปกด Esc ใส่หน้าเมนูเข้าจริงๆ
            menu = None
            for _ in range(5):
                menu = self._at_login_menu()
                if menu is not None or self._in_game_now():
                    break
                if not rev.is_set():
                    return False
                time.sleep(2.0)
            if menu is not None:
                st("🔌 ไม่ได้อยู่ในเกม (ค้างหน้าเมนู) — คลิกล็อกอินกลับเข้าเกมแทน", ORANGE)
                if menu == "char":
                    # ค้างหน้าเลือกตัวละคร: ถอยไปหน้าเซิฟก่อน (ตัดการเชื่อมต่อจริง)
                    # ไม่งั้นเข้าเกมได้แต่เลือดไม่ฟื้น
                    if not self._login_goto_server_screen(rev, st):
                        return False
                return self._login_server_screen_to_game(rev, st)
            st("🚪 ตายแล้ว — ออกจากระบบทันที (ใช้บั๊กเกิดจุดเดิมเลือดเต็ม)", ORANGE)
            sw0, sh0 = self.winfo_screenwidth(), self.winfo_screenheight()
            # ป๊อปอัพ "คุณตายแล้ว" ค้างอยู่ก็ไม่ต้องทำอะไรเป็นพิเศษ — ผู้ใช้ยืนยันว่า
            # กด Esc ครั้งเดียวเมนูตั้งค่าเปิดขึ้นมาเลย (v1.43.4 เคยกดปิดป๊อปอัพก่อน
            # กลายเป็นกด 2 ครั้ง ครั้งที่สองไปปิดเมนูที่เพิ่งเปิด = ผิด ถอดออกแล้ว)
            hit = None
            for attempt in range(4):   # ขยับเมาส์+Esc เป็นหลัก, คลิก ⚙️ เป็นทางสำรอง
                if not rev.is_set():
                    return False
                if wins:
                    # ยืนยันโฟกัสทุกรอบ — โฟกัสหลุดจากเกม = ทุกทางที่เหลือพังตามหมด
                    focus_window(wins[0][0])
                    time.sleep(0.6)
                before = grab_bgr((0, 0, sw0, sh0))
                if attempt != 2:
                    # ต้นเหตุตัวละครนอนตายทั้งคืน (2026-07-30): บอทเล่นด้วยจอยจำลอง
                    # -> เกมสลับเป็น 'โหมดจอย' -> เมิน Esc จากคีย์บอร์ด, ปุ่ม Start
                    # ของจอยก็ไม่เปิดเมนู (กด 2 รอบ เงียบ), ป๊อปอัพตายบล็อกคลิก UI อีก
                    # = ทางตันทุกทาง  ทางออกเดียวที่วัดได้จริง 2026-07-31: *ขยับเมาส์*
                    # สั้นๆ เกมจะสลับกลับโหมดเมาส์ทันที แล้ว Esc ก็กลับมาใช้ได้
                    self._mouse_wiggle()
                    pydirectinput.press("esc")
                else:
                    # ทางสำรอง: คลิกไอคอน ⚙️ มุมขวาล่างด้วยเมาส์ — เปิดเมนูเดียวกัน
                    # (ช่วยเฉพาะตอนยังไม่ตาย: ป๊อปอัพ 'คุณตายแล้ว' บล็อกคลิก UI ทั้งจอ
                    # วัดจริง 2026-07-31 คลิก ⚙️ ตอนตาย = เงียบ)
                    # เกณฑ์ 0.75: จอมืดตอนตายคะแนนเหลือ ~0.91 ยังห่าง ส่วน 0.62 เคยจับ
                    # ไอคอนอื่นผิดตัว (0.626) — ห้ามลดต่ำกว่านี้
                    gear = find_cue_any(before, "gear", 0.75)
                    if not gear:
                        # หน้าต่างเราเอง (topmost) อาจบัง ⚙️ จนหาไม่เจอ — หลบแล้วหาใหม่
                        # (2515/2560, 1395/1440 = ตำแหน่ง ⚙️ ตามสัดส่วนจอ)  หลบ 15 วิ
                        # จะได้ไม่เด้งกลับกลางคันแล้วทำให้ screen_changed เข้าใจผิด
                        self._dodge_own_window(int(sw0 * 0.983), int(sh0 * 0.969), 15000)
                        before = grab_bgr((0, 0, sw0, sh0))
                        gear = find_cue_any(before, "gear", 0.75)
                    if gear:
                        self._push_mini_log("🖱️ Esc ไม่ตอบสนอง — ลองคลิกไอคอน ⚙️ เปิดเมนูแทน")
                        self._login_click(gear[0], gear[1], dodge_ms=15000)
                    else:
                        self._mouse_wiggle()
                        pydirectinput.press("esc")
                # เกณฑ์ 0.68: เมาส์ที่ค้างบนปุ่มทำให้พื้นปุ่มเปลี่ยนสี (hover) คะแนน
                # ตกเหลือ ~0.74 — วัดจากจอจริง ถ้าใช้ 0.75 จะหาไม่เจอทั้งที่ปุ่มอยู่ตรงนั้น
                hit = self._wait_login_cue("logout", rev, 6, threshold=0.66)
                if hit:
                    break
                if screen_changed(before, grab_bgr((0, 0, sw0, sh0))):
                    # จอเปลี่ยนเยอะ — อาจเป็นเมนูเพิ่งเปิดแต่ cue ยังไม่ติด รอซ้ำอีกรอบ
                    # ด้วยเกณฑ์ต่ำลง  แต่ *ห้าม break ทิ้งทางสำรอง*: จุดฟาร์มมีมอน/
                    # เอฟเฟกต์ขยับทั้งจอ screen_changed จริงแทบทุกครั้งทั้งที่เมนูไม่เปิด
                    # (เจอจริง 2026-07-31: break ตรงนี้ทำให้ไม่เคยได้ลองทางสำรองเลย —
                    # คืนที่ตัวละครนอนตายทั้งคืนก็ตายท่านี้)  ส่วนกรณีเมนูเปิดอยู่แล้ว
                    # แต่หาปุ่มไม่เจอแทบเป็นไปไม่ได้: วัดจริงเมนูเปิด logout = 0.9999
                    hit = self._wait_login_cue("logout", rev, 8, threshold=0.62)
                    if hit:
                        break
            if not hit:
                # กด Esc แล้วไม่เจอเมนูตั้งค่า — อาจไปโดนป๊อปอัพ 'ปิดเกมไหม?' เข้า
                # ต้องกด Close ปิดทิ้งเสมอ ห้ามปล่อยค้าง (ปุ่ม Ok ข้างๆ = เกมปิด)
                if self._close_quit_popup():
                    st("⚠️ กด Esc แล้วเจอป๊อปอัพถามปิดเกม — ปิดป๊อปอัพให้แล้ว", RED)
                else:
                    shot = self._save_stuck_shot("logout")
                    st("⚠️ กด Esc แล้วไม่เจอปุ่มออกจากระบบ (ภาษาเกมอาจเปลี่ยน)"
                       + (f" — เก็บภาพจอไว้ที่ {shot}" if shot else ""), RED)
                # ห้ามกด "เกิดใหม่ในเมือง" เป็นทางสำรองเด็ดขาด — ตัวละครจะไปโผล่ในเมือง
                # ซึ่งไกลจากจุดฟาร์มคนละแมพ และยังไม่มีระบบเดินกลับข้ามแมพ (ผู้ใช้ท้วง
                # 2026-07-30) กลายเป็นแย่กว่านอนตายรอ — แจ้งเตือนแล้วให้ลูปกู้ลองใหม่แทน
                try:
                    sw2, sh2 = self.winfo_screenwidth(), self.winfo_screenheight()
                    if find_respawn_button(grab_bgr((0, 0, sw2, sh2))):
                        self._notify("⚠️ ตายแล้วออกจากระบบไม่ได้ (ป๊อปอัพตายค้าง/เมนูไม่เปิด) "
                                     "— ตัวละครยังนอนอยู่ ช่วยดูหน่อย")
                        self._push_mini_log("⚠️ ออกจากระบบไม่ได้ — ยังไม่กดเกิดใหม่ "
                                            "(กดเองจะไปโผล่ในเมือง ไกลจุดฟาร์ม)")
                except Exception:
                    pass
                return False
            # คลิกแรกที่หน้าเมนูมักถูกกลืน (หน้าต่างเกมเพิ่งได้โฟกัส) — ยังเห็นปุ่ม
            # ออกจากระบบอยู่แปลว่าคลิกไม่ติด กดซ้ำ ไม่ใช่ยอมแพ้ทิ้งตัวละครค้าง
            out = False
            for attempt in range(1, 4):
                if not rev.is_set():
                    return False
                self._login_click(hit[0], hit[1])
                if self._wait_login_cue("back", rev, 8):
                    out = True
                    break
                again = self._wait_login_cue("logout", rev, 2, threshold=0.60)
                if again:
                    hit = again
                    st(f"↻ กดออกจากระบบไม่ติด ลองใหม่ {attempt}/3", ORANGE)
                    continue
                if self._wait_login_cue("back", rev, 12):   # ช้าแต่ออกได้
                    out = True
                    break
            if not out:
                shot = self._save_stuck_shot("back")
                st("⚠️ ออกจากระบบแล้วแต่ไม่เจอหน้าเลือกตัวละคร"
                   + (f" — เก็บภาพจอไว้ที่ {shot}" if shot else ""), RED)
                return False
            time.sleep(0.5)
            # ต้องย้อนถึง "หน้าเลือกเซิฟเวอร์" เสมอ แล้วค่อยเชื่อมต่อกลับเข้าไปใหม่
            # (ยืนยันจากการใช้จริง 2026-07-27): แค่ออกมาหน้าเลือกตัวละครแล้วกดเล่นซ้ำ
            # เซิฟยังถือเซสชันเดิมอยู่ — เลือดไม่ฟื้น. ถอยถึงหน้าเซิฟ = ตัดการเชื่อมต่อจริง
            # เข้าใหม่ถึงได้เกิดจุดเดิมเลือดเต็ม
            if not self._login_goto_server_screen(rev, st):
                return False
            if not self._login_server_screen_to_game(rev, st):
                return False
            wins = find_game_windows(title)
            if wins:
                cfg["hwnd"] = wins[0][0]
            # เกิดกลางดงมอน — ฮีล+บัพด่วนก่อนทำอย่างอื่น (ผู้ใช้ขอ 2026-07-31)
            self._post_relog_burst()
            # ตั้งแชนแนลไว้ = สลับให้เลยหลังเข้าเกม (จุดตายเดิมอาจมีคนแย่ง/มอนโดนเก็บหมด)
            chi = self._relog_channel_idx()
            if chi is not None:
                try:
                    self.switch_channel(chi, st)
                except Exception:
                    pass
            st("✅ กลับเข้าเกมแล้ว — เกิดจุดเดิม เลือดเต็ม", GREEN)
            return True
        finally:
            self.relog_active.clear()
            self._relog_busy.clear()
            self.walk_paused.clear()

    def _game_open_do(self, cfg, rev, st):
        """เกมปิด/หลุดจนหน้าต่างหาย: เปิดเกมใหม่ผ่าน Steam แล้วคลิกล็อกอินกลับเข้าเกมเอง
        (ระบบเปิดเกมอัตโนมัติแนวโปรเจกต์ fARMER)  คืน True เมื่อกลับเข้าเกมสำเร็จ"""
        title = self.bg_title.get().strip() or "SpiritVale"
        self.relog_active.set()
        self._relog_busy.set()
        self.walk_paused.set()
        try:
            st("🚀 หน้าต่างเกมหาย — สั่งเปิดเกมใหม่ผ่าน Steam...", ORANGE)
            try:
                os.startfile(f"steam://rungameid/{STEAM_APPID}")
            except OSError as e:
                st(f"⚠️ เรียก Steam ไม่ได้: {e}", RED)
                return False
            new_hwnd = None
            deadline = time.time() + max(120, self._relog_wait_val())
            while rev.is_set() and time.time() < deadline:
                wins = find_game_windows(title)
                if wins:
                    new_hwnd = wins[0][0]
                    break
                time.sleep(1.5)
            if not new_hwnd:
                st("⚠️ รอจนหมดเวลาแล้วหน้าต่างเกมก็ไม่ขึ้น", RED)
                return False
            cfg["hwnd"] = new_hwnd
            focus_window(new_hwnd)
            st("⏳ เกมเปิดแล้ว — รอหน้าเลือกเซิฟเวอร์...", ORANGE)
            if not self._login_server_screen_to_game(rev, st, first_wait=150):
                return False
            self._post_relog_burst()   # เกิดจุดเดิมกลางดงมอน — ฮีล+บัพด่วนทันที
            st("✅ เปิดเกม+ล็อกอินกลับเข้าเกมสำเร็จ", GREEN)
            return True
        finally:
            self.relog_active.clear()
            self._relog_busy.clear()
            self.walk_paused.clear()

    def _login_menu_recover(self, cfg, rev, st, at_char_screen):
        """หลุดมาค้างหน้าเมนู (เลือกเซิฟ/ตัวละคร) ทั้งที่ไม่ได้ตาย — คลิกล็อกอินกลับเข้าเกมให้

        กรณีนี้ไม่ได้ตาย จึงเข้าเกมจากหน้าที่ค้างอยู่ได้เลย (ไม่ต้องถอยไปตัดการเชื่อมต่อ)"""
        self.relog_active.set()
        self._relog_busy.set()
        self.walk_paused.set()
        try:
            wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
            if wins:
                cfg["hwnd"] = wins[0][0]
                focus_window(wins[0][0])
                time.sleep(0.4)
            if at_char_screen:
                return self._login_char_screen_to_game(rev, st)
            return self._login_server_screen_to_game(rev, st)
        finally:
            self.relog_active.clear()
            self._relog_busy.clear()
            self.walk_paused.clear()

    def _watch_disconnect(self, cfg, wst):
        """เช็คว่าเกมหาย/เด้งมาหน้าเมนูไหม แล้วกู้กลับเข้าเกมให้ — เรียกจากลูปเฝ้าตายทุกรอบ

        wst = ตัวนับสถานะข้ามรอบ  คืน False เมื่อกู้ไม่สำเร็จ (ผู้เรียกควรหยุดเฝ้า)"""
        now = time.time()
        title = self.bg_title.get().strip() or "SpiritVale"
        if not find_game_windows(title):
            wst["miss"] = wst.get("miss", 0) + 1
            if wst["miss"] < 3:   # หายแวบเดียว (สลับหน้าต่าง/จอดำชั่วคราว) — ยังไม่นับว่าหาย
                return True
            wst["miss"] = 0
            if self._game_open_do(cfg, self.revive_running, self._set_revive_status):
                wst["fail"] = 0
                self._resume_after_login()
                return True
            return self._retry_later(wst, "เปิดเกมกลับไม่สำเร็จ")
        wst["miss"] = 0
        if now < wst.get("menu_next", 0):
            return True
        wst["menu_next"] = now + 5.0   # สแกนภาพเต็มจอหนักกว่าเช็คหน้าต่าง — ทำห่างๆ พอ
        # ป๊อปอัพ 'ปิดเกมไหม?' ค้างอยู่ = อันตราย (เผลอคลิก Ok เกมปิด) ปิดทิ้งก่อนเสมอ
        if self._close_quit_popup():
            self._set_revive_status("🧹 เจอป๊อปอัพถามปิดเกมค้างอยู่ — ปิดให้แล้ว", ORANGE)
            return True
        menu = self._at_login_menu()
        if menu is None:
            return True
        at_char = menu == "char"
        self._set_revive_status("🔌 หลุดจากเกมมาหน้าเมนู — กำลังคลิกล็อกอินกลับเข้าเกม...", ORANGE)
        if self._login_menu_recover(cfg, self.revive_running, self._set_revive_status, at_char):
            wst["fail"] = 0
            self._resume_after_login()
            return True
        return self._retry_later(wst, "ล็อกอินกลับไม่สำเร็จ")

    RETRY_WAIT = 60.0     # กู้ไม่สำเร็จ รอเท่านี้แล้วลองใหม่ (เซิฟรีสตาร์ท/แพตช์ ใช้เวลา)
    RETRY_MAX = 10        # ลองซ้ำได้กี่ครั้งก่อนยอมหยุด (~10-20 นาที)

    def _retry_later(self, wst, why):
        """กู้เกมไม่สำเร็จ — อย่าเพิ่งหยุดทั้งระบบ ตั้งเวลาลองใหม่แทน

        เดิมพลาดครั้งเดียวหยุดถาวร ซึ่งเจอบ่อยมากตอนเซิฟรีสตาร์ท/แพตช์กลางดึก
        (ล็อกอินไม่ได้ชั่วคราวไม่กี่นาที แต่บอทดับทั้งคืน) — คืน True = เฝ้าต่อ,
        False = ยอมแพ้จริงหลังลองครบ  ระหว่างรอคง relog_active ไว้ให้ระบบอื่นพัก
        (ไม่งั้นบัพ/กดรัว/เดิน จะกดปุ่มใส่หน้าเมนู)"""
        wst["fail"] = wst.get("fail", 0) + 1
        if wst["fail"] >= self.RETRY_MAX:
            self._notify(f"⚠️ {why} — ลองแล้ว {wst['fail']} ครั้ง หยุดทำงานแล้ว มาดูหน่อย")
            self.after(0, self._stop_all_actions)
            return False
        wst["retry_at"] = time.time() + self.RETRY_WAIT
        self.relog_active.set()   # ยังไม่ได้อยู่ในเกม — ระบบอื่นห้ามกดปุ่ม
        # ห้ามตั้ง _relog_busy ตรงนี้ — แค่นั่งรอ ไม่มีเธรดกู้ทำงานจริง ถ้าตั้งไว้
        # ตัวปลดล็อกอัตโนมัติ/ปุ่มเริ่มเดิน-กดรัวจะเห็นว่า "งานจริงกำลังทำ" แล้วไม่ยอม
        # ปลดธงพักให้เลย = ทุกฟังก์ชันค้างถาวร (เจอจริง 2026-07-31)
        self._relog_busy.clear()
        self._set_revive_status(
            f"⏳ {why} (ครั้งที่ {wst['fail']}/{self.RETRY_MAX}) — "
            f"รอ {int(self.RETRY_WAIT)} วิ แล้วลองใหม่", ORANGE)
        self._push_mini_log(f"⏳ {why} — รอลองใหม่ ({wst['fail']}/{self.RETRY_MAX})")
        if wst["fail"] == 1:
            self._notify(f"⏳ {why} — บอทจะลองกู้เองทุก {int(self.RETRY_WAIT)} วิ")
        return True

    def _resume_after_login(self):
        """กลับเข้าเกมแล้ว — เปิดฟังก์ชันที่ติ๊ก 'เข้าเกมแล้วเปิดต่อ' ให้ (บัพ/กดรัว/เดิน)
        ฟังก์ชันที่เปิดค้างอยู่แล้วแค่พักระหว่างออก-เข้าเกม — กลับมาทำงานต่อเองเสมอ"""
        def go():
            if self.relog_start_buff.get() and not self.buff_running.is_set():
                self.toggle_buff()
            if self.aim_running.is_set():
                return   # โหมดฟาร์มเปิดอยู่ — ฟาร์มเดิน/ตีเองแล้ว ห้ามเปิดกดรัว/เดินมาแย่งปุ่ม
            if self.relog_start_spam.get() and not self.spammer_running.is_set():
                self.toggle_spammer()
            if self.relog_start_walk.get() and not self.walk_running.is_set():
                self.toggle_walk()
        self.after(0, go)

    # ---- สแกนรายชื่อตัวละครทั้งหมด + เลือกตัวที่จะใช้ตอนล็อกอินกลับ ----
    def _scan_login_chars(self):
        """สแกนช่องตัวละครจากหน้าเลือกตัวละคร แล้วเปิดหน้าต่างให้เลือกตัวที่จะล็อค

        กดตอนอยู่ในเกมได้ — จะออกจากระบบพาไปหน้าเลือกตัวละครให้เอง สแกนเสร็จพากลับเข้าเกม
        ถ้าเปิดหน้าเลือกตัวละครอยู่แล้วก็สแกนเฉยๆ (ไม่คลิกอะไรทั้งนั้น)"""
        if self._login_busy.is_set() or self.relog_active.is_set():
            return
        if self.revive_running.is_set() or self.aim_running.is_set():
            self.login_char_label.configure(
                text="⚠️ หยุดเฝ้าตาย/ฟาร์มก่อน แล้วค่อยสแกนตัวละคร", text_color=ORANGE)
            return
        self._login_busy.set()
        self.login_char_label.configure(text="🔍 กำลังสแกน...", text_color=ORANGE)
        threading.Thread(target=self._scan_login_chars_worker, daemon=True).start()

    def _scan_login_chars_worker(self):
        def st(text, color):
            self.after(0, lambda: self.login_char_label.configure(text=text, text_color=color))
        ev = threading.Event()   # ธง 'ทำต่อ' ให้ helper ใช้ (การสแกนไม่มีปุ่มยกเลิก)
        ev.set()
        went_out = False
        logged_out = False   # คลิกออกจากระบบไปแล้วจริง — ถ้าล้มหลังจากนี้ต้องพากลับเข้าเกม
        back_done = False    # พยายามพากลับเข้าเกมไปแล้ว (สำเร็จหรือไม่ก็ตาม)
        try:
            sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
            if not find_cue_any(grab_bgr((0, 0, sw, sh)), "play", 0.78):
                # ไม่ได้อยู่หน้าเลือกตัวละคร — ถ้าอยู่ในเกม ออกจากระบบไปหน้านั้นก่อน
                if not self._in_game_now():
                    st("⚠️ ต้องอยู่ในเกม หรือเปิดหน้าเลือกตัวละครไว้ ถึงจะสแกนได้", RED)
                    return
                self.relog_active.set()
                self._relog_busy.set()
                self.walk_paused.set()
                went_out = True
                wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
                if wins:
                    focus_window(wins[0][0])
                    time.sleep(0.4)
                st("🚪 กำลังออกไปหน้าเลือกตัวละครเพื่อสแกน...", ORANGE)
                hit = None
                for _ in range(3):
                    pydirectinput.press("esc")
                    hit = self._wait_login_cue("logout", ev, 4)
                    if hit:
                        break
                if not hit:
                    # อาจไปโดนป๊อปอัพ 'ปิดเกมไหม?' — ปิดทิ้งเสมอ (ปุ่ม Ok ข้างๆ = เกมปิด)
                    if self._close_quit_popup():
                        st("⚠️ กด Esc แล้วเจอป๊อปอัพถามปิดเกม — ปิดป๊อปอัพให้แล้ว", RED)
                    else:
                        st("⚠️ กด Esc แล้วไม่เจอปุ่มออกจากระบบ", RED)
                    return
                self._login_click(hit[0], hit[1])
                logged_out = True
                if not self._wait_login_cue("play", ev, 20, threshold=0.78):
                    st("⚠️ ออกจากระบบแล้วแต่ไม่ถึงหน้าเลือกตัวละคร", RED)
                    return
                time.sleep(1.0)
            frame = grab_bgr((0, 0, sw, sh))
            rows = []
            for i in range(10):   # เกมมีสูงสุด 10 ช่อง — เห็นครบบนจอไม่ต้องเลื่อน
                nx1, ny1, nx2, ny2 = char_name_box(i, sw, sh)
                name_bgr = frame[ny1:ny2, nx1:nx2]
                if not char_row_used(name_bgr):
                    continue
                rx1, ry1, rx2, ry2 = char_row_box(i, sw, sh)
                rows.append((i, frame[ry1:ry2, rx1:rx2].copy(), name_bgr.copy()))
            if not rows:
                st("⚠️ ไม่เจอตัวละครสักช่อง — อยู่หน้าเลือกตัวละครจริงไหม?", RED)
                return
            if went_out:
                # พากลับเข้าเกมก่อน (ตัวที่เกมเลือกอยู่) แล้วค่อยเปิดหน้าต่างให้เลือก
                back_done = True
                if not self._login_char_screen_to_game(ev, st):
                    st("⚠️ สแกนได้แล้ว แต่พากลับเข้าเกมไม่สำเร็จ — กดเข้าเกมเองด้วย", RED)
            self.after(0, lambda: self._show_char_picker(rows))
        finally:
            if logged_out and not back_done:
                # ล้มกลางทางหลังออกจากระบบไปแล้ว — พยายามพากลับเข้าเกม
                # ไม่ทิ้งตัวละครค้างนอกเกมทั้งที่ผู้ใช้แค่กดสแกน
                try:
                    self._login_char_screen_to_game(ev, st)
                except Exception:
                    pass
            if went_out:
                self.relog_active.clear()
                self._relog_busy.clear()
                self.walk_paused.clear()
            self._login_busy.clear()

    def _show_char_picker(self, rows):
        """หน้าต่างเลือกตัวละคร — โชว์ภาพแถวที่สแกนได้ คลิกเลือกตัวที่จะให้บอทใช้ล็อกอินกลับ"""
        from PIL import Image
        win = ctk.CTkToplevel(self)
        win.title("เลือกตัวละครที่จะใช้ล็อกอินกลับ")
        win.attributes("-topmost", True)
        win.geometry("470x540")
        win.protocol("WM_DELETE_WINDOW",
                     lambda: (self._refresh_login_char_label(), win.destroy()))
        ctk.CTkLabel(win, text=f"เจอตัวละคร {len(rows)} ตัว — คลิกตัวที่จะให้บอทเลือกทุกครั้งที่ล็อกอินกลับ",
                     wraplength=430).pack(padx=10, pady=(10, 4))
        list_fr = ctk.CTkScrollableFrame(win, width=430, height=380)
        list_fr.pack(fill="both", expand=True, padx=10, pady=4)
        for idx, row_bgr, name_bgr in rows:
            h, w = row_bgr.shape[:2]
            img = Image.fromarray(row_bgr[:, :, ::-1])
            cimg = ctk.CTkImage(light_image=img, dark_image=img,
                                size=(int(w * 0.72), int(h * 0.72)))
            ctk.CTkButton(list_fr, image=cimg, text="", fg_color="#333333",
                          hover_color="#444466",
                          command=lambda i=idx, nb=name_bgr: self._pick_login_char(i, nb, win)
                          ).pack(fill="x", pady=3)
        ctk.CTkButton(win, text="ไม่ล็อค — ใช้ตัวล่าสุดที่เล่น (เกมเลือกให้)", fg_color="#444444",
                      hover_color="#555555",
                      command=lambda: self._pick_login_char(-1, None, win)
                      ).pack(fill="x", padx=10, pady=(4, 10))

    def _pick_login_char(self, idx, name_bgr, win):
        """จำตัวละครที่เลือก: เก็บภาพชื่อไว้เทียบหาแถวตอนล็อกอินกลับ + จำเลขช่องกันเหนียว"""
        self._relog_char_idx = idx
        if idx >= 0 and name_bgr is not None:
            try:
                from PIL import Image
                Image.fromarray(name_bgr[:, :, ::-1]).save(LOGIN_CHAR_FILE)
            except OSError:
                pass
        else:
            try:
                os.remove(LOGIN_CHAR_FILE)
            except OSError:
                pass
        self._save_config()
        self._refresh_login_char_label()
        win.destroy()

    def _refresh_login_char_label(self):
        idx = self._relog_char_idx
        if idx is None or idx < 0:
            kw = {}
            if self._login_char_img is not None:
                # customtkinter 6.0: configure(image=None) ไม่ลบรูปเดิมออกจริง (no-op)
                # — สลับเป็นรูปใสจิ๋วแทน รูปชื่อเก่าจะได้ไม่ค้างบน label
                from PIL import Image
                blank = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
                self._login_char_img = ctk.CTkImage(light_image=blank, dark_image=blank,
                                                    size=(1, 1))
                kw["image"] = self._login_char_img
            self.login_char_label.configure(
                text="ยังไม่ล็อคตัวละคร — ใช้ตัวล่าสุดที่เกมเลือกให้",
                text_color="#888888", **kw)
            return
        img = None
        try:
            from PIL import Image
            pil = Image.open(LOGIN_CHAR_FILE).convert("RGB")
            img = ctk.CTkImage(light_image=pil, dark_image=pil,
                               size=(int(pil.width * 0.66), int(pil.height * 0.66)))
        except Exception:
            pass
        self._login_char_img = img   # เก็บอ้างอิงไว้ กันภาพโดนเก็บกวาดหายจาก label
        self.login_char_label.configure(image=img, compound="right",
                                        text=f"✅ ล็อคช่องที่ {idx + 1}: ", text_color=GREEN)

    # ---- สแกนรายชื่อเซิฟเวอร์ + เลือกเซิฟที่จะใช้ตอนล็อกอินกลับ ----
    def _scan_login_servers(self):
        """สแกนรายชื่อเซิฟจากหน้าเลือกเซิฟเวอร์ แล้วเปิดหน้าต่างให้เลือกเซิฟที่จะล็อค

        กดได้ 3 ที่: ในเกม (ออกไปดูแล้วพากลับเข้าเกมเอง) / หน้าเลือกตัวละคร (กดกลับไปดู
        แล้วเชื่อมต่อกลับมาหน้าตัวละครให้) / หน้าเลือกเซิฟ (สแกนเฉยๆ ไม่คลิกอะไร)"""
        if self._login_busy.is_set() or self.relog_active.is_set():
            return
        if self.revive_running.is_set() or self.aim_running.is_set():
            self.login_server_label.configure(
                text="⚠️ หยุดเฝ้าตาย/ฟาร์มก่อน แล้วค่อยสแกนเซิฟ", text_color=ORANGE)
            return
        self._login_busy.set()
        self.login_server_label.configure(text="🔍 กำลังสแกน...", text_color=ORANGE)
        threading.Thread(target=self._scan_login_servers_worker, daemon=True).start()

    def _scan_login_servers_worker(self):
        def st(text, color):
            self.after(0, lambda: self.login_server_label.configure(text=text, text_color=color))
        ev = threading.Event()   # ธง 'ทำต่อ' ให้ helper ใช้ (การสแกนไม่มีปุ่มยกเลิก)
        ev.set()
        went_out = False    # ออกมาจากในเกม — จบแล้วต้องพากลับเข้าเกม
        from_char = False   # มาจากหน้าเลือกตัวละคร — จบแล้วเชื่อมต่อกลับหน้าตัวละคร
        moved = False       # ขยับออกจากหน้าเดิมไปแล้ว (ล้มกลางทางต้องพากลับ)
        back_done = False   # จัดการพากลับไปแล้ว (สำเร็จหรือไม่ก็ตาม)
        try:
            sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
            frame = grab_bgr((0, 0, sw, sh))
            if not find_cue_any(frame, "connect", 0.78):
                if find_cue_any(frame, "play", 0.78):
                    # อยู่หน้าเลือกตัวละคร — กดปุ่มกลับไปหน้าเลือกเซิฟ
                    from_char = True
                    wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
                    if wins:
                        focus_window(wins[0][0])
                        time.sleep(0.3)
                    moved = True
                    if not self._login_goto_server_screen(ev, st):
                        return
                elif self._in_game_now():
                    # อยู่ในเกม — ออกจากระบบไปหน้าเลือกเซิฟก่อน
                    self.relog_active.set()
                    self._relog_busy.set()
                    self.walk_paused.set()
                    went_out = True
                    wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
                    if wins:
                        focus_window(wins[0][0])
                        time.sleep(0.4)
                    st("🚪 กำลังออกไปหน้าเลือกเซิฟเพื่อสแกน...", ORANGE)
                    hit = None
                    for _ in range(3):
                        pydirectinput.press("esc")
                        hit = self._wait_login_cue("logout", ev, 4)
                        if hit:
                            break
                    if not hit:
                        # อาจไปโดนป๊อปอัพ 'ปิดเกมไหม?' — ปิดทิ้ง (ปุ่ม Ok ข้างๆ = เกมปิด)
                        if self._close_quit_popup():
                            st("⚠️ กด Esc แล้วเจอป๊อปอัพถามปิดเกม — ปิดป๊อปอัพให้แล้ว", RED)
                        else:
                            st("⚠️ กด Esc แล้วไม่เจอปุ่มออกจากระบบ", RED)
                        return
                    self._login_click(hit[0], hit[1])
                    moved = True
                    if not self._wait_login_cue("back", ev, 20):
                        st("⚠️ ออกจากระบบแล้วแต่ไม่ถึงหน้าเลือกตัวละคร", RED)
                        return
                    time.sleep(0.5)
                    if not self._login_goto_server_screen(ev, st):
                        return
                else:
                    st("⚠️ ต้องอยู่ในเกม / หน้าเลือกตัวละคร / หน้าเลือกเซิฟ ถึงจะสแกนได้", RED)
                    return
                time.sleep(1.5)   # รอรายชื่อเซิฟ/ping ขึ้นครบก่อนแคป
            frame = grab_bgr((0, 0, sw, sh))
            rows = []
            for i in range(5):   # ตารางเซิฟ 5 แถวคงที่: SEA/OCE/EU/NA/SA
                rx1, ry1, rx2, ry2 = server_row_box(i, sw, sh)
                nx1, ny1, nx2, ny2 = server_name_box(i, sw, sh)
                rows.append((i, frame[ry1:ry2, rx1:rx2].copy(),
                             frame[ny1:ny2, nx1:nx2].copy()))
            # พากลับที่เดิมก่อน แล้วค่อยเปิดหน้าต่างให้เลือก (กันหน้าต่างบังจุดที่ต้องคลิก)
            back_done = True
            if went_out:
                if not (self._login_server_screen_to_game(ev, st)
                        or self._login_char_screen_to_game(ev, st)):
                    st("⚠️ สแกนได้แล้ว แต่พากลับเข้าเกมไม่สำเร็จ — กดเข้าเกมเองด้วย", RED)
            elif from_char:
                self._login_server_screen_to_game(ev, st, stop_at_char=True)
            self.after(0, lambda: self._show_server_picker(rows))
        finally:
            if moved and not back_done:
                # ล้มกลางทาง — พากลับที่เดิมตาม "จอที่ค้างอยู่จริง" (อาจค้างหน้าเลือก
                # ตัวละคร ไม่ใช่หน้าเซิฟ) ไม่งั้นรอเก้อแล้วทิ้งตัวละครค้างนอกเกม
                try:
                    sw2, sh2 = self.winfo_screenwidth(), self.winfo_screenheight()
                    at_char = find_cue_any(grab_bgr((0, 0, sw2, sh2)),
                                           "play", 0.78) is not None
                    if not went_out:
                        if not at_char:
                            self._login_server_screen_to_game(ev, st, stop_at_char=True)
                    elif at_char:
                        self._login_char_screen_to_game(ev, st)
                    elif not self._login_server_screen_to_game(ev, st):
                        self._login_char_screen_to_game(ev, st)
                except Exception:
                    pass
            if went_out:
                self.relog_active.clear()
                self._relog_busy.clear()
                self.walk_paused.clear()
            self._login_busy.clear()

    def _show_server_picker(self, rows):
        """หน้าต่างเลือกเซิฟ — โชว์แถวที่สแกนได้ (เห็น ping/จำนวนคน) คลิกเซิฟที่จะล็อค"""
        from PIL import Image
        win = ctk.CTkToplevel(self)
        win.title("เลือกเซิฟเวอร์ที่จะใช้ล็อกอินกลับ")
        win.attributes("-topmost", True)
        win.geometry("560x420")
        # ปิดด้วยปุ่ม X ก็ต้องล้างข้อความ 'กำลังสแกน...' บนแท็บ ไม่ให้ค้างเข้าใจผิดว่ายังทำงาน
        win.protocol("WM_DELETE_WINDOW",
                     lambda: (self._refresh_login_server_label(), win.destroy()))
        ctk.CTkLabel(win, text="คลิกเซิฟที่จะให้บอทเลือกทุกครั้งที่ล็อกอินกลับ "
                               f"(ตอนนี้ล็อคช่องที่ {self._relog_server_idx + 1})",
                     wraplength=520).pack(padx=10, pady=(10, 4))
        for idx, row_bgr, name_bgr in rows:
            h, w = row_bgr.shape[:2]
            img = Image.fromarray(row_bgr[:, :, ::-1])
            cimg = ctk.CTkImage(light_image=img, dark_image=img,
                                size=(int(w * 0.72), int(h * 0.72)))
            ctk.CTkButton(win, image=cimg, text="", fg_color="#333333",
                          hover_color="#444466",
                          command=lambda i=idx, nb=name_bgr: self._pick_login_server(i, nb, win)
                          ).pack(fill="x", padx=10, pady=3)

    def _pick_server_name(self, name):
        """เลือกเซิฟจากรายชื่อในโปรแกรม -> จำเลขช่องไว้ใช้ตอนล็อกอินกลับ"""
        try:
            self._relog_server_idx = list(SERVERS).index(name)
        except ValueError:
            self._relog_server_idx = 0
        self._save_config()
        self.login_server_label.configure(
            text=f"✅ จะเลือก {name} (ช่องที่ {self._relog_server_idx + 1}) ทุกครั้งที่ล็อกอินกลับ",
            text_color=GREEN)

    def _relog_channel_idx(self):
        """แชนแนลที่ตั้งให้สลับไปหลังล็อกอินกลับ (None = ไม่เปลี่ยน)"""
        v = self.relog_channel.get() if hasattr(self, "relog_channel") else "ไม่เปลี่ยน"
        return (int(v) - 1) if v.isdigit() else None

    def _pick_login_server(self, idx, name_bgr, win):
        """จำเซิฟที่เลือก: เก็บภาพชื่อภูมิภาคไว้เทียบหาแถวตอนล็อกอินกลับ + จำเลขช่องกันเหนียว"""
        self._relog_server_idx = idx
        self._login_server_tpl_idx = idx     # ภาพที่กำลังจะเซฟเป็นของเซิฟช่องนี้
        try:
            from PIL import Image
            Image.fromarray(name_bgr[:, :, ::-1]).save(LOGIN_SERVER_FILE)
        except OSError:
            pass
        self._save_config()
        self._refresh_login_server_label()
        win.destroy()

    def _refresh_login_server_label(self):
        img = None
        try:
            from PIL import Image
            pil = Image.open(LOGIN_SERVER_FILE).convert("RGB")
            img = ctk.CTkImage(light_image=pil, dark_image=pil,
                               size=(int(pil.width * 0.66), int(pil.height * 0.66)))
        except Exception:
            pass
        self._login_server_img = img   # เก็บอ้างอิงไว้ กันภาพโดนเก็บกวาดหายจาก label
        if img is not None:
            self.login_server_label.configure(
                image=img, compound="right",
                text=f"✅ ล็อคเซิฟช่องที่ {self._relog_server_idx + 1}: ", text_color=GREEN)
        else:
            self.login_server_label.configure(
                text="ยังไม่ล็อคเซิฟ — ใช้เซิฟที่เกมเลือกค้างไว้ (เซิฟที่เล่นอยู่)",
                text_color="#888888")

    def _revive_do(self, cfg, running_ev=None, status_fn=None):
        """จัดการ 1 รอบการตาย: กดเกิดใหม่ → รอฟื้น → (เล่นมาโครวาร์ป) → เดินกลับจุดฟาร์ม

        โหมดออกเกมเข้าใหม่ (สวิตช์ 🔁): ข้ามการกดเกิดใหม่ — ปิดเกมแล้วล็อกอินกลับแทน
        เกิดจุดเดิมเลือดเต็ม เหลือแค่ร่ายบัพใหม่แล้วฟาร์มต่อ (ไม่ต้องวาร์ป/เดินกลับ)

        รับ running_ev/status_fn ได้ ให้ทั้งแท็บเกิดใหม่ (revive_running) และโหมดฟาร์ม
        (aim_running) เรียกใช้ร่วมกัน — ตอนฟาร์มตายจะหยุดฟาร์ม มาทำ flow นี้จนกลับถึงจุด"""
        rev = running_ev or self.revive_running
        st = status_fn or self._set_revive_status
        region = cfg["region"]
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        relogged = False
        if bool(self.relog_on.get()):
            if self.relog_mode.get() == "logout":
                ok = self._relog_logout_do(cfg, rev, st)
            elif self._relog_macro:
                ok = self._relog_do(cfg, rev, st)
            else:
                ok = None   # วิธีปิดเกมแต่ยังไม่อัดมาโคร — กดเกิดใหม่แบบธรรมดาแทน
                st("⚠️ วิธีปิดเกมเปิดใหม่ต้องอัดมาโครล็อกอินก่อน — ใช้วิธีกดเกิดใหม่แทน", ORANGE)
                self._sleep_unless_stopped(rev, 1.5)
            if ok is False:
                # ล็อกอินกลับไม่ผ่านรอบนี้ — ห้ามหยุดถาวร (เซิฟรีสตาร์ท/โหลดช้า เดี๋ยวก็กลับมา)
                # คงธง relog_active ไว้ให้ระบบอื่นพัก (กันกดปุ่มใส่หน้าเมนู) แล้วให้ลูป
                # เฝ้าตายเป็นคนลองกู้ใหม่เอง (_watch_disconnect → _retry_later)
                self.relog_active.set()
                self._relog_busy.clear()   # ไม่มีเธรดทำงานจริงแล้ว — ให้ตัวปลดล็อกดูแลต่อ
                self.walk_paused.set()
                st("⏳ ล็อกอินกลับไม่สำเร็จรอบนี้ — พักระบบไว้ก่อน เดี๋ยวลองกู้ใหม่ให้เอง",
                   ORANGE)
                self._push_mini_log("⏳ ล็อกอินกลับไม่สำเร็จ — จะลองใหม่เอง")
                return False
            relogged = bool(ok)
        if not relogged:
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
                # ยืนยันจากไอคอนมุมซ้ายบนว่าบัพขึ้นจริง (กดแล้วไม่ติดก็จะได้รู้)
                need = self._buff_full_n()
                if need:
                    self._sleep_unless_stopped(rev, 1.0)
                    have, _z = self.count_buff_icons()
                    if have >= need:
                        st(f"🛡 บัพครบแล้ว ({have}/{need} ไอคอน) — ฟาร์มต่อได้", GREEN)
                    else:
                        st(f"⚠️ ร่ายบัพแล้วแต่ไอคอนไม่ครบ ({have}/{need}) — มานาไม่พอ/สกิลติดคูลดาวน์?",
                           ORANGE)
        if relogged:
            # รอให้โหลดเข้าโลกเกมจริงก่อน (สูงสุด 20 วิ) — บัพที่ร่ายใส่จอโหลดจะหายเปล่า
            for _ in range(20):
                if not rev.is_set() or minimap_visible(grab_bgr(region)):
                    break
                self._sleep_unless_stopped(rev, 1.0)
            # เข้าเกมกลับมาแล้ว — เปิดฟังก์ชันที่ติ๊ก 'เข้าเกมแล้วเปิดต่อ' ให้ (บัพ/กดรัว/เดิน)
            self._resume_after_login()
        # เล่นมาโครวาร์ปก่อน (ถ้าอัดไว้) — เผื่อเกิดใหม่คนละแมพ ต้องเปิดแผนที่วาร์ปกลับ
        # (โหมดออกเกมเข้าใหม่เกิดจุดเดิมอยู่แล้ว — ไม่ต้องวาร์ป)
        if self._warp_macro and not relogged:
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
        self._relog_busy.set()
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
            self._relog_busy.clear()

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
            self._pad_pick_btn(row, key, width=30).pack(side="left", padx=(2, 0))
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

        ctk.CTkLabel(box, text="💡 โหมด 🎯 ส่งปุ่มเข้าเกมโดยตรง (แท็บปุ่มลัด) ใช้กับฮีลได้ — เฝ้าเลือดไป ใช้เครื่องทำอย่างอื่นไป",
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
        # ลูปฮีลอ่านเลือดทุก ~0.15 วิ — สถานะซ้ำห้ามยิงเข้าคิว UI (เหตุผลเดียวกับ
        # _set_walk_status: คิวถมแล้วทั้งแอปอืด)
        key = (text, color)
        if getattr(self, "_heal_status_last", None) == key:
            return
        self._heal_status_last = key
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
                if self.relog_active.is_set():
                    # กำลังออกเกมเข้าใหม่ — หน้าล็อกอินไม่มีแถบเลือด ห้ามกดปุ่มมั่ว
                    self._set_heal_status("⏸ พักฮีล — กำลังออกเกมเข้าใหม่", ORANGE)
                    while self.relog_active.is_set() and self.heal_running.is_set():
                        time.sleep(0.3)
                    if bg_hwnd:   # หน้าต่างเกมเปิดใหม่ = hwnd เดิมตายแล้ว ต้องหาใหม่
                        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
                        if wins:
                            bg_hwnd = wins[0][0]
                            origin = window_origin(bg_hwnd)
                    bars = {"hp": None, "mp": None}   # ตำแหน่งแถบอาจขยับ — หาใหม่
                    continue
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
                    if peaks[kind] >= scale_len(40):
                        pcts[kind] = w / peaks[kind] * 100
                if miss:
                    self._set_heal_status(f"🔍 หาแถบ{'/'.join(miss)}ไม่เจอ — เปิดเกมให้เห็น (ลองใหม่ทุก 5 วิ)", ORANGE)
                    self._sleep_unless_stopped(self.heal_running, 0.3)
                    continue
                pressed = []
                for r in rows:
                    pct = pcts.get(r["bar"])
                    # ตายแล้ว (เลือด 0) กดยาไปก็ไม่มีผล แถมไปแย่งจังหวะระบบเกิดใหม่ที่กำลัง
                    # กด Esc → ออกจากระบบ ทำให้ดูเหมือนเฝ้าตายช้า/ไม่ทำงาน (ผู้ใช้เจอจริง)
                    if r["bar"] == "hp" and pct is not None and pct <= 1:
                        continue
                    if pct is not None and pct < r["pct"] and now >= r["next"]:
                        try:
                            self._press_token(r["key"], bg_hwnd)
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

        prow = ctk.CTkFrame(box)
        prow.pack(fill="x", pady=(2, 6))
        ctk.CTkLabel(prow, text="👤 โปรไฟล์", font=ctk.CTkFont(size=14, weight="bold")
                     ).pack(side="left", padx=(12, 6), pady=8)
        self.profile_pick = ctk.CTkOptionMenu(prow, values=self._profile_names() or ["(ยังไม่มี)"],
                                              width=170)
        self.profile_pick.pack(side="left", padx=2)
        ctk.CTkButton(prow, text="📂 โหลด", width=80, fg_color="#444444",
                      hover_color="#555555", command=self._load_profile
                      ).pack(side="left", padx=4)
        self.profile_name = ctk.CTkEntry(prow, width=150, placeholder_text="ชื่อโปรไฟล์ เช่น พระ")
        self.profile_name.pack(side="left", padx=(14, 2))
        ctk.CTkButton(prow, text="💾 บันทึก", width=90, fg_color="#444444",
                      hover_color="#555555", command=self._save_profile
                      ).pack(side="left", padx=4)
        self.profile_label = ctk.CTkLabel(box, text="เก็บการตั้งค่าทั้งหมดไว้เป็นชุดๆ ต่อตัวละคร — "
                                          "สลับตัวละครแล้วโหลดโปรไฟล์ ไม่ต้องตั้งใหม่",
                                          text_color="#888888")
        self.profile_label.pack(anchor="w", padx=14)

        self._notify_box = box    # ให้ส่วนแจ้งเตือน/บอท Discord มาสร้างในแท็บนี้
        self.hotkey_btns = {}
        box_hk = self._collapsible(box, "⌨️ ตารางปุ่มลัดทั้งหมด (กดเพื่อกาง/พับ)")
        for action, label in HOTKEY_ACTIONS:
            row = ctk.CTkFrame(box_hk)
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
        # ปุ่ม "⚡ ตั้งคอมโบที่ดีที่สุด" ถูกถอดตามคำสั่งผู้ใช้ 2026-08-01 —
        # label ยังสร้างไว้ (ไม่ pack) เพราะ _apply_best_combo อ้างถึง
        best_row = ctk.CTkFrame(box)
        self.best_combo_label = ctk.CTkLabel(best_row, text="", text_color="#888888",
                                             justify="left")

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

        # ---- กันเม้าส์เบิ้ล (อยู่เหนือแถวส่งปุ่มเข้าเกม) ----
        debf = ctk.CTkFrame(box)
        debf.pack(side="bottom", fill="x", pady=(8, 2))
        row_d = ctk.CTkFrame(debf, fg_color="transparent")
        row_d.pack(fill="x", padx=8, pady=(6, 0))
        self.debounce_switch = ctk.CTkSwitch(
            row_d, text="🛡️ กันเม้าส์เบิ้ล — เม้าส์เสียชอบคลิกซ้ำเอง กลืนคลิกที่มาถี่เกินทิ้ง",
            font=ctk.CTkFont(size=13), command=self._toggle_debounce)
        self.debounce_switch.pack(side="left", padx=4)
        ctk.CTkLabel(row_d, text="เกณฑ์").pack(side="left", padx=(12, 4))
        self.debounce_ms = ctk.CTkEntry(row_d, width=60, justify="center")
        self.debounce_ms.insert(0, "80")
        self.debounce_ms.pack(side="left")
        self.debounce_ms.bind("<FocusOut>", lambda _e: self._save_config())
        ctk.CTkLabel(row_d, text="ms").pack(side="left", padx=(4, 0))
        self.debounce_label = ctk.CTkLabel(debf, text="กันทั้งเครื่อง — ดับเบิลคลิกตั้งใจ (ช้ากว่าเกณฑ์) "
                                           "กับคลิกจากมาโครเราไม่โดนบล็อก",
                                           text_color="#888888", anchor="w")
        self.debounce_label.pack(fill="x", padx=12, pady=(2, 6))

    # ------------------------------------------------------ กันเม้าส์เบิ้ล ----
    def _deb_read_thr(self):
        """อ่านเกณฑ์ ms จากช่องกรอก (เรียกจาก main thread เท่านั้น) -> แคชไว้"""
        try:
            self._deb_thr = max(20, min(500, int(float(self.debounce_ms.get()))))
        except (ValueError, tk.TclError):
            self._deb_thr = 80
        return self._deb_thr

    def _toggle_debounce(self):
        if self.debounce_switch.get():
            if not self._deb_ev.is_set():
                self._deb_read_thr()
                self._deb_ev.set()
                threading.Thread(target=self._debounce_loop, daemon=True).start()
        else:
            self._deb_ev.clear()
        self._save_config()

    def _debounce_loop(self):
        """ฮุคเม้าส์ระดับล่างทั้งเครื่อง กลืนคลิกจริงที่มาถี่กว่าเกณฑ์ (เม้าส์เสีย)

        เธรดที่ตั้งฮุคต้องปั๊มข้อความตลอด ไม่งั้น Windows รอไม่ไหวแล้วถอดฮุคทิ้ง
        เลยใช้ GetMessage บล็อกจริง + timer 200ms ปลุกมาเช็คธงหยุด/อัพเดตตัวเลข"""
        ev = self._deb_ev
        blocked = {"n": 0}
        last = {"left": 0, "right": 0}
        skip_up = {"left": False, "right": False}

        def proc(n_code, w_param, l_param):
            if n_code >= 0:
                info = ctypes.cast(l_param, ctypes.POINTER(MSLLHOOKSTRUCT)).contents
                if not (info.flags & LLMHF_INJECTED):   # คลิกจากมาโครปล่อยผ่านเสมอ
                    btn = _DEB_DOWN.get(w_param)
                    if btn:
                        # info.time เป็น DWORD (วนทุก ~49 วัน) — ลบแบบ mod 32 บิต
                        if (info.time - last[btn]) & 0xFFFFFFFF < self._deb_thr:
                            blocked["n"] += 1
                            skip_up[btn] = True   # กลืนคู่ down+up กันปุ่มค้าง/up ลอย
                            return 1
                        last[btn] = info.time
                    else:
                        btn = _DEB_UP.get(w_param)
                        if btn and skip_up[btn]:
                            skip_up[btn] = False
                            return 1
            return _user32.CallNextHookEx(None, n_code, w_param, l_param)

        proc_ref = _HOOKPROC(proc)    # เก็บอ้างอิงไว้ กัน callback โดน GC ระหว่างใช้
        hook = _user32.SetWindowsHookExW(WH_MOUSE_LL, proc_ref, None, 0)
        if not hook:
            ev.clear()
            self.after(0, lambda: (self.debounce_switch.deselect(),
                                   self.debounce_label.configure(
                                       text="⚠️ ตั้งฮุคเม้าส์ไม่สำเร็จ", text_color=ORANGE)))
            return
        timer = _user32.SetTimer(None, 0, 200, None)
        msg = ctypes.wintypes.MSG()
        shown = -1
        try:
            while ev.is_set():
                r = _user32.GetMessageW(ctypes.byref(msg), None, 0, 0)
                if r == 0 or r == -1:
                    break
                _user32.DispatchMessageW(ctypes.byref(msg))
                if blocked["n"] != shown:
                    shown = blocked["n"]
                    txt = (f"🛡️ กำลังกัน: คลิกซ้ำเร็วกว่า {self._deb_thr}ms โดนกลืน — "
                           f"บล็อกไปแล้ว {shown} ครั้ง")
                    self.after(0, lambda t=txt: self.debounce_label.configure(
                        text=t, text_color=GREEN))
        finally:
            if timer:
                _user32.KillTimer(None, timer)
            _user32.UnhookWindowsHookEx(hook)
            del proc_ref
            self.after(0, lambda: self.debounce_label.configure(
                text="ปิดอยู่ — เปิดสวิตช์เพื่อกันคลิกเบิ้ลทั้งเครื่อง", text_color="#888888"))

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
                  "anchor": "จุดยืน", "aim": "บอท",
                  "revive": "ตายเกิดใหม่", "heal": "ฮีลเลือด", "grabmon": "เก็บรูปมอน",
                  "wasdpad": "คุมเอง", "combo": "ปุ่มรวม"}
        # แถบล่างโชว์เฉพาะปุ่มที่ตั้งไว้แล้ว (ปุ่มรวมยังไม่ตั้งก็ไม่ต้องโชว์)
        self.footer_label.configure(text="ปุ่มลัด:  " + "  |  ".join(
            f"{self._hk(a)} {labels.get(a, a)}" for a, _ in HOTKEY_ACTIONS
            if self.hotkeys.get(a)))

    # ----------------------------------------------------------- สถานะ ----
    def _set_status(self, text, color):
        key = (text, color)
        if getattr(self, "_status_last", None) == key:
            return   # สถานะหัวแอปเดิม — ไม่วาดซ้ำ
        self._status_last = key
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
                # เตือนให้เห็นทุกทาง — คนกดจากปุ่มลัด (F6) มองไม่เห็นการ์ดคลิก (บทเรียน
                # จริงจาก notebook ผู้ใช้: "กดแล้วไม่ทำงาน" ทั้งที่โปรแกรมแค่รอเลือกจุด)
                self.pos_label.configure(text="⚠️ ยังไม่ได้เลือกจุด — กดปุ่ม 'เลือกจุด' ก่อน")
                self._set_status("⚠️ คลิกรัวยังไม่เริ่ม: ยังไม่ได้เลือกจุด — ไปที่หมวดคลิก กด '🎯 เลือกจุด'", ORANGE)
                self._push_mini_log("⚠️ คลิกรัวไม่เริ่ม — ยังไม่ได้เลือกจุด")
                return
            bg_hwnd = None
            if self.bg_switch.get():
                if fixed is None:
                    self.pos_label.configure(
                        text="⚠️ โหมดส่งเข้าเกมโดยตรงต้องใช้ 'จุดที่กำหนด' — เลือกจุดในเกมก่อน")
                    self._set_status("⚠️ คลิกรัวยังไม่เริ่ม: เปิด 🎯 ส่งเข้าเกมอยู่ ต้องเปลี่ยนเป็น 'จุดที่กำหนด' "
                                     "แล้วกด '🎯 เลือกจุด' ในเกมก่อน (หรือปิดสวิตช์ 🎯)", ORANGE)
                    self._push_mini_log("⚠️ คลิกรัวไม่เริ่ม — โหมด 🎯 ต้องเลือกจุดก่อน")
                    return
                bg_hwnd = self._bg_target()
                if not bg_hwnd:
                    return
            elif self._game_is_elevated():
                # โหมดคลิกปกติ: Windows ก็บล็อกคลิกเข้าโปรแกรมแอดมินเหมือนกัน —
                # เตือนไว้แต่ไม่ห้ามเริ่ม (ผู้ใช้อาจตั้งใจคลิกโปรแกรมอื่นที่ไม่ใช่เกม)
                self._set_status("⚠️ เกมเปิดแบบ Run as administrator — คลิกอาจไม่เข้าเกม "
                                 "ให้เปิด EasyMacro แบบแอดมินด้วย", ORANGE)
                self._push_mini_log("⚠️ เกมเป็นแอดมิน — คลิกอาจไม่เข้าเกม")
            self._unstick_if_idle("เริ่มคลิกรัว")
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
            if self.relog_active.is_set():
                # กำลังออก-เข้าเกม — พักคลิก (เดี๋ยวไปคลิกใส่หน้าเลือกเซิฟ/ตัวละคร)
                while self.relog_active.is_set() and self.clicker_running.is_set():
                    time.sleep(0.3)
                if bg_hwnd:   # เกมอาจถูกเปิดหน้าต่างใหม่ระหว่างออก-เข้าเกม — หาใหม่
                    wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
                    if wins:
                        bg_hwnd = wins[0][0]
                continue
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
            keys = [k.strip() for k in self.spam_keys.get().split(",") if k.strip()]
            # ปุ่มจอยที่คลิกเลือกไว้บนรูปจอย — ต่อท้ายคิวเดียวกัน กดวนสลับกับคีย์บอร์ด
            keys += ["pad:" + n for n, *_ in self.PAD_MAP if n in self.pad_spam]
            if not keys:
                return
            if any(k.lower().startswith("pad:") for k in keys) and not self._pad.start(
                    on_log=self._push_mini_log):
                self._push_mini_log("🎮 เปิดจอยเสมือนไม่ได้ — กดรัวเฉพาะปุ่มคีย์บอร์ด")
                keys = [k for k in keys if not k.lower().startswith("pad:")]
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
            self._unstick_if_idle("เริ่มกดปุ่มรัว")
            self.spammer_running.set()
            threading.Thread(target=self._spammer_loop,
                             args=(keys, interval, bg_hwnd), daemon=True).start()
        self._update_spammer_ui()

    def _spammer_loop(self, keys, interval, bg_hwnd=None):
        i = 0
        while self.spammer_running.is_set():
            if self.relog_active.is_set():
                # กำลังออก-เข้าเกม — พักกดปุ่ม (เดี๋ยวไปพิมพ์ใส่หน้าเลือกเซิฟ/ตัวละคร)
                while self.relog_active.is_set() and self.spammer_running.is_set():
                    time.sleep(0.3)
                if bg_hwnd:   # เกมอาจถูกเปิดหน้าต่างใหม่ = hwnd เดิมตายแล้ว ต้องหาใหม่
                    wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
                    if wins:
                        bg_hwnd = wins[0][0]
                continue
            try:
                if bg_hwnd and not _user32.IsWindow(bg_hwnd):
                    break   # หน้าต่างเกมถูกปิดไปแล้ว — หยุดเอง
                # กำลังร่ายบัพหลักอยู่ — พักกดรัวก่อน ไม่งั้นปุ่มชนกันบัพไม่ติด
                # (ผู้ใช้เจอจริง 2026-07-30: เปิดกดรัวแล้วบัพแทบไม่เคยติด)
                while self.buff_casting.is_set() and self.spammer_running.is_set():
                    time.sleep(0.1)
                self._press_token(keys[i % len(keys)], bg_hwnd)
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
        self.relog_active.clear()
        self._relog_busy.clear()
        self.buff_casting.clear()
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

    def _game_focused(self):
        """หน้าต่างเกมโฟกัสอยู่ไหม — ไว้กันปุ่มเดิน (WASD ของจริง) หลุดไปลงโปรแกรมอื่น"""
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        return bool(wins) and _user32.GetForegroundWindow() == wins[0][0]

    def _game_is_elevated(self):
        """เกมเปิดแบบ Run as administrator (แล้วเราไม่ใช่) หรือเปล่า — ยิง WM_NULL เช็ค"""
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        if not wins:
            return False
        _k32 = ctypes.windll.kernel32
        _k32.SetLastError(0)
        return (not _user32.PostMessageW(wins[0][0], 0, 0, 0)
                and _k32.GetLastError() == 5)

    def _bg_target(self):
        """คืน hwnd ของหน้าต่างเกม ถ้าเปิดโหมดส่งตรงอยู่ (None = โหมดปกติ/หาไม่เจอ)"""
        if not self.bg_switch.get():
            return None
        wins = find_game_windows(self.bg_title.get().strip() or "SpiritVale")
        if not wins:
            self.bg_result.configure(text="⚠️ ไม่เจอหน้าต่างเกม — จะไม่เริ่มทำงาน (กันปุ่มหลุดไปโดนโปรแกรมอื่น)",
                                     text_color=ORANGE)
            self._push_mini_log("⚠️ ไม่เจอหน้าต่างเกม — ยังไม่เริ่ม")
            return None
        hwnd = wins[0][0]
        # เกมที่เปิดแบบ Run as administrator: Windows (UIPI) จะบล็อกทุกข้อความจาก
        # โปรแกรมสิทธิ์ธรรมดาแบบเงียบๆ — ผู้ใช้จะเห็นเป็น "กดแล้วไม่ทำงาน" หาสาเหตุไม่เจอ
        # ตรวจด้วยการยิง WM_NULL (ไม่มีผลอะไรกับเกม): โดนปฏิเสธ = ต้องเปิดเราเป็นแอดมินด้วย
        _k32 = ctypes.windll.kernel32
        _k32.SetLastError(0)
        if not _user32.PostMessageW(hwnd, 0, 0, 0) and _k32.GetLastError() == 5:
            msg = ("⛔ เกมเปิดแบบ Run as administrator — คลิก/ปุ่มส่งเข้าเกมไม่ได้\n"
                   "ปิดโปรแกรมนี้แล้วคลิกขวาเปิดใหม่แบบ 'Run as administrator' หรือเปิดเกมแบบปกติ")
            self.bg_result.configure(text=msg, text_color=RED)
            self._set_status("⛔ เกมเป็นแอดมิน — เปิด EasyMacro เป็นแอดมินด้วยถึงจะส่งปุ่ม/คลิกเข้าเกมได้", RED)
            self._push_mini_log("⛔ เกมเป็นแอดมิน — เปิด EasyMacro เป็นแอดมินด้วย")
            return None
        self.bg_result.configure(text=f"🎯 กำลังส่งปุ่มเข้า: {wins[0][1][:40]}", text_color=GREEN)
        return hwnd

    # ------------------------------------------------------ ปุ่มรวม ----
    # ชุดคอมโบแนะนำ — บัพ+กดรัว+เกิดใหม่ (ฟีเจอร์บอทถูกถอดออกแล้ว 2026-08-01)
    BEST_COMBO = ("buff", "spammer", "revive")

    def _apply_best_combo(self):
        """ตั้งคอมโบแนะนำให้ครบในคลิกเดียว (ติ๊กปุ่มรวม + เปิดสวิตช์ที่จำเป็น)

        บัพเช็คไอคอนไม่ให้ขาด + กดรัวยิงสกิล + ตายแล้วล็อกอินกลับมาเล่นต่อเอง"""
        for a in self.BEST_COMBO:            # ติ๊กฟังก์ชันในปุ่มรวม
            self.combo_checks[a].select()
        for a, cb in self.combo_checks.items():
            if a not in self.BEST_COMBO:
                cb.deselect()
        self.buff_smart.select()             # บัพ: กดเฉพาะตอนไอคอนหาย
        self.relog_on.select()               # ตาย: ออกจากระบบแล้วล็อกอินกลับ
        self.relog_mode.set("logout")
        self.autoopen_on.select()            # เกมหาย/หลุดเซิฟ: เปิดกลับให้เอง
        self.rebuff_on.select()              # เกิดใหม่แล้วร่ายบัพใหม่
        for sw in (self.relog_start_buff, self.relog_start_spam, self.relog_start_walk):
            sw.select()                      # กลับเข้าเกมแล้วเปิดฟังก์ชันต่อ
        self.skill_mode.set("เล็งตัว (เม้าส์ชี้มอน)")
        self._save_config()
        # สิ่งที่ผู้ใช้ต้องกรอกเองก่อนใช้จริง — บอกให้ครบ ไม่ปล่อยให้งง
        todo = []
        if not self._enabled_buff_keys():
            todo.append("ติ๊กปุ่มบัพในแท็บ ⏰ บัพ")
        if not self._buff_full_n():
            todo.append("ร่ายบัพให้ครบแล้วกด 📌 จำค่าตอนนี้ (แท็บบัพ)")
        if not self._hk("combo") or self._hk("combo") == "ยังไม่ตั้ง":
            todo.append("ตั้งปุ่มลัดของ 🎛 ปุ่มรวม (แถวบนสุด)")
        if self._revive_home is None:
            todo.append("กด 📍 มาร์คจุดฟาร์ม (แท็บ ☠️ เกิดใหม่)")
        if todo:
            self.best_combo_label.configure(
                text="✅ ตั้งให้แล้ว — เหลือทำเอง: " + " / ".join(todo), text_color=ORANGE)
        else:
            self.best_combo_label.configure(
                text="✅ ตั้งครบแล้ว — กดปุ่มรวมทีเดียวรันได้เลย", text_color=GREEN)
        self._refresh_hotkey_ui()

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
                    "revive": self.toggle_revive, "heal": self.toggle_heal,
                    "wasdpad": self._mini_toggle_wasd}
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
                    "heal": self.toggle_heal, "grabmon": self._grab_monster_now,
                    "combo": self.toggle_combo, "wasdpad": self._mini_toggle_wasd}
        for action, bound in self.hotkeys.items():
            if bound == hid:
                if action in ("aim", "grabmon", "anchor", "record", "play", "heal"):
                    return   # ฟีเจอร์ที่ถอดแล้ว (บอท/เก็บรูปมอน/เฝ้าจุดยืน/มาโคร/ฮีล)
                    #          — ปุ่มเก่าที่ค้างใน config ห้ามทำงาน
                self.after(0, handlers[action])
                return

    # injected=True คือ event ที่โปรแกรม (เรา/มาโคร) ยิงเอง — ไม่นับเป็นการกดปุ่มลัด
    WASD_VEC = {"w": (0.0, -1.0), "s": (0.0, 1.0), "a": (-1.0, 0.0), "d": (1.0, 0.0)}

    # รหัสปุ่มจริงของ W A S D (Windows virtual-key) — ต้องดูจากรหัส ไม่ใช่ตัวอักษร
    # เพราะถ้าคีย์บอร์ดสลับเป็นภาษาไทย ปุ่ม W จะได้ตัวอักษร "ไ" ออกมาแทน (เจอจริง
    # 2026-07-30: กด W ได้ char='ไ' แต่ vk=87 เสมอ) ทำให้เทียบตัวอักษรแล้วไม่เคยตรง
    WASD_VK = {87: "w", 65: "a", 83: "s", 68: "d"}

    def _wasd_char(self, key):
        """ปุ่มที่กดเป็น w/a/s/d ไหม -> คืน 'w'/'a'/'s'/'d' หรือ None (ดูจากรหัสปุ่มก่อน)"""
        vk = getattr(key, "vk", None)
        if vk in self.WASD_VK:
            return self.WASD_VK[vk]
        ch = getattr(key, "char", None)
        if ch:
            ch = ch.lower()
            if ch in self.WASD_VEC:
                return ch
        return None

    def _wasd_pad_loop(self):
        """ส่งทิศที่ผู้ใช้กด W A S D ออกทางจอยจำลอง — ใช้ตอนเกมตั้ง input เป็นจอย
        แล้วกดคีย์บอร์ดเดินไม่ได้ (ผู้ใช้ขอ 2026-07-30)"""
        last = None
        while self.wasd_pad.get():
            keys = tuple(sorted(self._wasd_held))
            vx = vy = 0.0
            for k in keys:
                v = self.WASD_VEC[k]
                vx, vy = vx + v[0], vy + v[1]
            cur = (round(vx, 2), round(vy, 2))
            if cur != last:
                try:
                    self._pad.move(vx, vy)
                except Exception:
                    pass
                last = cur
            time.sleep(0.04)
        try:
            self._pad.move(0, 0)
        except Exception:
            pass

    def _mini_toggle_wasd(self):
        """ปุ่ม 🕹 ในแถบย่อ: สลับโหมด "คุมเองด้วย WASD" ได้ทันทีโดยไม่ต้องเปิดแท็บ

        เปิดโหมดนี้ = หยุดเดินออโต้ให้อัตโนมัติ เพราะทั้งสองสั่งสติ๊กตัวเดียวกัน
        เปิดพร้อมกันจะแย่งกันจนคุมตัวละครไม่ได้ (ผู้ใช้เจอจริง 2026-07-30)"""
        if self.wasd_pad.get():
            self.wasd_pad.deselect()
            self._toggle_wasd_pad()
            self._push_mini_log("🕹 ปิดคุมเอง — กลับไปให้บอท/เดินออโต้คุมได้")
        else:
            if self.walk_running.is_set():
                self.walk_running.clear()
                self._push_mini_log("🕹 เปิดคุมเอง — หยุดเดินออโต้ให้แล้ว (กันแย่งสติ๊ก)")
            self.wasd_pad.select()
            self._toggle_wasd_pad()
        self._refresh_status()

    RSTICK_SPAN = 260.0    # ลากเมาส์กี่พิกเซล = ดันสติ๊กขวาสุด

    def _rstick_loop(self):
        """คลิกขวาค้างแล้วลากเมาส์ = ดันสติ๊กขวา (หมุนมุมกล้อง) — ใช้ตอนเกมอยู่โหมดจอย
        ที่เมาส์หมุนกล้องไม่ได้แล้ว (ผู้ใช้ขอ 2026-07-30)"""
        last = None
        while self.wasd_pad.get():
            org = self._rstick_org
            if org is None:
                if last != (0.0, 0.0):
                    try:
                        self._pad.pad.right_joystick_float(x_value_float=0.0,
                                                           y_value_float=0.0)
                        self._pad.pad.update()
                    except Exception:
                        pass
                    last = (0.0, 0.0)
            else:
                try:
                    x, y = self.mouse_ctl.position
                    dx = max(-1.0, min(1.0, (x - org[0]) / self.RSTICK_SPAN))
                    dy = max(-1.0, min(1.0, (y - org[1]) / self.RSTICK_SPAN))
                    cur = (round(dx, 2), round(dy, 2))
                    if cur != last:
                        # แกน y ของจอชี้ลง แต่สติ๊กชี้ขึ้น — กลับด้านให้ตรงกัน
                        self._pad.pad.right_joystick_float(x_value_float=dx,
                                                           y_value_float=-dy)
                        self._pad.pad.update()
                        last = cur
                except Exception:
                    pass
            time.sleep(0.03)
        try:
            self._pad.pad.right_joystick_float(x_value_float=0.0, y_value_float=0.0)
            self._pad.pad.update()
        except Exception:
            pass

    def _toggle_wasd_pad(self):
        if self.wasd_pad.get():
            if not self._pad.start(on_log=self._push_mini_log):
                self.wasd_pad.deselect()
                self._push_mini_log("🎮 เปิดจอยเสมือนไม่ได้ — ใช้ WASD→จอย ไม่ได้")
                return
            self._wasd_held = set()
            self._rstick_org = None
            threading.Thread(target=self._wasd_pad_loop, daemon=True).start()
            threading.Thread(target=self._rstick_loop, daemon=True).start()
            self._push_mini_log("🎮 WASD→จอย เปิดแล้ว — เดินด้วย W A S D ได้ตามปกติ")
        self._save_config()

    def _on_hotkey_press(self, key, injected=False):
        # ผู้ใช้กด W A S D เอง (ไม่ใช่ปุ่มที่โปรแกรมสั่ง) -> ส่งออกทางสติ๊กจอยแทน
        if not injected and bool(getattr(self, "wasd_pad", None) and self.wasd_pad.get()):
            ch = self._wasd_char(key)
            if ch:
                self._wasd_held.add(ch)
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
        if not injected and bool(getattr(self, "wasd_pad", None) and self.wasd_pad.get()):
            ch = self._wasd_char(key)
            if ch:
                self._wasd_held.discard(ch)
        if injected:
            return
        self._held_hotkeys.discard(key_to_id(key))

    def _on_hotkey_click(self, x, y, button, pressed, injected=False):
        # คลิกขวาค้าง (คนกดเอง) = เริ่มหมุนกล้องด้วยสติ๊กขวา ปล่อย = คืนสติ๊กกลับกลาง
        if not injected and bool(getattr(self, "wasd_pad", None) and self.wasd_pad.get()):
            if getattr(button, "name", "") == "right":
                self._rstick_org = (x, y) if pressed else None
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
                    ("walk", "🚶"), ("wasdpad", "🕹"), ("revive", "☠️")]
    # ชื่อสั้นไว้โชว์สถานะในแถบย่อ ว่าตอนนี้ฟังก์ชันไหนทำงานอยู่
    MINI_NAMES = {"clicker": "คลิก", "spammer": "กดรัว", "buff": "บัพ",
                  "play": "มาโคร", "walk": "เดิน", "wasdpad": "คุมเอง",
                  "aim": "ฟาร์ม", "revive": "เกิดใหม่", "heal": "ฮีล"}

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
                    "revive": self.toggle_revive, "heal": self.toggle_heal,
                    "wasdpad": self._mini_toggle_wasd}
        labels = dict(HOTKEY_ACTIONS)
        self.mini_btns = {}
        for action, icon in self.MINI_ACTIONS:
            b = ctk.CTkButton(row, text=icon, width=36, height=34,
                              font=ctk.CTkFont(size=16),
                              fg_color="#333333", hover_color="#444444",
                              command=handlers[action])
            b.pack(side="left", padx=2, expand=True, fill="x")
            self.mini_btns[action] = b

        # log บรรทัดเดียวล่าสุด — เห็นว่าบอททำอะไรอยู่ตอนย่อ (ดูเต็มๆ กดปุ่ม 📄)
        # เดิมโชว์ 3 บรรทัด + wraplength 250 ที่แคบกว่าแถบจริง (424) ข้อความยาวจึงตัด
        # หลายบรรทัดจนดันความสูงเกินกรอบ กลายเป็น "ติ่ง" โผล่ที่ขอบล่าง
        self.mini_log = ctk.CTkLabel(
            f, text="", anchor="w", justify="left", height=16,
            font=ctk.CTkFont(size=10), text_color="#9a9a9a", wraplength=400)
        self.mini_log.pack(fill="x", padx=10, pady=(0, 6))
        if getattr(self, "_log_full", None):
            self.mini_log.configure(text=self._mini_log_line(self._log_full[-1]))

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
                  "heal": self.heal_running.is_set(),
                  "wasdpad": bool(getattr(self, "wasd_pad", None)
                                  and self.wasd_pad.get())}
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
            "กดปุ่มเดียว ที่เหลือให้มาโครจัดการ 🎛",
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

    def _diag_report(self):
        """รายงานสภาพเครื่องที่เกี่ยวกับอาการ 'เปิดไม่ขึ้น / Failed to load Python DLL'

        เครื่องที่เจอปัญหามักอยู่ไกล สั่งจาก Discord แล้วอ่านค่าจริงดีกว่าเดา"""
        import shutil
        import glob
        tmp = tempfile.gettempdir()
        lines = [f"🔎 **ตรวจเครื่อง {self._team_name()}** — EasyMacro v{APP_VERSION}"]
        lines.append(f"โหมด: {'ไฟล์ .exe' if getattr(sys, 'frozen', False) else 'ซอร์ส (main.py)'}")
        try:
            du = shutil.disk_usage(tmp)
            lines.append(f"ดิสก์ที่เก็บไฟล์ชั่วคราว: ว่าง {du.free / 1024**3:.1f} GB "
                         f"จาก {du.total / 1024**3:.1f} GB")
        except Exception:
            lines.append("ดิสก์: อ่านไม่ได้")
        dirs = glob.glob(os.path.join(tmp, "_MEI*"))
        size = 0
        for d in dirs:
            try:
                size += sum(os.path.getsize(os.path.join(r, f))
                            for r, _s, fs in os.walk(d) for f in fs)
            except OSError:
                pass
        lines.append(f"ไฟล์แตกค้างใน TEMP: {len(dirs)} ชุด ({size / 1024**2:,.0f} MB)")
        # python313.dll ต้องอาศัย VC++ Runtime ของ Windows — ขาดเมื่อไหร่ LoadLibrary
        # จะฟ้อง "module could not be found" ทั้งที่ไฟล์ dll อยู่ครบ
        sysdir = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32")
        need = ("VCRUNTIME140.dll", "VCRUNTIME140_1.dll", "MSVCP140.dll", "ucrtbase.dll")
        miss = [d for d in need if not os.path.exists(os.path.join(sysdir, d))]
        lines.append("VC++ Runtime: " + ("✅ ครบ" if not miss
                                         else f"❌ ขาด {', '.join(miss)} → รัน แก้เปิดไม่ขึ้น.bat"))
        try:
            with open(os.path.join(tmp, "easymacro_update.log"), encoding="utf-8",
                      errors="replace") as f:
                tail = [ln.strip() for ln in f.readlines()[-6:] if ln.strip()]
            if tail:
                lines.append("บันทึกอัพเดทล่าสุด:\n```\n" + "\n".join(tail) + "\n```")
        except OSError:
            lines.append("บันทึกอัพเดท: ยังไม่มี")
        return "\n".join(lines)

    def _clean_temp_startup(self):
        """ล้างขยะการแตกไฟล์ตอนเปิดโปรแกรม — บอกในบันทึกย่อเฉพาะตอนได้พื้นที่คืนจริง"""
        try:
            n, freed = clean_mei_leftovers()
            if n:
                self._push_mini_log(f"🧹 ล้างไฟล์ค้างจากการอัพเดท {n} ชุด "
                                    f"(คืนพื้นที่ {freed / 1024 / 1024:,.0f} MB)")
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
            # มีบอท Discord เปิดอยู่ = แจ้งเข้าห้องด้วย จะได้สั่งอัพทุกเครื่องจากมือถือได้เลย
            if self.dc_on.get():
                threading.Thread(target=self._dc_send, daemon=True, args=(
                    f"🔔 มีเวอร์ชันใหม่ v{ver} — พิมพ์ `!อัพเดท` ให้ทุกเครื่องอัพพร้อมกันได้เลย",)).start()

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
        flag = os.path.join(tmp, "easymacro_started.flag")   # โปรแกรมปักธงนี้ตอนเปิดสำเร็จ
        with open(bat, "w", encoding="utf-8") as f:
            f.write(f"""@echo off
echo ==== EasyMacro update {pid} ==== >> "{log}"
:wait
ping -n 2 127.0.0.1 >nul
tasklist /fi "PID eq {pid}" 2>nul | find "{pid}" >nul
if not errorlevel 1 goto wait
taskkill /f /im "{exe_name}" >nul 2>nul
ping -n 3 127.0.0.1 >nul
attrib -r "{exe_path}" >nul 2>nul
set /a tries=0
:swap
copy /y "{staging}" "{exe_path}" >nul 2>nul
if not errorlevel 1 goto ok
set /a tries+=1
echo copy failed try %tries% >> "{log}"
if %tries% geq 10 goto fail
ping -n 3 127.0.0.1 >nul
goto swap
:ok
echo copy ok >> "{log}"
goto launch
:fail
echo GIVE UP - relaunch old exe >> "{log}"
:launch
del "{staging}" >nul 2>nul
rem ล้างโฟลเดอร์แตกไฟล์ที่ค้าง (ของที่ยังใช้อยู่จะลบไม่ผ่านเอง) — กันดิสก์เต็ม
rem จนแตกไฟล์ไม่ครบแล้วขึ้น "Failed to load Python DLL" ตอนเปิดครั้งถัดไป
for /d %%D in ("%TEMP%\\_MEI*") do rd /s /q "%%D" >nul 2>nul
set "FLAG={flag}"
set /a boot=0
:relaunch
del "%FLAG%" >nul 2>nul
start "" /d "{exe_dir}" "{exe_path}"
rem รอธง "เปิดขึ้นแล้วจริง" — เช็คจากธงไม่ใช่จากรายชื่อโปรเซส เพราะตอนแตกไฟล์ล้ม
rem โปรเซสยังค้างอยู่ที่กล่อง error (นับเป็น 'เปิดอยู่' ทั้งที่ใช้ไม่ได้)
rem หมายเหตุสำคัญ: ห้ามใช้ timeout ที่นี่ — Windows timeout จะตายทันทีเมื่อไม่มี stdin
rem (โปรแกรมแบบหน้าต่างเรียก cmd = ไม่มี stdin) ทำให้ลูปนี้วิ่งจบในเสี้ยววินาที แล้วไป
rem taskkill แอปที่กำลังเปิดอยู่ทิ้ง + ลบโฟลเดอร์แตกไฟล์ของมัน = ต้นเหตุจริงของอาการ
rem "Failed to load Python DLL" ตอนอัพเดท (จำลองซ้ำได้ 2026-08-07)
set /a w=0
:waitflag
ping -n 5 127.0.0.1 >nul
if exist "%FLAG%" goto done
set /a w+=1
if %w% lss 10 goto waitflag
set /a boot+=1
echo start failed, retry %boot% >> "{log}"
if %boot% geq 3 goto done
rem ปิดตัวที่ค้างหน้า error ทิ้งก่อน แล้วลองเปิดใหม่
taskkill /f /im "{exe_name}" >nul 2>nul
for /d %%D in ("%TEMP%\\_MEI*") do rd /s /q "%%D" >nul 2>nul
ping -n 4 127.0.0.1 >nul
goto relaunch
:done
(goto) 2>nul & del "%~f0"
""")
        subprocess.Popen(["cmd", "/c", bat],
                         creationflags=subprocess.CREATE_NO_WINDOW)
        self.after(0, self._on_close)

    # ---------------------------------------------- บันทึก/โหลดค่า ----
    def _fit_region(self, reg, saved_screen, min_side):
        """ตรวจ+ปรับกรอบที่บันทึกไว้ให้ใช้กับจอเครื่องนี้ได้ — คืน None ถ้าใช้ไม่ได้เลย

        ย้ายเครื่อง/เปลี่ยนความละเอียดแล้วกรอบเดิมมักหลุดนอกจอ (เช่นกรอบ x=2212 บนจอ
        กว้าง 1920) แคปแล้วได้ภาพดำ — บอทมองไม่เห็นอะไรเลยตั้งแต่เปิดโปรแกรม
        ถ้ารู้ขนาดจอตอนบันทึกก็ย่อตามสัดส่วนให้ ไม่รู้ก็ใช้ค่าเริ่มต้นของจอนี้แทน"""
        if not (isinstance(reg, list) and len(reg) == 4
                and all(isinstance(v, (int, float)) for v in reg)):
            return None
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        x1, y1, x2, y2 = (int(v) for v in reg)
        if (isinstance(saved_screen, list) and len(saved_screen) == 2
                and all(isinstance(v, int) and v > 0 for v in saved_screen)
                and tuple(saved_screen) != (sw, sh)):
            fx, fy = sw / saved_screen[0], sh / saved_screen[1]
            x1, x2 = int(x1 * fx), int(x2 * fx)
            y1, y2 = int(y1 * fy), int(y2 * fy)
        w, h = x2 - x1, y2 - y1
        if w < min_side or h < min_side or w > sw or h > sh:
            return None
        x1 = max(0, min(x1, sw - w))
        y1 = max(0, min(y1, sh - h))
        return [x1, y1, x1 + w, y1 + h]

    def _load_config(self):
        try:
            with open(CONFIG_FILE, encoding="utf-8") as f:
                cfg = json.load(f)
            for entry, key in ((self.click_interval, "click_interval"),
                               (self.spam_keys, "spam_keys"),
                               (self.spam_interval, "spam_interval"),
                               (self.buff_gap, "buff_gap"),
                               (self.buff_full_n, "buff_full_n"),
                               (self.macro_loops, "macro_loops"),
                               (self.walk_step, "walk_step"),
                               (self.follow_gap, "follow_gap"),
                               (self.walk_leash_px, "walk_leash_px"),
                               (self.farm_zone_px, "farm_zone_px"),
                               (self.map_speed, "map_speed"),
                               (self.walk_letters, "walk_letters"),
                               (self.walk_pause, "walk_pause"),
                               (self.anchor_interval, "anchor_interval"),
                               (self.anchor_tol, "anchor_tol"),
                               (self.bg_title, "bg_title"),
                               (self.attack_keys, "attack_keys"),
                               (self.pad_keys, "pad_keys"),
                               (self.attack_secs, "attack_secs"),
                               (self.walk_step_secs, "walk_step_secs"),
                               (self.reach_px, "reach_px"),
                               (self.avoid_px, "avoid_px"),
                               (self.point_reach, "point_reach"),
                               (self.revive_walk_secs, "revive_walk_secs"),
                               (self.relog_exe, "relog_exe"),
                               (self.relog_wait, "relog_wait"),
                               (self.relog_pre, "relog_pre"),
                               (self.flee_hp_pct, "flee_hp_pct"),
                               (self.leash_r, "leash_r"),
                               (self.farm_max_mins, "farm_max_mins"),
                               (self.notify_url, "notify_url"),
                               (self.health_mins, "health_mins"),
                               (self.dc_token, "dc_token"),
                               (self.dc_channel, "dc_channel"),
                               (self.dc_owner, "dc_owner"),
                               (self.dc_node, "dc_node"),
                               (self.team_mins, "team_mins"),
                               (self.money_key, "money_key"),
                               (self.channel_secs, "channel_secs")):
                if key in cfg:
                    entry.delete(0, tk.END)
                    entry.insert(0, str(cfg[key]))
            self.click_button.set(cfg.get("click_button", "ซ้าย"))
            self.click_mode.set(cfg.get("click_mode", "ตามเม้าส์"))
            if cfg.get("walk_pattern") == "🎯 หามอน+กลับจุดเดิม":
                cfg["walk_pattern"] = "🎯 หามอนไปเรื่อยๆ"   # ชื่อเดิมก่อน 1.66.0
            if cfg.get("walk_pattern") in WALK_PATTERNS:
                self.walk_pattern.set(cfg["walk_pattern"])
            if cfg.get("walk_input") in WALK_INPUTS:
                self.walk_input.set(cfg["walk_input"])
            # กรอบแผนที่จาก config: ถ้าเป็นค่าที่ตั้งไว้บนจอความละเอียดอื่น (ย้ายเครื่อง/
            # เปลี่ยนความละเอียด) กรอบจะหลุดออกนอกจอ = แคปได้ภาพดำ บอทตาบอดทั้งระบบ
            # จึงย่อ-ย้ายให้พอดีจอนี้ก่อนใช้ (ทำครั้งเดียวตอนโหลด)
            saved_screen = cfg.get("screen_size")
            reg = self._fit_region(cfg.get("anchor_region"), saved_screen, 40)
            if reg:
                self.anchor_region = reg
            areg = self._fit_region(cfg.get("aim_region"), saved_screen, 60)
            if areg:
                self.aim_region = areg
            # กรอบเลขเงินมีขนาดจอของตัวเอง (ตั้งคนละเวลากับกรอบอื่น) — ย่อตามจอนี้ให้ด้วย
            mreg = self._fit_region(cfg.get("money_region"),
                                    cfg.get("money_screen") or saved_screen, 20)
            if mreg:
                self._money_reg = mreg
                self._money_screen = [self.winfo_screenwidth(), self.winfo_screenheight()]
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
            if cfg.get("learn_mon"):   # ค่าเริ่มต้นปิด (รุ่นทดลอง) — เปิดเฉพาะที่ผู้ใช้เปิดเอง
                self.learn_mon.select()
            if cfg.get("pad_mode"):
                self.pad_mode.select()
            if isinstance(cfg.get("pad_cal"), dict):
                pc_ = cfg["pad_cal"]
                if "ex" in pc_ and "ey" in pc_:
                    # จูนสติ๊กครั้งเดียวใช้ได้ตลอด (ค่าอิงมุมกล้องของเกม ไม่ใช่ของจอ)
                    self._pad_cal = {"ex": tuple(pc_["ex"]), "ey": tuple(pc_["ey"])}
            saved_pad = cfg.get("pad_spam")
            if isinstance(saved_pad, list):
                self.pad_spam = {n for n, *_ in self.PAD_MAP if n in saved_pad}
                self._refresh_pad_picker()
            if cfg.get("buff_smart"):
                self.buff_smart.select()
            if cfg.get("relog_channel") in (["ไม่เปลี่ยน"] + list(CHANNELS)):
                self.relog_channel.set(cfg["relog_channel"])
            if 0 <= int(cfg.get("relog_server_idx", 0)) < len(SERVERS):
                self.relog_server.set(SERVERS[int(cfg.get("relog_server_idx", 0))])
            if cfg.get("ovl_shape") in ("⭕ วงกลม", "⬛ สี่เหลี่ยม"):
                self.ovl_shape.set(cfg["ovl_shape"])
            # ovl_on / walk_leash: ไม่โหลดจาก config แล้ว — สองระบบนี้ถูกถอดออก
            # 2026-08-01 (จุดมาร์คไหล/ยึดจุดดึงตัวมั่ว) ห้ามกลับมาเปิดเองเงียบๆ
            if cfg.get("wasd_pad"):
                self.wasd_pad.select()
                self.after(3000, self._toggle_wasd_pad)
            if cfg.get("walk_flip"):
                self.walk_flip.select()
            if cfg.get("dc_team"):
                self.dc_team.select()
            if cfg.get("dc_on"):
                self.dc_on.select()
                self.after(5000, self._toggle_dc_bot)
            if cfg.get("health_on"):
                # เปิดค้างไว้จากรอบก่อน — เริ่มเฝ้าต่อให้เลย (ผู้ใช้ตั้งใจเปิดทิ้งไว้
                # ตอนออกไปข้างนอก เปิดโปรแกรมใหม่แล้วต้องเฝ้าต่อเองไม่ต้องมากดซ้ำ)
                self.health_on.select()
                self.after(4000, self._toggle_health)
            if cfg.get("flee_hp_on"):
                self.flee_hp_on.select()
            if cfg.get("rebuff_on"):
                self.rebuff_on.select()
            if cfg.get("relog_on"):
                self.relog_on.select()
            if cfg.get("relog_mode") in ("logout", "kill"):
                self.relog_mode.set(cfg["relog_mode"])
            ci = cfg.get("relog_char_idx")
            if isinstance(ci, int) and 0 <= ci < 10:
                self._relog_char_idx = ci
            si = cfg.get("relog_server_idx")
            if isinstance(si, int) and 0 <= si < 5:
                self._relog_server_idx = si
            ti = cfg.get("login_server_tpl_idx")
            if isinstance(ti, int) and 0 <= ti < 5:
                self._login_server_tpl_idx = ti
            elif os.path.exists(LOGIN_SERVER_FILE) and cfg.get("relog_server_idx") is not None:
                # ไฟล์ตั้งค่าเก่าไม่มีข้อมูลว่าภาพเป็นของเซิฟไหน — ถือว่าเป็นของเซิฟที่
                # เลือกไว้ตอนนั้น (ตรงกับพฤติกรรมเดิม) แล้วจะถูกยกเลิกเองถ้ามีการเปลี่ยนเซิฟ
                self._login_server_tpl_idx = self._relog_server_idx
            # ค่าเริ่มต้นเปิด — ปิดเฉพาะเมื่อผู้ใช้เคยปิดไว้เอง
            if not cfg.get("autoopen_on", True):
                self.autoopen_on.deselect()
            if not cfg.get("relog_start_buff", True):
                self.relog_start_buff.deselect()
            if not cfg.get("relog_start_spam", True):
                self.relog_start_spam.deselect()
            if not cfg.get("relog_start_walk", True):
                self.relog_start_walk.deselect()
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
            if cfg.get("mouse_debounce_ms") is not None:
                self.debounce_ms.delete(0, tk.END)
                self.debounce_ms.insert(0, str(cfg["mouse_debounce_ms"]))
            if cfg.get("mouse_debounce"):
                # เม้าส์เสียอยากได้เกราะทันทีที่เปิดโปรแกรม — เปิดต่อจากรอบก่อนให้เอง
                self.debounce_switch.select()
                self._toggle_debounce()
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
            # บันทึกไว้กี่ช่องก็สร้างให้ครบ (เพิ่มช่องบัพเองแล้วปิดโปรแกรม ต้องไม่หาย)
            saved_buffs = cfg.get("buffs", [])
            while len(self.buff_rows) < len(saved_buffs):
                self._add_buff_row()
            for row, saved in zip(self.buff_rows, saved_buffs):
                row["key"].delete(0, tk.END)
                row["key"].insert(0, saved.get("key", ""))
                row["secs"].delete(0, tk.END)
                row["secs"].insert(0, saved.get("secs", ""))
                if saved.get("enabled"):
                    row["enabled"].select()
                if saved.get("main"):
                    row["main"].select()
                    row["secs"].configure(state="disabled")
        except (FileNotFoundError, json.JSONDecodeError):
            pass
        self._refresh_login_char_label()
        self._refresh_login_server_label()
        self._refresh_money_label()

    def _save_config(self):
        cfg = {
            "click_interval": self.click_interval.get(),
            "click_button": self.click_button.get(),
            "click_mode": self.click_mode.get(),
            "click_pos": self.click_pos,
            "spam_keys": self.spam_keys.get(),
            "pad_spam": sorted(self.pad_spam),
            "spam_interval": self.spam_interval.get(),
            "buff_gap": self.buff_gap.get(),
            "buff_full_n": self.buff_full_n.get(),
            "buff_smart": bool(self.buff_smart.get()),
            "macro_loops": self.macro_loops.get(),
            "record_moves": bool(self.record_moves.get()),
            "walk_pattern": self.walk_pattern.get(),
            "walk_input": self.walk_input.get(),
            "follow_gap": self.follow_gap.get(),
            "walk_flip": bool(self.walk_flip.get()),
            "walk_leash": bool(self.walk_leash.get()),
            "wasd_pad": bool(self.wasd_pad.get()),
            "ovl_on": bool(self.ovl_on.get()),
            "ovl_shape": self.ovl_shape.get(),
            "farm_zone_px": self.farm_zone_px.get(),
            "map_speed": self.map_speed.get(),
            "walk_leash_px": self.walk_leash_px.get(),
            "walk_letters": self.walk_letters.get(),
            "walk_step": self.walk_step.get(),
            "walk_pause": self.walk_pause.get(),
            "anchor_region": self.anchor_region,
            # จำขนาดจอที่ตั้งกรอบไว้ — เปิดบนเครื่อง/ความละเอียดอื่นจะได้ย่อกรอบให้พอดีเอง
            "screen_size": [self.winfo_screenwidth(), self.winfo_screenheight()],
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
            "learn_mon": bool(self.learn_mon.get()),
            "pad_cal": self._pad_cal,
            "pad_mode": bool(self.pad_mode.get()),
            "pad_keys": self.pad_keys.get(),
            "flee_hp_on": bool(self.flee_hp_on.get()),
            "flee_hp_pct": self.flee_hp_pct.get(),
            "rebuff_on": bool(self.rebuff_on.get()),
            "relog_on": bool(self.relog_on.get()),
            "relog_exe": self.relog_exe.get(),
            "relog_wait": self.relog_wait.get(),
            "relog_pre": self.relog_pre.get(),
            "relog_mode": self.relog_mode.get(),
            "relog_char_idx": self._relog_char_idx,
            "relog_server_idx": self._relog_server_idx,
            "relog_channel": self.relog_channel.get(),
            "autoopen_on": bool(self.autoopen_on.get()),
            "relog_start_buff": bool(self.relog_start_buff.get()),
            "relog_start_spam": bool(self.relog_start_spam.get()),
            "relog_start_walk": bool(self.relog_start_walk.get()),
            "farm_max_mins": self.farm_max_mins.get(),
            "human_break": bool(self.human_break.get()),
            "notify_url": self.notify_url.get(),
            "health_mins": self.health_mins.get(),
            "team_mins": self.team_mins.get(),
            "login_server_tpl_idx": getattr(self, "_login_server_tpl_idx", None),
            "money_key": self.money_key.get(),
            "money_region": getattr(self, "_money_reg", None),
            "money_screen": getattr(self, "_money_screen", None),
            "health_on": bool(self.health_on.get()),
            "dc_token": self.dc_token.get(),
            "dc_channel": self.dc_channel.get(),
            "dc_owner": self.dc_owner.get(),
            "dc_on": bool(self.dc_on.get()),
            "dc_node": self.dc_node.get(),
            "dc_team": bool(self.dc_team.get()),
            "channel_on": bool(self.channel_on.get()),
            "channel_secs": self.channel_secs.get(),
            "walk_swap_lr": bool(self.walk_swap_lr.get()),
            "walk_swap_ud": bool(self.walk_swap_ud.get()),
            "aim_sens": int(round(self.aim_sens.get())),
            "topmost": self.topmost_on,
            "mini_pos": self._mini_pos,
            "combo_funcs": [a for a, cb in self.combo_checks.items() if cb.get()],
            "bg_mode": bool(self.bg_switch.get()),
            "mouse_debounce": bool(self.debounce_switch.get()),
            "mouse_debounce_ms": self._deb_read_thr(),   # อ่าน+แคชให้เธรดฮุคด้วย
            "hotkeys": self.hotkeys,
            "buffs": [{"enabled": bool(r["enabled"].get()),
                       "key": r["key"].get(),
                       "secs": r["secs"].get(),
                       "main": bool(r["main"].get())} for r in self.buff_rows],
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
