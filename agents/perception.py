"""PerceptionAgent — "ตา" ของบอท: อ่านจอจริงแล้วประกาศ perception.minimap/.vitals/.screen

reuse ฟังก์ชันมองภาพจาก main.py (lazy import เท่านั้น — โหมด dry/test ที่ไม่มีจอเกม
ต้องไม่บังคับโหลด cv2/PIL/pydirectinput ตามกติกาสถาปัตยกรรม)
"""
import os
import sys
import time

from . import messages as M
from .base import BaseAgent


class PerceptionAgent(BaseAgent):
    SUBSCRIPTIONS = ()   # ผู้ผลิตล้วน — ไม่ฟังใคร

    def __init__(self, ctx):
        super().__init__(ctx)
        fps = float(ctx.config.get("perception_fps") or 5.0)
        self.TICK = 1.0 / max(0.5, fps)
        self.em = None                # โมดูล main (โหลด lazy ใน on_start)
        self._warned_em = False
        self._warned_region = False
        self._n = 0                   # ตัวนับ tick — คุมคาบ vitals (~2) / screen (~3)
        self._ref_gray = None         # เฟรมมินิแมพขาวดำก่อนหน้า ไว้เทียบ shift
        self._boss_trk = None         # BossTracker (สร้าง lazy) กันควัน/เอฟเฟกต์ขาวหลอกเป็นบอส
        self._hwnd = None             # หน้าต่างเกม (แคช หาใหม่ทุก ~5 วิ)
        self._hwnd_until = 0.0
        # แถบเลือด/มานา — แนวเดียวกับ _read_heal_pcts ใน main.py
        self._bars = {"hp": None, "mp": None}      # กรอบจอของแถบ (แคชจนกว่าจะอ่านพลาด)
        self._peaks = {"hp": 1, "mp": 1}           # ความกว้างเต็มหลอดที่เคยเห็น (สเกล %)
        self._next_find = {"hp": 0.0, "mp": 0.0}   # คูลดาวน์การหาแถบใหม่
        # สถิติอ่านเฟรม (learn.metric ทุก ~50 เฟรม)
        self._ok = 0
        self._fail = 0
        # auto-relocate กรอบแผนที่ (กรอบใน config ล้าสมัยเมื่อจอ/หน้าต่างขยับ)
        self._invis = 0               # นับเฟรมที่มองไม่เห็นแผนที่ติดกัน
        self._reloc_at = 0.0          # คูลดาวน์การลองหากรอบใหม่
        # อ่านเลเวล (OCR ตัวเลข template matching) — level_region + ชุด template
        # (level_digits_dir/0.png..9.png) มาจากเครื่องมือคาลิเบรต calibrate_level.py
        self._digits = None           # แคช template ตัวเลข 0-9 (โหลดครั้งเดียว); {} = โหลดแล้วแต่ไม่ครบ
        self._digits_src = None        # โฟลเดอร์ template ที่โหลดไว้ (path เปลี่ยน = โหลดใหม่)

    # ---------------- ชีวิต agent ----------------
    def on_start(self):
        self._ensure_em()

    def _ensure_em(self):
        """โหลด main.py แบบ lazy — คืน True เมื่อพร้อมใช้ (พลาดแล้วเตือนครั้งเดียว)"""
        if self.em is not None:
            return True
        try:
            root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            if root not in sys.path:
                sys.path.insert(0, root)
            import main as em   # import หนัก (cv2/PIL/pydirectinput) — ห้ามอยู่หัวไฟล์
            self.em = em
            return True
        except Exception as e:
            if not self._warned_em:
                self._warned_em = True
                self.log(f"โหลด main.py ไม่ได้ — perception ทำงานไม่ได้: {e}")
            return False

    # ---------------- ลูปหลัก ----------------
    def on_tick(self):
        if not self.ctx.session_on.is_set():
            return                     # บอทไม่ได้ทำงาน — พักเฉยๆ
        if not self._ensure_em():
            return
        em = self.em
        self._n += 1
        # อ่านเลเวลทุก ~5 tick — อิสระจากมินิแมพ (ไม่พึ่ง aim_region) และครอบ try/except เต็ม
        if self._n % 5 == 0:
            self._read_level(em)
        region = self.ctx.config.get("aim_region")
        if not region:
            if not self._warned_region:
                self._warned_region = True
                self.log("ไม่มี aim_region (กรอบมินิแมพ) — ตั้งในแอปหลักก่อน จอ=unknown")
            self.publish(M.T_PERC_SCREEN, screen="unknown", respawn_xy=None)
            return
        # 1) จับภาพมินิแมพ (นับสถิติอ่านได้/พลาด)
        try:
            frame = em.grab_bgr(region)
            self._ok += 1
        except Exception:
            self._fail += 1
            frame = None
        self._maybe_metric()
        if frame is None:
            return                     # เฟรมนี้พลาด — รอเฟรมหน้า
        visible = self._read_minimap(em, frame)
        # กรอบล้าสมัย (จอ/หน้าต่างขยับ) — มองไม่เห็นแผนที่ติดกันหลายเฟรม = ลองหากรอบใหม่
        if visible:
            self._invis = 0
        else:
            self._invis += 1
            if self._invis >= 8:
                self._maybe_relocate(em)
        # 2) HP/MP ทุก ~2 tick / จอตาย ทุก ~3 tick
        if self._n % 2 == 0:
            self._read_vitals(em)
        if self._n % 3 == 0:
            self._check_screen(em, visible)

    def _maybe_relocate(self, em):
        """หากรอบแผนที่ใหม่แบบเดียวกับแอปหลัก: สแกนหาไอคอนแผนที่แล้วคำนวณกรอบ
        เจอ+ยืนยันเห็นแผนที่จริง -> อัปเดต config กลาง + บันทึก agents_config.json"""
        now = time.time()
        if now < self._reloc_at:
            return
        self._reloc_at = now + 12.0   # คูลดาวน์ กันสแกนเต็มจอถี่เกิน
        try:
            import ctypes
            sw = ctypes.windll.user32.GetSystemMetrics(0)
            sh = ctypes.windll.user32.GetSystemMetrics(1)
            full = em.grab_bgr((0, 0, sw, sh))
            half = full.shape[1] // 2
            hit = em.find_map_icon(full[:, half:])   # แผนที่ปกติอยู่ครึ่งขวา
            off = half
            if hit is None:
                hit = em.find_map_icon(full)         # เผื่อผู้ใช้ย้ายหน้าต่างไปครึ่งซ้าย
                off = 0
            if hit is None:
                return
            ox, oy, w, h = 244, 292, 320, 320        # MAP_ICON_TO_REGION ของแอปหลัก
            x1 = max(0, min(int(hit[0] + off) - ox, sw - w))
            y1 = max(0, min(int(hit[1]) - oy, sh - h))
            region = [x1, y1, x1 + w, y1 + h]
            if not em.minimap_visible(em.grab_bgr(tuple(region))):
                return                                # กรอบใหม่ก็ไม่เห็นแผนที่ — ไม่ใช้
            self.ctx.config["aim_region"] = region
            self._ref_gray = None
            self._invis = 0
            self.log(f"หากรอบแผนที่ใหม่สำเร็จ: {region}")
            try:                                      # จำไว้ใช้รอบหน้า (override เฉพาะ agent)
                import json as _json
                p = os.path.join(os.path.dirname(os.path.dirname(
                    os.path.abspath(__file__))), "agents_config.json")
                try:
                    with open(p, encoding="utf-8") as f:
                        over = _json.load(f)
                    if not isinstance(over, dict):
                        over = {}
                except Exception:
                    over = {}
                over["aim_region"] = region
                with open(p, "w", encoding="utf-8") as f:
                    _json.dump(over, f, ensure_ascii=False)
            except Exception:
                pass
        except Exception:
            pass

    # ---------------- มินิแมพ ----------------
    def _read_minimap(self, em, frame):
        """อ่านมินิแมพ 1 เฟรม + ประกาศ T_PERC_MINIMAP — คืนว่าแผนที่ใช้ได้ไหม"""
        h, w = frame.shape[:2]
        player = boss = shift = None
        dots = []
        visible = False
        try:   # ต้องเช็คก่อน mask — mask_ui_icons ลบไอคอนที่ minimap_visible ใช้ดู
            visible = bool(em.minimap_visible(frame))
        except Exception:
            pass
        if visible:
            try:   # ทาดำไอคอน UI กันจับเป็นมอน/บอสปลอม
                masked = em.mask_ui_icons(frame)
            except Exception:
                masked = frame
            try:   # ตัวเรา — find_player_dot คืน (x,y) เสมอ (ไม่เจอธง = กลางกรอบ)
                p = em.find_player_dot(frame)
                player = [float(p[0]), float(p[1])]
            except Exception:
                player = None
            try:   # จุดมอน — find_red_dots คืน [(x,y,area),...] ตัด area ทิ้งตามสัญญา
                sens = int(self.ctx.config.get("aim_sens") or 3)   # ความไวที่ผู้ใช้จูนไว้
                dots = [[float(x), float(y)]
                        for x, y, _a in em.find_red_dots(masked, sensitivity=sens)]
            except Exception:
                dots = []
            try:   # บอส — find_boss คืน (x,y,area)|None ผ่าน BossTracker กันควัน/เอฟเฟกต์ขาว
                c = (player[0], player[1]) if player else (w / 2.0, h / 2.0)
                if self._boss_trk is None:
                    self._boss_trk = em.BossTracker()
                b = self._boss_trk.update(em.find_boss(masked, c), time.time())
                boss = [float(b[0]), float(b[1])] if b else None
            except Exception:
                boss = None
            # shift: เทียบเฟรมขาวดำกับเฟรมก่อน (เฟรมแรก/ขนาดเปลี่ยน = None)
            try:
                gray = frame.mean(axis=2)
                if self._ref_gray is not None and self._ref_gray.shape == gray.shape:
                    dx, dy = em._minimap_shift(self._ref_gray, gray)
                    shift = [int(dx), int(dy)]
                self._ref_gray = gray
            except Exception:
                self._ref_gray = None
        else:
            self._ref_gray = None   # แผนที่หาย — อย่าเทียบ shift ข้ามช่วงที่มองไม่เห็น
        self.publish(M.T_PERC_MINIMAP, player=player, dots=dots, boss=boss,
                     shift=shift, size=[int(w), int(h)])
        return visible

    # ---------------- HP / MP ----------------
    def _read_vitals(self, em):
        hp = mp = None
        hwnd = self._get_hwnd(em)
        if hwnd is not None:
            try:
                origin = em.window_origin(hwnd)
                now = time.time()
                hp = self._read_bar(em, "hp", origin, now)
                mp = self._read_bar(em, "mp", origin, now)
            except Exception:
                hp = mp = None
        self.publish(M.T_PERC_VITALS, hp=hp, mp=mp)

    def _read_bar(self, em, kind, origin, now):
        """อ่าน 1 หลอด -> 0..1 หรือ None (ตามแนว _read_heal_pcts ใน main.py)"""
        try:
            if self._bars[kind] is None:
                if now < self._next_find[kind]:
                    return None
                self._next_find[kind] = now + 10.0   # หาไม่เจอ เว้น 10 วิค่อยหาใหม่
                self._bars[kind] = (em.find_hp_bar(origin) if kind == "hp"
                                    else em.find_mp_bar(origin))
                if self._bars[kind] is None:
                    return None
            bar = em.grab_bgr(self._bars[kind])
            wpx = em.hp_green_width(bar) if kind == "hp" else em.mp_blue_width(bar)
            if wpx == 0:
                self._bars[kind] = None   # หลอดหายจากกรอบ (ขยับหน้าต่าง?) — หาใหม่
                return None
            self._peaks[kind] = max(self._peaks[kind], wpx)
            if self._peaks[kind] < 40:
                return None               # ยังไม่เคยเห็นหลอดยาวพอ — สเกลไม่น่าเชื่อ
            return min(1.0, wpx / self._peaks[kind])
        except Exception:
            return None

    # ---------------- จอตาย / สถานะจอ ----------------
    def _check_screen(self, em, minimap_ok):
        screen, respawn = "unknown", None
        win_center = None
        try:   # จุดกลางหน้าต่างเกม (พิกัดจอ) — ใช้ฉายตำแหน่งมอนบนมินิแมพ -> คลิกตีมอน
            hwnd = self._get_hwnd(em)
            if hwnd is not None:
                c = em.window_center(hwnd)
                if c:
                    win_center = [int(c[0]), int(c[1])]
        except Exception:
            win_center = None
        try:
            shot, org = self._grab_game_client(em, self._get_hwnd(em))
            if shot is not None:
                btn = em.find_respawn_button(shot)
                if btn is not None:
                    screen = "dead"   # แปลงเป็นพิกัดจอจริง
                    respawn = [int(org[0] + btn[0]), int(org[1] + btn[1])]
                elif minimap_ok:
                    screen = "in_game"
            else:
                # แคปหน้าต่างไม่ได้ (hwnd หาย) — สแกนเต็มจอก่อนสรุป กันพลาดจอตาย
                import ctypes
                sw = ctypes.windll.user32.GetSystemMetrics(0)
                sh = ctypes.windll.user32.GetSystemMetrics(1)
                full = em.grab_bgr((0, 0, sw, sh))
                btn = em.find_respawn_button(full)
                if btn is not None:
                    screen, respawn = "dead", [int(btn[0]), int(btn[1])]
                elif minimap_ok:
                    screen = "in_game"
        except Exception:
            screen = "in_game" if minimap_ok else "unknown"
        self.publish(M.T_PERC_SCREEN, screen=screen, respawn_xy=respawn,
                     win_center=win_center)

    def _grab_game_client(self, em, hwnd):
        """แคปพื้นที่หน้าต่างเกมเต็ม client -> (ภาพ BGR, (ox,oy)) หรือ (None, None)

        ต้องเต็มกรอบ — เกณฑ์ตำแหน่งปุ่มเกิดใหม่ใน find_respawn_button
        (กลางจอแนวนอน, y 0.6-0.9) วัดสัมพัทธ์กับภาพที่ส่งเข้าไป"""
        if hwnd is None:
            return None, None
        try:
            org = em.window_origin(hwnd)
            cen = em.window_center(hwnd)
            if not cen:
                return None, None
            cw, ch = (cen[0] - org[0]) * 2, (cen[1] - org[1]) * 2
            if cw < 200 or ch < 200:
                return None, None     # หน้าต่างเล็กผิดปกติ/ถูกย่อ — ไม่อ่าน
            return em.grab_bgr((org[0], org[1], org[0] + cw, org[1] + ch)), org
        except Exception:
            return None, None

    def _get_hwnd(self, em):
        """หน้าต่างเกม (แคช refresh ทุก ~5 วิ — EnumWindows ไม่ควรยิงทุก tick)"""
        now = time.monotonic()
        if now < self._hwnd_until:
            return self._hwnd
        self._hwnd_until = now + 5.0
        self._hwnd = None
        try:
            wins = em.find_game_windows(str(self.ctx.config.get("window_title") or "Spirit"))
            if wins:
                self._hwnd = wins[0][0]
        except Exception:
            pass
        return self._hwnd

    # ---------------- เลเวล (OCR ตัวเลข template matching) ----------------
    def _read_level(self, em):
        """อ่านเลข "เลเวล" จากกรอบ level_region ด้วยไปป์ไลน์กลาง level_ocr แล้วประกาศ
        T_PERC_LEVEL {level, conf}

        - ใช้ level_ocr.read_level ตัวเดียวกับเครื่องมือคาลิเบรต (calibrate_level.py) —
          binarize/segment/match จึงตรงกันเป๊ะ "คาลิเบรตผ่าน = อ่านได้จริง"
        - import level_ocr แบบ lazy ในเมธอดนี้ (root อยู่ใน sys.path หลัง _ensure_em แล้ว);
          level_ocr เองไม่แตะ cv2/numpy จนกว่าจะเรียกฟังก์ชัน — โหมด dry/test จึงยัง pure
        - region ไม่มี / template ไม่ครบ / อ่านพลาด -> publish level=None conf=0.0 (ลูปไม่พัง)
        """
        level, conf = None, 0.0
        try:
            region = self.ctx.config.get("level_region")
            if not region:                       # ยังไม่คาลิเบรตกรอบเลเวล
                self.publish(M.T_PERC_LEVEL, level=None, conf=0.0)
                return
            import level_ocr
            digits = self._ensure_digits(level_ocr)
            if not digits:                       # template ไม่ครบ 0-9 — อ่านไม่ได้
                self.publish(M.T_PERC_LEVEL, level=None, conf=0.0)
                return
            frame = em.grab_bgr(tuple(region))
            level, conf = level_ocr.read_level(frame, digits)
        except Exception:
            level, conf = None, 0.0              # อ่านพลาด — เงียบ ไม่ให้ลูป perception ล้ม
        self.publish(M.T_PERC_LEVEL, level=level, conf=float(conf))

    def _ensure_digits(self, level_ocr):
        """โหลด template ตัวเลข 0-9 ผ่าน level_ocr.load_digit_templates ครั้งเดียว
        (แคชตามโฟลเดอร์ — path เดิมไม่โหลดซ้ำ)

        ครบ 10 ตัว -> dict{0..9: ภาพ}; ไม่ครบ/ไม่มีโฟลเดอร์ -> {} (ปิดการอ่านเลเวล)"""
        digdir = self.ctx.config.get("level_digits_dir")
        if self._digits is not None and self._digits_src == digdir:
            return self._digits              # แคชแล้ว (path เดิม) — ไม่โหลดซ้ำทุกครั้ง
        self._digits_src = digdir
        self._digits = level_ocr.load_digit_templates(digdir)
        if not self._digits:
            self.log("template เลเวลไม่ครบ 0-9 — ปิดการอ่านเลเวล")
        return self._digits

    # ---------------- สถิติ ----------------
    def _maybe_metric(self):
        total = self._ok + self._fail
        if total >= 50:
            self.publish(M.T_LEARN_METRIC, name="perception_fail_rate",
                         value=self._fail / total)
            self._ok = self._fail = 0
