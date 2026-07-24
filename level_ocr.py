"""level_ocr.py — ไปป์ไลน์อ่าน "เลเวล" (OCR ตัวเลข template matching) ตัวกลางหนึ่งเดียว

ทั้งตอนบอทรันจริง (agents/perception.py) และตอนคาลิเบรต (calibrate_level.py) เรียกฟังก์ชัน
ชุดนี้ร่วมกัน — binarize / segment / match แบบเดียวกันเป๊ะ จึงรับประกันว่า
"คาลิเบรตผ่าน = บอทอ่านได้จริง" (เดิมสองฝั่งอ่านคนละแบบ: คาลิเบรตลองสองขั้ว+contour+เฉลี่ย
ส่วน runtime ใช้ Otsu เดี่ยว+connectedComponents+ต่ำสุด ทำให้ผ่านตอนสอนแต่รันจริงได้ None)

หมายเหตุกติกา: pure-python — cv2/numpy เป็น import หนัก ต้อง lazy "ในฟังก์ชันเท่านั้น"
ห้าม import ที่หัวไฟล์ เพื่อให้ agent อื่น (perception) import level_ocr ได้โดยไม่ถูกบังคับ
ดึงไลบรารีหนักตามในโหมด dry/test (cv2 จะโหลดก็ต่อเมื่อเรียกฟังก์ชันอ่านจริงเท่านั้น)
"""
import os

TEMPLATE_SIZE = (20, 28)   # (w,h) ขนาดมาตรฐานภาพต้นแบบตัวเลข — ทุกหลักถูกย่อ/ขยายมาเท่ากัน
MIN_CONF = 0.6             # คะแนน (ต่ำสุดต่อหลัก) ต่ำกว่านี้ = ไม่เชื่อ -> คืน level=None


def binarize(gray):
    """ทำภาพขาวดำด้วย Otsu แล้วบังคับ "ตัวเลข" ให้เป็นสีขาว (พิกเซลส่วนน้อย) เสมอ

    ทั้งภาพที่จับตอนรันและต้นแบบตอนสอนผ่านฟังก์ชันเดียวกัน ระบบขาว/ดำจึงตรงกันแน่นอน
    (แทนที่การลองสองขั้วแบบเดิมในคาลิเบรต — เลขคือพิกเซลส่วนน้อยของกรอบเสมอ)
    """
    import cv2
    _th, bw = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    if int((bw > 0).sum()) * 2 > bw.size:    # ขาวเกินครึ่ง = ตัวเลขน่าจะเป็นสีดำ -> กลับสี
        bw = cv2.bitwise_not(bw)
    return bw


def segment_digits(bin_img):
    """แยก blob ตัวเลข (ขาว) ด้วย connectedComponentsWithStats แล้วเรียงซ้าย->ขวา

    คืน list ของภาพ blob (ครอปจาก bin_img ยังไม่ย่อขนาด) — กรอง blob เตี้ย/เล็กทิ้ง
    ใช้ร่วมกันทั้งตอนอ่านจริงและตอนสอน เพื่อให้ตัด blob ออกมาแบบเดียวกันเป๊ะ
    """
    import cv2
    num, _lbl, stats, _cent = cv2.connectedComponentsWithStats(bin_img, connectivity=8)
    H = bin_img.shape[0]
    boxes = []
    for i in range(1, num):                  # ข้าม label 0 = พื้นหลัง
        x = int(stats[i, cv2.CC_STAT_LEFT])
        y = int(stats[i, cv2.CC_STAT_TOP])
        w = int(stats[i, cv2.CC_STAT_WIDTH])
        h = int(stats[i, cv2.CC_STAT_HEIGHT])
        area = int(stats[i, cv2.CC_STAT_AREA])
        if h < max(4, int(0.4 * H)) or area < 3:
            continue                         # เตี้ย/เล็กเกิน = เศษ noise ไม่ใช่ตัวเลข
        boxes.append((x, y, w, h))
    boxes.sort(key=lambda b: b[0])           # เรียงซ้าย->ขวา ตามตำแหน่ง x
    return [bin_img[y:y + h, x:x + w] for (x, y, w, h) in boxes]


def load_digit_templates(digits_dir):
    """โหลดต้นแบบ 0.png..9.png จากโฟลเดอร์ -> dict{0..9: ภาพ grayscale}

    ต้องครบทั้ง 10 ตัวเท่านั้น — ขาดไฟล์ใด/โหลดพลาด -> {} (ปิดการอ่านเลเวล)
    เท่ากับพฤติกรรม runtime เดิม (template ไม่ครบ = อ่านไม่ได้)
    """
    import cv2
    if not digits_dir:
        return {}
    try:
        out = {}
        for d in range(10):
            p = os.path.join(digits_dir, f"{d}.png")
            img = cv2.imread(p, cv2.IMREAD_GRAYSCALE)
            if img is None:
                return {}                    # ไม่ครบ -> {}
            if (img.shape[1], img.shape[0]) != TEMPLATE_SIZE:
                img = cv2.resize(img, TEMPLATE_SIZE, interpolation=cv2.INTER_AREA)
            out[d] = img
        return out
    except Exception:
        return {}


def _match_digit(cv2, np, blob, templates):
    """จับคู่ blob 1 หลักกับต้นแบบ 0-9 -> (เลข|None, คะแนน 0..1)

    ย่อ/ขยาย blob ให้เท่าต้นแบบก่อน (INTER_AREA แบบเดียวกับตอนเซฟต้นแบบ) แล้ว
    matchTemplate TM_CCOEFF_NORMED — ภาพนิ่ง (variance 0 -> NaN) ให้ข้าม
    """
    best_d, best_s = None, -1.0
    for d, tpl in templates.items():
        th, tw = tpl.shape[:2]
        if th < 1 or tw < 1:
            continue
        rc = cv2.resize(blob, (tw, th), interpolation=cv2.INTER_AREA)
        try:
            sc = float(cv2.matchTemplate(rc, tpl, cv2.TM_CCOEFF_NORMED)[0, 0])
        except Exception:
            continue
        if np.isnan(sc):
            continue
        if sc > best_s:
            best_s, best_d = sc, d
    if best_d is None:
        return None, 0.0
    return best_d, max(0.0, best_s)


def read_level(bgr, templates):
    """ไปป์ไลน์อ่านเลเวลตัวเดียว: ภาพ BGR (กรอบเลเวล) + ต้นแบบ -> (level:int|None, conf:float)

    binarize -> segment_digits -> match ทีละหลัก, conf = คะแนน "ต่ำสุด" ในบรรดาหลัก
    - รวมได้เลขแต่ conf < MIN_CONF -> คืน (None, conf)  (ไม่เชื่อ — แต่คืน conf ไว้ให้ดู)
    - ต้นแบบว่าง / หา blob ไม่เจอ / มีหลักที่จับคู่ไม่ได้ -> (None, 0.0)
    conf ที่คืน = คะแนนต่ำสุดต่อหลัก (0..1) — ตรงกับที่ perception เคยใช้เกณฑ์
    """
    import cv2
    import numpy as np
    if not templates:
        return None, 0.0
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    bw = binarize(gray)
    blobs = segment_digits(bw)
    if not blobs:
        return None, 0.0
    s, worst = "", 1.0
    for blob in blobs:
        d, sc = _match_digit(cv2, np, blob, templates)
        if d is None:
            return None, 0.0                 # มีหลักที่จับคู่ไม่ได้เลย — ทิ้งทั้งก้อน
        s += str(d)
        worst = min(worst, sc)               # conf = คะแนนต่ำสุดต่อหลัก
    if not s or worst < MIN_CONF:
        return None, float(max(0.0, worst))  # คะแนนรวมต่ำเกิน = ไม่เชื่อ
    return int(s), float(worst)
