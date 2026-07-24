"""calibrate_level.py — เครื่องมือ "สอนบอทอ่านเลเวล" (GUI)

ผู้ใช้ลากกรอบครอบเลขเลเวลบนจอ + พิมพ์เลเวลจริงที่เห็น -> โปรแกรมตัดภาพเลขเป็นราย
หลัก (blob) แล้วเซฟเป็นต้นแบบ 0.png..9.png ใน level_digits_dir พร้อมเซฟกรอบ
(level_region) ลง agents_config.json  จากนั้นระบบ agent (Progression) ใช้ต้นแบบชุดนี้
อ่านเลเวลด้วย template matching

หมายเหตุกติกา: cv2/numpy/PIL เป็น import หนัก -> โหลด lazy ในฟังก์ชันเท่านั้น
(customtkinter/tkinter เป็น GUI toolkit ของเครื่องมือนี้ นำเข้าที่หัวไฟล์ได้)
"""
import json
import os
import sys

# ให้ import จากรากโปรเจกต์ได้เสมอ (เผื่อรันจากโฟลเดอร์อื่น)
ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

# GUI toolkit — ใช้ customtkinter ถ้ามี ไม่งั้น fallback tkinter ธรรมดา
import tkinter as tk
from tkinter import messagebox

try:
    import customtkinter as ctk
    _CTK = True
except Exception:                       # เครื่องไม่มี customtkinter — ใช้ tkinter แทน
    ctk = None
    _CTK = False

AGENTS_CONFIG = os.path.join(ROOT, "agents_config.json")
RED, GREEN, ORANGE, GREY = "#e05a5a", "#2fa572", "#e0a13a", "#9aa0a6"


# ==================== พาธตั้งต้น (จาก agents.config ถ้าโหลดได้) ====================
def _load_paths():
    """คืน (level_digits_dir, level_region) — ดึงจาก config ระบบ agent ถ้าอ่านได้"""
    digits_dir = os.path.join(ROOT, "level_digits")
    region = None
    try:
        from agents.config import load_config   # pure-python ไม่มี import หนัก
        cfg = load_config()
        digits_dir = cfg.get("level_digits_dir") or digits_dir
        region = cfg.get("level_region")
    except Exception:
        pass
    return digits_dir, region


# ==================== งานภาพ (lazy import cv2/numpy/PIL) ====================
def _grab_bgr(bbox=None):
    """แคปหน้าจอ (ทั้งจอถ้า bbox=None) -> ndarray BGR"""
    from PIL import ImageGrab
    import numpy as np
    img = ImageGrab.grab(bbox=tuple(bbox)) if bbox else ImageGrab.grab()
    return np.array(img.convert("RGB"))[:, :, ::-1].copy()   # RGB -> BGR


# ==================== สอน / อ่าน (ใช้ไปป์ไลน์กลาง level_ocr ตัวเดียวกับตอนบอทรันจริง) ====================
def teach(region, level_str, digits_dir):
    """สอนต้นแบบตัวเลขจากกรอบ: คืน (ok, ข้อความ)

    ใช้ level_ocr.binarize + segment_digits ตัวเดียวกับ runtime — blob ที่ตัดออกมาตอนสอน
    จึงเหมือนกับตอนบอทอ่านจริงเป๊ะ ต้องได้จำนวน blob เท่ากับจำนวนหลักที่พิมพ์
    ไม่งั้นถือว่าตัดภาพไม่ตรง (แนะให้ลากกรอบใหม่)"""
    import cv2
    import level_ocr
    level_str = str(level_str).strip()
    if not level_str.isdigit():
        return False, "กรอกเลเวลเป็นตัวเลขล้วน (เช่น 37)"
    if not region:
        return False, "ยังไม่ได้ลากกรอบครอบเลขเลเวล"
    try:
        bgr = _grab_bgr(region)
    except Exception as e:
        return False, f"แคปหน้าจอไม่ได้: {e}"
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    bw = level_ocr.binarize(gray)
    blobs = level_ocr.segment_digits(bw)         # ครอปเลขเรียงซ้าย->ขวา (แบบเดียวกับ runtime)
    if len(blobs) != len(level_str):
        return False, (f"ตัดเลขได้ {len(blobs)} หลัก ไม่เท่ากับที่พิมพ์ ({len(level_str)}) — "
                       "ลากกรอบให้ชิดเลขขึ้น (อย่าให้ติดตัวอักษร/ไอคอนอื่น)")
    try:
        os.makedirs(digits_dir, exist_ok=True)
        for ch, blob in zip(level_str, blobs):
            norm = cv2.resize(blob, level_ocr.TEMPLATE_SIZE, interpolation=cv2.INTER_AREA)
            cv2.imwrite(os.path.join(digits_dir, f"{ch}.png"), norm)
    except Exception as e:
        return False, f"เซฟต้นแบบไม่ได้: {e}"
    ok_reg, reg_msg = _save_region(region)
    tail = "" if ok_reg else f" (แต่เซฟกรอบไม่ได้: {reg_msg})"
    return True, f"สอนสำเร็จ {len(level_str)} หลัก [{' '.join(level_str)}] -> {digits_dir}{tail}"


def read_level(region, digits_dir):
    """อ่านเลเวลด้วยไปป์ไลน์กลาง level_ocr (ชุดเดียว/เกณฑ์เดียวกับตอนบอทรันจริง)
    -> (level:int|None, conf 0..1, ข้อความอธิบาย)

    conf = คะแนนต่ำสุดต่อหลัก (เหมือน runtime) และต้องมีต้นแบบครบ 0-9 จึงจะอ่าน —
    ดังนั้น "ทดสอบอ่านผ่านที่นี่ = บอทอ่านได้จริง" """
    import level_ocr
    if not region:
        return None, 0.0, "ยังไม่ได้ตั้งกรอบเลเวล"
    templates = level_ocr.load_digit_templates(digits_dir)
    if not templates:
        return None, 0.0, "ยังไม่มีต้นแบบตัวเลขครบ 0-9 — สอนให้ครบทุกหลักก่อน"
    try:
        bgr = _grab_bgr(region)
    except Exception as e:
        return None, 0.0, f"แคปหน้าจอไม่ได้: {e}"
    lvl, conf = level_ocr.read_level(bgr, templates)
    if lvl is None:
        if conf > 0:      # อ่านออกเป็นเลขแต่คะแนนต่ำกว่าเกณฑ์ -> ไม่เชื่อ (แนะสอนซ้ำ)
            return None, conf, f"ความมั่นใจต่ำ ({conf*100:.0f}%) — สอนซ้ำ/ปรับกรอบให้ชิดเลข"
        return None, 0.0, "หา blob ตัวเลขไม่เจอในกรอบ (ปรับกรอบให้ชิดเลข)"
    return lvl, conf, str(lvl)


def _save_region(region):
    """เซฟ level_region ลง agents_config.json (merge ทับของเดิม) -> (ok, msg)"""
    over = {}
    try:
        with open(AGENTS_CONFIG, encoding="utf-8") as f:
            over = json.load(f)
        if not isinstance(over, dict):
            over = {}
    except FileNotFoundError:
        over = {}
    except Exception as e:
        return False, str(e)
    try:
        over["level_region"] = [int(round(float(v))) for v in region]
        with open(AGENTS_CONFIG, "w", encoding="utf-8") as f:
            json.dump(over, f, ensure_ascii=False, indent=2)
        return True, "ok"
    except Exception as e:
        return False, str(e)


# ==================== GUI ====================
class CalibratorApp:
    def __init__(self):
        self.digits_dir, self.region = _load_paths()
        self.root = ctk.CTk() if _CTK else tk.Tk()
        self.root.title("สอนบอทอ่านเลเวล — EasyMacro")
        self.root.geometry("560x360")
        if _CTK:
            try:
                ctk.set_appearance_mode("dark")
            except Exception:
                pass
        self._build()
        self._refresh_region_label()

    # ---- ตัวช่วยสร้างวิดเจ็ต (รองรับทั้ง ctk และ tk) ----
    def _frame(self, parent):
        return ctk.CTkFrame(parent) if _CTK else tk.Frame(parent)

    def _label(self, parent, text, **kw):
        return ctk.CTkLabel(parent, text=text, **kw) if _CTK else tk.Label(parent, text=text, **kw)

    def _button(self, parent, text, cmd):
        return (ctk.CTkButton(parent, text=text, command=cmd) if _CTK
                else tk.Button(parent, text=text, command=cmd))

    def _entry(self, parent, width=120):
        return ctk.CTkEntry(parent, width=width) if _CTK else tk.Entry(parent, width=14)

    def _set(self, widget, text, color=None):
        try:
            if _CTK and color:
                widget.configure(text=text, text_color=color)
            else:
                widget.configure(text=text)
        except Exception:
            pass

    def _build(self):
        pad = {"padx": 12, "pady": 6}
        self._label(self.root, "① ลากกรอบครอบ 'เลขเลเวล' บนจอเกม",
                    font=("Segoe UI", 15, "bold")).pack(anchor="w", **pad)
        row1 = self._frame(self.root)
        row1.pack(fill="x", **pad)
        self._button(row1, "🖱 ลากกรอบเลเวล", self._pick_region).pack(side="left")
        self.region_lbl = self._label(row1, "", text_color=GREY) if _CTK else self._label(row1, "")
        self.region_lbl.pack(side="left", padx=12)

        self._label(self.root, "② พิมพ์เลเวลจริงที่เห็นตอนนี้ แล้วกด 'สอน'",
                    font=("Segoe UI", 15, "bold")).pack(anchor="w", **pad)
        row2 = self._frame(self.root)
        row2.pack(fill="x", **pad)
        self._label(row2, "เลเวลตอนนี้:").pack(side="left")
        self.level_entry = self._entry(row2)
        self.level_entry.pack(side="left", padx=8)
        self._button(row2, "✅ สอน", self._on_teach).pack(side="left", padx=4)
        self._button(row2, "🔎 ทดสอบอ่าน", self._on_test).pack(side="left", padx=4)

        self.status = self._label(self.root, "พร้อมใช้งาน — เปิดเกมให้เห็นเลขเลเวลก่อน",
                                  font=("Segoe UI", 13))
        self.status.pack(anchor="w", **pad)
        self._label(self.root, f"โฟลเดอร์ต้นแบบ: {self.digits_dir}",
                    font=("Segoe UI", 11)).pack(anchor="w", padx=12, pady=(2, 0))

    def _refresh_region_label(self):
        if self.region:
            r = self.region
            self._set(self.region_lbl,
                      f"กรอบ: {r[0]},{r[1]} — {r[2]},{r[3]} ({r[2]-r[0]}×{r[3]-r[1]})", GREEN)
        else:
            self._set(self.region_lbl, "ยังไม่ได้ตั้งกรอบ", ORANGE)

    # ---- ลากกรอบเลือกพื้นที่ ----
    def _pick_region(self):
        self.root.withdraw()   # ซ่อนหน้าต่างนี้ไว้ก่อน ไม่ให้บังเลขเลเวล
        ov = tk.Toplevel()
        ov.overrideredirect(True)
        sw, sh = ov.winfo_screenwidth(), ov.winfo_screenheight()
        ov.geometry(f"{sw}x{sh}+0+0")
        ov.attributes("-topmost", True)
        ov.attributes("-alpha", 0.30)
        cv = tk.Canvas(ov, bg="black", highlightthickness=0, cursor="crosshair")
        cv.pack(fill="both", expand=True)
        cv.create_text(sw // 2, 60, fill="white", font=("Segoe UI", 18, "bold"),
                       text="ลากเม้าส์ครอบ 'เลขเลเวล' บนจอ แล้วปล่อย   (คลิกขวา / Esc = ยกเลิก)")
        st = {"p": None, "rect": None}

        def finish(region):
            try:
                ov.destroy()
            except Exception:
                pass
            try:
                self.root.deiconify()
                self.root.lift()
            except Exception:
                pass
            if region:
                self._on_region(region)

        def press(e):
            st["p"] = (e.x_root, e.y_root)

        def drag(e):
            if st["p"] is None:
                return
            if st["rect"]:
                cv.delete(st["rect"])
            st["rect"] = cv.create_rectangle(st["p"][0], st["p"][1], e.x_root, e.y_root,
                                             outline="#2fa572", width=2)

        def release(e):
            if st["p"] is None:
                return finish(None)
            x1, x2 = sorted((st["p"][0], e.x_root))
            y1, y2 = sorted((st["p"][1], e.y_root))
            finish([x1, y1, x2, y2])

        cv.bind("<ButtonPress-1>", press)
        cv.bind("<B1-Motion>", drag)
        cv.bind("<ButtonRelease-1>", release)
        cv.bind("<ButtonPress-3>", lambda e: finish(None))
        ov.bind("<Escape>", lambda e: finish(None))
        ov.focus_force()

    def _on_region(self, region):
        if region[2] - region[0] < 8 or region[3] - region[1] < 8:
            self._set(self.status, "⚠️ กรอบเล็กเกินไป — ลากใหม่ให้ครอบเลขพอดี", ORANGE)
            return
        self.region = [int(v) for v in region]
        self._refresh_region_label()
        self._set(self.status, "ตั้งกรอบแล้ว — พิมพ์เลเวลจริงแล้วกด 'สอน'", GREEN)

    # ---- สอน / ทดสอบ ----
    def _on_teach(self):
        try:
            level_str = self.level_entry.get().strip()
        except Exception:
            level_str = ""
        try:
            ok, msg = teach(self.region, level_str, self.digits_dir)
        except Exception as e:
            ok, msg = False, f"ผิดพลาด: {e}"
        self._set(self.status, ("✅ " if ok else "⚠️ ") + msg, GREEN if ok else RED)
        if not ok:
            try:
                messagebox.showwarning("สอนไม่สำเร็จ", msg)
            except Exception:
                pass

    def _on_test(self):
        try:
            lvl, conf, detail = read_level(self.region, self.digits_dir)
        except Exception as e:
            lvl, conf, detail = None, 0.0, f"ผิดพลาด: {e}"
        if lvl is not None:
            self._set(self.status, f"🔎 อ่านได้: เลเวล {lvl}  (ความมั่นใจ {conf*100:.0f}% / '{detail}')",
                      GREEN if conf >= 0.6 else ORANGE)
        else:
            self._set(self.status, f"🔎 อ่านไม่ได้: {detail}", ORANGE)

    def run(self):
        self.root.mainloop()


def main():
    try:
        CalibratorApp().run()
    except Exception as e:
        import traceback
        traceback.print_exc()
        print("เปิดเครื่องมือไม่สำเร็จ:", e)


if __name__ == "__main__":
    main()
