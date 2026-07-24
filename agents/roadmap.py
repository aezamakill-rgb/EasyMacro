"""agents/roadmap.py — โรดแมปปั้นตัวละคร (band ตามช่วงเลเวล)

โมดูลนี้เป็น pure-python (stdlib เท่านั้น: json, os) — ProgressionAgent เรียกใช้เพื่อ
ตัดสินว่า "เลเวลนี้ควรอยู่ band ไหน / ต้องเดินทางไปแมพไหน" ไม่ import ไลบรารีเกมใดๆ

================= รูปแบบไฟล์ agents_roadmap.json =================
เป็น JSON ของ **list ของ band** เรียงจากเลเวลต่ำไปสูง แต่ละ band คือ dict:

    [
      {
        "lv": [1, 15],              # ช่วงเลเวล [lo, hi] (int ทั้งคู่, lo<=hi) ครอบคลุมทั้งคู่
        "map": "Prontera Field",    # ชื่อแมพเป้าหมายของ band (str; "" = ยังไม่กำหนด)
        "warp_macro": null,         # path ไฟล์มาโครวาร์ปไปแมพนี้ (str) หรือ null = ไม่ต้องเดินทาง
        "note": "ตัวอย่างมอน: ..."   # หมายเหตุ/มอนตัวอย่างในช่วงนี้ (str)
      },
      ...
    ]

กติกาการตีความ (ยึดตามสัญญากลาง):
- band เรียงตาม lv[0] จากน้อยไปมาก, ช่วงไม่ควรซ้อนทับกัน
- เลเวลต่ำกว่า lo ของ band แรก  -> จัดเข้า band index 0
- เลเวลเกิน hi ของ band สุดท้าย   -> จัดเข้า band index สุดท้าย (สู้ต่อที่แมพสูงสุด)
- band ที่มี "warp_macro" เป็น path (ไม่ใช่ null) = พอเปลี่ยนมา band นี้ต้องเดินทาง
  (Progression ตั้ง need_travel=True -> Planning ออก GOAL_TRAVEL -> Navigation เล่นมาโคร)
- band ที่ warp_macro=null = ฟาร์มที่เดิมได้เลย ไม่ต้องเดินทาง

ถ้าไม่มีไฟล์โรดแมป: ระบบจะ autogen จาก gamedata_cache/monsters.json ให้อัตโนมัติ
(ผู้ใช้เอาไปเติม map + warp_macro ทีหลัง) — ดู autogen_roadmap()
"""
import json
import os

# APP_DIR = รากโปรเจกต์ (คำนวณเองไม่พึ่ง config.py เพื่อคงความเป็น pure-stdlib)
APP_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ROADMAP_FILENAME = "agents_roadmap.json"   # ชื่อไฟล์โรดแมปมาตรฐาน (ที่ราก APP_DIR)
CACHE_DIRNAME = "gamedata_cache"           # โฟลเดอร์ข้อมูลเกมที่ดึงมา (มี monsters.json)

# band สำรองเมื่อไม่มีข้อมูลอะไรเลย — ฟาร์มทั่วไปช่วงกว้างๆ ไม่เดินทาง
_FALLBACK_BAND = {"lv": [1, 999], "map": "", "warp_macro": None,
                  "note": "ฟาร์มทั่วไป (ยังไม่มีโรดแมป)"}


# ---------------- validate / normalize ----------------
def _norm_band(b):
    """ตรวจ+ปรับ band หนึ่งก้อนให้ตรงรูปแบบ; คืน dict ที่สะอาด หรือ None ถ้าใช้ไม่ได้

    เงื่อนไข: lv ต้องเป็น [int,int] (แปลงได้), map เป็น str, warp_macro str|null
    """
    if not isinstance(b, dict):
        return None
    lv = b.get("lv")
    if not isinstance(lv, (list, tuple)) or len(lv) != 2:
        return None
    try:
        lo = int(lv[0])
        hi = int(lv[1])
    except (TypeError, ValueError):
        return None
    if lo > hi:                       # สลับให้ lo<=hi เผื่อผู้ใช้พิมพ์กลับ
        lo, hi = hi, lo
    mp = b.get("map", "")
    if not isinstance(mp, str):
        mp = str(mp) if mp is not None else ""
    wm = b.get("warp_macro")
    if wm is not None and not isinstance(wm, str):
        wm = None                     # ค่าเพี้ยน -> ถือว่าไม่มีมาโคร
    if isinstance(wm, str) and not wm.strip():
        wm = None                     # สตริงว่าง = ไม่มีมาโคร
    note = b.get("note", "")
    if not isinstance(note, str):
        note = str(note) if note is not None else ""
    return {"lv": [lo, hi], "map": mp, "warp_macro": wm, "note": note}


# ---------------- โหลด / บันทึก ----------------
def load_roadmap(path):
    """อ่านไฟล์โรดแมป (JSON list ของ band); คืน list[band] ที่ validate แล้ว เรียงตาม lv[0]

    ไม่มีไฟล์ / อ่านไม่ได้ / รูปแบบผิด -> คืน [] (ให้ผู้เรียกไป autogen ต่อเอง)
    band ที่ validate ไม่ผ่านจะถูกข้าม (ไม่ทำให้ทั้งไฟล์พัง)
    """
    try:
        with open(path, encoding="utf-8") as f:
            raw = json.load(f)
    except Exception:
        return []
    if not isinstance(raw, list):
        return []
    bands = []
    for b in raw:
        nb = _norm_band(b)
        if nb is not None:
            bands.append(nb)
    bands.sort(key=lambda x: x["lv"][0])
    return bands


def save_roadmap(path, bands):
    """เขียนโรดแมปลงไฟล์ JSON (indent=2, ensure_ascii=False เพื่ออ่านไทยออก)

    normalize ก่อนเขียนเสมอ และเรียงตาม lv[0] คืน True ถ้าเขียนสำเร็จ
    """
    clean = []
    for b in (bands or []):
        nb = _norm_band(b)
        if nb is not None:
            clean.append(nb)
    clean.sort(key=lambda x: x["lv"][0])
    try:
        d = os.path.dirname(path)
        if d:
            os.makedirs(d, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(clean, f, indent=2, ensure_ascii=False)
        return True
    except Exception:
        return False


# ---------------- ค้นหา band จากเลเวล ----------------
def band_for_level(bands, level):
    """หา band ที่เหมาะกับ level; คืน (index:int, band:dict|None)

    - bands ว่าง        -> (-1, None)
    - level เป็น None    -> (0, bands[0])  (ยังไม่รู้เลเวล เริ่มที่ band แรก)
    - lo<=level<=hi     -> (index ของ band นั้น, band)
    - level ต่ำกว่า band แรก -> (0, bands[0])
    - level เกิน band สุดท้าย / ตกร่องช่องว่าง -> band ที่ lo มากสุดแต่ยัง <= level
      (ผลลัพธ์: เกินสุด = band สุดท้าย)
    หมายเหตุ: สมมุติ bands เรียงตาม lv[0] แล้ว (load_roadmap/save_roadmap จัดให้)
    """
    if not bands:
        return (-1, None)
    if level is None:
        return (0, bands[0])
    idx_le = None                      # index ของ band ล่าสุดที่ lo <= level
    for i, b in enumerate(bands):
        lo, hi = b["lv"][0], b["lv"][1]
        if lo <= level <= hi:
            return (i, b)              # อยู่ในช่วงพอดี
        if level >= lo:
            idx_le = i
    if idx_le is None:                 # ต่ำกว่าทุก band -> band แรก
        return (0, bands[0])
    return (idx_le, bands[idx_le])     # เกินสุด/ตกร่อง -> band ล่างที่ใกล้สุด


# ---------------- autogen จาก monsters.json ----------------
def _load_monsters(cache_dir):
    """อ่าน monsters.json จาก cache_dir; คืน list ของ (level:int, name:str) เฉพาะมอนไม่ใช่บอส

    รองรับทั้งไฟล์ที่เป็น list ตรงๆ และ dict ที่ห่อ list ไว้ใต้ key ใดก็ได้
    อ่านไม่ได้ -> คืน []
    """
    path = os.path.join(cache_dir, "monsters.json")
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        return []
    items = None
    if isinstance(data, list):
        items = data
    elif isinstance(data, dict):
        # หา list แรกที่เจอ (เผื่อห่อไว้ใต้ "monsters"/"data"/อื่นๆ)
        items = data.get("monsters") or data.get("Monsters") or data.get("data")
        if items is None:
            for v in data.values():
                if isinstance(v, list):
                    items = v
                    break
    if not isinstance(items, list):
        return []
    out = []
    for m in items:
        if not isinstance(m, dict):
            continue
        if m.get("IsBoss"):            # ข้ามบอส (ไม่ใช่มอนฟาร์มปกติ)
            continue
        lv = m.get("Level")
        if not isinstance(lv, int) or isinstance(lv, bool):
            try:
                lv = int(lv)
            except (TypeError, ValueError):
                continue
        name = m.get("DisplayName") or m.get("GameId") or m.get("Slug") or ""
        out.append((lv, str(name)))
    return out


def _pick_examples(names):
    """เลือกชื่อมอนตัวอย่าง 2-3 ตัวแบบกระจายช่วง (หัว/กลาง/ท้าย) โดยไม่ซ้ำ"""
    uniq = []
    seen = set()
    for nm in names:
        if nm and nm not in seen:
            seen.add(nm)
            uniq.append(nm)
    if len(uniq) <= 3:
        return uniq
    return [uniq[0], uniq[len(uniq) // 2], uniq[-1]]


def autogen_roadmap(cache_dir):
    """สร้างโรดแมปอัตโนมัติจาก monsters.json — แบ่ง band ตามความหนาแน่นของมอน

    วิธี: เอาเลเวลมอน (ไม่ใช่บอส) มาเรียง แล้วตัดเป็น band ด้วย quantile ตามจำนวนมอน
    (ช่วงเลเวลที่มอนหนาแน่นจะถูกซอยถี่กว่า) ตั้งเป้าประมาณ ~20 lv ต่อ band, สูงสุด 10 band
    แต่ละ band: map="" warp_macro=null ให้ผู้ใช้ไปเติม, note=ตัวอย่างชื่อมอน 2-3 ตัวในช่วง

    ไม่มี/อ่าน monsters.json ไม่ได้ -> คืน [_FALLBACK_BAND] (ฟาร์มทั่วไปช่วงกว้าง)
    """
    mons = _load_monsters(cache_dir)
    if not mons:
        return [dict(_FALLBACK_BAND)]
    mons.sort(key=lambda t: t[0])
    levels = [lv for lv, _ in mons]
    n = len(levels)
    lo_all, hi_all = levels[0], levels[-1]
    span = hi_all - lo_all + 1

    # จำนวน band เป้าหมาย ~20 lv/band, คุมไว้ 1..10 และไม่เกินจำนวนเลเวลที่ต่างกัน
    N = max(1, round(span / 20.0))
    N = min(N, 10)
    N = min(N, len(set(levels)))
    N = max(N, 1)

    # จุดตัด (เลเวลล่างของแต่ละ band) ด้วย quantile ตามจำนวนมอน แล้ว dedupe ให้เพิ่มขึ้นจริง
    cuts = [levels[i * n // N] for i in range(N)]
    lows = []
    for c in cuts:
        if not lows or c > lows[-1]:
            lows.append(c)
    N = len(lows)

    bands = []
    for i in range(N):
        lo = 1 if i == 0 else lows[i]                       # band แรกครอบตั้งแต่ 1
        hi = (lows[i + 1] - 1) if i + 1 < N else hi_all     # ต่อกันไม่มีช่องว่าง
        if hi < lo:
            hi = lo
        names = [nm for lv, nm in mons if lo <= lv <= hi]
        pick = _pick_examples(names)
        note = ("ตัวอย่างมอน: " + ", ".join(pick)) if pick else "ฟาร์มทั่วไป"
        bands.append({"lv": [lo, hi], "map": "", "warp_macro": None, "note": note})
    return bands


def default_roadmap():
    """คืนโรดแมปเริ่มต้น: ถ้ามีไฟล์ agents_roadmap.json ที่ราก APP_DIR ใช้ไฟล์นั้น

    ไม่มีไฟล์/ไฟล์ว่าง -> autogen จาก APP_DIR/gamedata_cache/monsters.json
    """
    path = os.path.join(APP_DIR, ROADMAP_FILENAME)
    bands = load_roadmap(path)
    if bands:
        return bands
    return autogen_roadmap(os.path.join(APP_DIR, CACHE_DIRNAME))
