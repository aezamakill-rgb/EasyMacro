"""โหลด/รวมค่าตั้งของระบบ Agent

ลำดับ override:  DEFAULTS  <  config.json (ของแอปหลัก — ใช้ค่าที่ผู้ใช้ตั้งไว้แล้ว
เช่น aim_region, ปุ่มโจมตี, กติกาฮีล)  <  agents_config.json (ปรับเฉพาะระบบ agent)
"""
import json
import os

APP_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DEFAULTS = {
    # perception
    "perception_fps": 5.0,
    "aim_region": None,           # [x1,y1,x2,y2] กรอบมินิแมพบนจอ (ปกติมาจาก config.json แอปหลัก)
    "window_title": "Spirit",     # ส่วนของชื่อหน้าต่างเกม ใช้หา hwnd
    # combat
    "attack_keys": ["1"],
    "aoe_keys": [],
    "attack_gap": 0.35,           # วินาทีระหว่างกดสกิล
    "aoe_min_cluster": 3,         # มอนกองกันกี่ตัวขึ้นไปค่อยใช้สาย AOE
    "engage_range": 45,           # px บนมินิแมพ — มอนใกล้กว่านี้ = เริ่มตี
    "attack_click": False,        # 'ตีธรรมดา': คลิกซ้ายใส่มอนใกล้สุด (เล็งผ่าน aim_cal) เสริมกดสกิล
    # navigation
    "reach_px": 12,               # เข้าใกล้เป้ากว่านี้ = ถึงแล้ว
    "leash_on": True,
    "leash_r": 70.0,
    "stuck_secs": 2.5,            # เดินแต่ตำแหน่งไม่ขยับนานเท่านี้ = ติด
    "aim_cal": None,              # เมทริกซ์จูนทิศ {m00,m01,m10,m11,k} จากแอปหลัก (แมพหมุนก็เดินถูก)
    "walk_swap_lr": False,        # สวิตช์สลับแกนซ้าย-ขวา/บน-ล่าง (fallback เมื่อไม่มี aim_cal)
    "walk_swap_ud": False,
    "aim_sens": 3,                # ความไวจับจุดแดง (1-5) ที่ผู้ใช้จูนไว้
    # economy (ยา/ทรัพยากร)
    "heal": [],                   # [{"bar":"hp","pct":40,"key":"9","cd":1.0}, ...]
    # planning
    "flee_hp_pct": 20.0,
    "avoid_boss": True,          # เจอบอสในแมพให้ถอยห่าง (พอร์ตจากแอปหลัก)
    "boss_avoid_r": 120.0,       # บอสใกล้กว่านี้ (px บนมินิแมพ) = หนี
    # safety
    "panic_key": "end",           # ปุ่มหยุดฉุกเฉิน (กด = หยุดทั้งระบบ)
    "no_panic_listener": False,   # True = ไม่ตั้ง global hotkey (ใช้ตอนเทส)
    "deaths_stop": 3,
    "deaths_window_sec": 600,
    "perception_stale_sec": 6.0,
    "exec_rate_limit": 15.0,      # คำสั่ง/วินาที เกินนี้ = ผิดปกติ
    "notify_url": "",
    # execution
    "warp_macro_file": os.path.join(APP_DIR, "warp_macro.json"),
    # learning
    "log_dir": os.path.join(APP_DIR, "agents_logs"),
    "report_every_sec": 60,
    # progression (ปั้นตัวละคร: อ่านเลเวล -> ไล่ band -> เดินทาง)
    "level_region": None,             # [x1,y1,x2,y2] กรอบเลขเลเวลบนจอ (ตั้งจาก calibrate_level.py)
    "level_digits_dir": os.path.join(APP_DIR, "level_digits"),  # ต้นแบบ 0.png..9.png
    "level_cap": 150,                 # เลเวลสูงสุด — ถึงแล้ว = capped (IDLE)
    "manual_level": None,             # เลเวลกรอกมือ ใช้แทน OCR ตอนยังไม่คาลิเบรต
    "roadmap_file": os.path.join(APP_DIR, "agents_roadmap.json"),  # ตาราง band ตามช่วงเลเวล
    # maintenance (ดูแลตัวละคร: อัพสกิล/สเตต/จัดของ)
    "maint_on": False,
    "maint_skill_keys": [],           # ปุ่มอัพสกิลตามลำดับ
    "maint_stat_keys": [],            # ปุ่มอัพสเตตตามลำดับ
    "maint_inv_keys": [],             # ปุ่มจัดของ/เก็บของ
    "maint_inv_every_sec": 300,       # จัดของทุกกี่วินาที
}


def _split_keys(s):
    """'1,2 ,3' -> ['1','2','3']"""
    return [k.strip() for k in str(s).split(",") if k.strip()]


def _f(x, default):
    try:
        return float(x)
    except (TypeError, ValueError):
        return default


def load_config():
    cfg = dict(DEFAULTS)
    # ---- ค่าที่ผู้ใช้ตั้งไว้แล้วในแอปหลัก ----
    app = {}
    try:
        with open(os.path.join(APP_DIR, "config.json"), encoding="utf-8") as f:
            app = json.load(f)
    except Exception:
        pass
    if isinstance(app, dict) and app:
        if app.get("aim_region"):
            cfg["aim_region"] = app["aim_region"]
        if app.get("attack_keys"):
            cfg["attack_keys"] = _split_keys(app["attack_keys"]) or cfg["attack_keys"]
        if app.get("bg_title"):
            cfg["window_title"] = str(app["bg_title"]).strip() or cfg["window_title"]
        cfg["reach_px"] = _f(app.get("reach_px"), cfg["reach_px"])
        # หมายเหตุ: บอทตัวใหม่ "ปักหลักจุดเริ่ม" (leash) เป็นค่าเริ่มต้นเสมอ —
        # ไม่สืบทอดสวิตช์ leash_on ที่ปิดไว้ในแอปหลัก (ปิดเพราะ leash รุ่นเก่าบั๊ก)
        # ปิด/ปรับได้ที่ agents_config.json (leash_on / leash_r)
        cfg["leash_r"] = _f(app.get("leash_r"), cfg["leash_r"])
        # ธงเปิด/ปิดหนีเลือดต่ำของแอปหลัก — ปิดอยู่ = ไม่หนี (ตั้ง pct เป็น 0)
        if app.get("flee_hp_on", True):
            cfg["flee_hp_pct"] = _f(app.get("flee_hp_pct"), cfg["flee_hp_pct"])
        else:
            cfg["flee_hp_pct"] = 0.0
        cfg["avoid_boss"] = bool(app.get("avoid_boss", True))
        cal = app.get("aim_cal")
        if isinstance(cal, dict) and all(k in cal for k in ("m00", "m01", "m10", "m11")):
            cfg["aim_cal"] = cal
        cfg["walk_swap_lr"] = bool(app.get("walk_swap_lr", False))
        cfg["walk_swap_ud"] = bool(app.get("walk_swap_ud", False))
        try:
            cfg["aim_sens"] = max(1, min(5, int(_f(app.get("aim_sens"), 3))))
        except Exception:
            pass
        if app.get("notify_url"):
            cfg["notify_url"] = str(app["notify_url"]).strip()
        heal = []
        for row in app.get("heal_rows") or []:
            try:
                if not row.get("enabled") or not str(row.get("key", "")).strip():
                    continue
                heal.append({"bar": row.get("bar", "hp"),
                             "pct": _f(row.get("pct"), 40),
                             "key": str(row["key"]).strip(),
                             "cd": _f(row.get("cd"), 1.0)})
            except Exception:
                continue
        if heal:
            cfg["heal"] = heal
    # ---- override เฉพาะระบบ agent ----
    try:
        with open(os.path.join(APP_DIR, "agents_config.json"), encoding="utf-8") as f:
            over = json.load(f)
        if isinstance(over, dict):
            cfg.update(over)
    except Exception:
        pass
    return cfg
