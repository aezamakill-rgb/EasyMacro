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
        self._hwnd = None             # หน้าต่างเกม (แคช หาใหม่ทุก ~5 วิ)
        self._hwnd_until = 0.0
        # แถบเลือด/มานา — แนวเดียวกับ _read_heal_pcts ใน main.py
        self._bars = {"hp": None, "mp": None}      # กรอบจอของแถบ (แคชจนกว่าจะอ่านพลาด)
        self._peaks = {"hp": 1, "mp": 1}           # ความกว้างเต็มหลอดที่เคยเห็น (สเกล %)
        self._next_find = {"hp": 0.0, "mp": 0.0}   # คูลดาวน์การหาแถบใหม่
        # สถิติอ่านเฟรม (learn.metric ทุก ~50 เฟรม)
        self._ok = 0
        self._fail = 0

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
        # 2) HP/MP ทุก ~2 tick / จอตาย ทุก ~3 tick
        if self._n % 2 == 0:
            self._read_vitals(em)
        if self._n % 3 == 0:
            self._check_screen(em, visible)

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
                dots = [[float(x), float(y)] for x, y, _a in em.find_red_dots(masked)]
            except Exception:
                dots = []
            try:   # บอส — find_boss คืน (x,y,area)|None
                c = (player[0], player[1]) if player else (w / 2.0, h / 2.0)
                b = em.find_boss(masked, c)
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
        try:
            shot, org = self._grab_game_client(em, self._get_hwnd(em))
            if shot is not None:
                btn = em.find_respawn_button(shot)
                if btn is not None:
                    screen = "dead"   # แปลงเป็นพิกัดจอจริง
                    respawn = [int(org[0] + btn[0]), int(org[1] + btn[1])]
                elif minimap_ok:
                    screen = "in_game"
            elif minimap_ok:
                screen = "in_game"    # แคปหน้าต่างไม่ได้แต่เห็นแผนที่ = ยังอยู่ในเกม
        except Exception:
            screen = "in_game" if minimap_ok else "unknown"
        self.publish(M.T_PERC_SCREEN, screen=screen, respawn_xy=respawn)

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

    # ---------------- สถิติ ----------------
    def _maybe_metric(self):
        total = self._ok + self._fail
        if total >= 50:
            self.publish(M.T_LEARN_METRIC, name="perception_fail_rate",
                         value=self._fail / total)
            self._ok = self._fail = 0
