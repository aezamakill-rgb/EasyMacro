"""NavigationAgent — ขาของบอท: เดินเข้าหากลุ่มมอน / ถอยหนี / กดเกิดใหม่ / อยู่เฉย

ฟัง task.assign (agent=="navigation") + world.state แล้วแปลงเป็นคำสั่งเดิน
(CMD_HOLD_MOVE / CMD_STOP_MOVE / CMD_CLICK / CMD_PLAY_MACRO) ส่งให้ Execution
ไม่แตะอุปกรณ์เอง — pure python ล้วน (ไม่พึ่ง main.py) เทส headless ได้
"""
import math
import os
import random
import time

from . import messages as M
from .base import BaseAgent

# ตารางปุ่ม 8 ทิศ เรียงตามมุม sector ละ 45° (0=ขวา หมุนตามเข็ม — แกน y ของจอชี้ลง)
_SECTOR_KEYS = ({"d"}, {"s", "d"}, {"s"}, {"s", "a"},
                {"a"}, {"w", "a"}, {"w"}, {"w", "d"})

_MODES = ("seek_cluster", "retreat", "revive", "travel", "idle")

GIVEUP_SEC = 2.5       # ติด (สไลด์แล้วไม่หลุด) นานเกินนี้ = เลิกไล่เป้านี้
BLACKLIST_SEC = 6.0    # ข้ามกลุ่มมอนที่เข้าไม่ถึงนานเท่านี้ แล้วค่อยลองใหม่
BLACKLIST_R = 45.0     # รัศมีถือว่าเป็นกลุ่มเดียวกัน (px บนมินิแมพ)
BACKOFF_SEC = 1.0      # ถอยออกจากกำแพงก่อนไปหากลุ่มใหม่
TRAVEL_TIMEOUT = 130.0  # travel: ยิงมาโครแล้วเงียบเกินนี้ (มาโครเพดาน 120s) = ถือว่าล้มเหลว กันแขวน


def vec_to_keys(dx, dy):
    """เวกเตอร์ (แกน y ลง) -> ชุดปุ่ม WASD 8 ทิศ  เช่น (0,-1)->{"w"}, (1,-1)->{"w","d"}"""
    if abs(dx) < 1e-9 and abs(dy) < 1e-9:
        return set()
    sect = round(math.atan2(dy, dx) / (math.pi / 4)) % 8
    return set(_SECTOR_KEYS[sect])


def cal_is_valid(cal):
    """เช็คว่าเมทริกซ์จูนยังมีสภาพดีไหม (พอร์ตจาก main.py — ห้าม import main):
    สองแกนต้องเกือบตั้งฉากกัน และขนาดสมเหตุผล — ค่าที่เสื่อมทำให้เดินมั่ว"""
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


def vec_to_keys_cal(dx, dy, cal, second=0.45):
    """เลือกปุ่มเดิน 1-2 ปุ่มจากเมทริกซ์จูน (พอร์ต walk_keys_from_cal ของ main.py):
    ใช้ทิศจริงของแต่ละปุ่มที่วัดจากการจูน — แมพหมุนกี่องศาก็เลือกปุ่มถูก
    ปุ่มที่สองเอาเฉพาะที่ช่วยจริง (คะแนน >= second เท่าของปุ่มหลัก และ > 0.25)"""
    n = math.hypot(dx, dy)
    if n < 1e-6:
        return set()
    ux, uy = dx / n, dy / n
    ex, ey = (cal["m00"], cal["m01"]), (cal["m10"], cal["m11"])
    em = math.hypot(ex[0], ex[1]) or 1.0
    eym = math.hypot(ey[0], ey[1]) or 1.0
    sd = (ex[0] * ux + ex[1] * uy) / em
    ss = (ey[0] * ux + ey[1] * uy) / eym
    kx = ("d", sd) if sd >= 0 else ("a", -sd)
    ky = ("s", ss) if ss >= 0 else ("w", -ss)
    first, other = (kx, ky) if kx[1] >= ky[1] else (ky, kx)
    keys = {first[0]}
    if other[1] >= second * first[1] and other[1] > 0.25:
        keys.add(other[0])
    return keys


class NavigationAgent(BaseAgent):
    """เดินตามงานจาก TaskAgent — ส่ง HOLD_MOVE เฉพาะตอนชุดปุ่มเปลี่ยน (dedupe)"""

    SUBSCRIPTIONS = (M.T_TASK_ASSIGN, M.T_WORLD_STATE, M.T_EXEC_APPLIED)
    TICK = 0.15

    def __init__(self, ctx, name=None):
        super().__init__(ctx, name)
        self._state = None         # world.state ล่าสุด
        self._mode = "idle"
        self._task_id = 0
        self._done = True          # งานจบแล้ว (retreat/revive รายงาน done ครั้งเดียว)
        self._held = set()         # ชุดปุ่มเดินที่สั่งค้างล่าสุด (ไว้ dedupe)
        self._held_ts = 0.0        # เวลาส่ง hold_move ล่าสุด (ไว้ส่งซ้ำกันคำสั่งหล่น)
        self._going_home = False   # ธง leash: กำลังเดินกลับบ้าน
        self._slide_left = False   # สลับข้างสไลด์หลบทุกรอบใหม่ที่ยังติด
        self._slide_until = 0.0
        self._stuck_since = 0.0    # monotonic เมื่อเริ่มติด (0 = ไม่ติด)
        self._blacklist = []       # [(x, y, until)] กลุ่มมอนที่เข้าไม่ถึง ข้ามชั่วคราว
        self._backoff_until = 0.0  # กำลังถอยออกจากที่ติดก่อนไปหากลุ่มใหม่
        self._backoff_keys = None
        self._retreat_until = 0.0
        self._retreat_keys = None
        self._retreat_pause_until = 0.0  # เว้นช่วงระหว่างรอบถอย (FLEE ต่อเนื่อง)
        self._last_click = 0.0
        self._travel_macro = None  # path มาโครวาร์ปของ band ปัจจุบัน (travel — ยิงครั้งเดียว)
        self._travel_fired = False    # travel: ยิงมาโครวาร์ปแล้ว (ธงกัน publish ซ้ำ + เริ่มรอ exec.applied)
        self._travel_fired_ts = 0.0   # travel: เวลายิงมาโคร (ไว้ตัดสิน timeout กันแขวน)

    # ---------------- รับ event ----------------
    def on_event(self, ev):
        if ev.topic == M.T_WORLD_STATE:
            self._state = ev.data
            # จบ revive แบบ event-driven ทันทีที่เห็น in_game — ไม่รอ on_tick
            # (on_tick ช้ากว่า preempt ของ Task ทำให้มาโครวาร์ปไม่ถูกยิง)
            if (self._mode == "revive" and not self._done
                    and ev.data.get("screen") == "in_game"):
                self._finish_revive()
        elif ev.topic == M.T_TASK_ASSIGN and ev.data.get("agent") == "navigation":
            self._assign(ev.data)
        elif ev.topic == M.T_EXEC_APPLIED:
            # travel: รอยืนยันผลมาโครวาร์ปก่อนจบงาน — ไม่งั้นวาร์ปล้มจะถูกนับว่าสำเร็จ
            # จับเฉพาะตอนอยู่โหมด travel + ยิงมาโครไปแล้ว + ยังไม่จบ (โหมดอื่นไม่แตะ)
            if (self._mode == "travel" and not self._done and self._travel_fired
                    and ev.data.get("cmd") == M.CMD_PLAY_MACRO):
                self._done = True
                if ev.data.get("done"):
                    self._status("done", "travel")
                else:
                    self._status("failed", "travel")   # คงสถานะ — progression ยัง need_travel

    def _assign(self, d):
        """รับงานใหม่ — ตัวใหม่ทับตัวเก่าเสมอ"""
        task = str(d.get("task") or "idle")
        if task not in _MODES:
            task = "idle"
        # ถูก preempt ออกจาก revive ทั้งที่เห็น in_game แล้วแต่ยังไม่ยิงมาโคร → ยิงก่อนสลับ (once)
        if (self._mode == "revive" and not self._done
                and (self._state or {}).get("screen") == "in_game"):
            self._finish_revive()
        self._stop(force=True)     # STOP_MOVE ก่อนเสมอ กันปุ่มค้างข้ามโหมด
        self._mode = task
        self._task_id = d.get("task_id", 0)
        self._done = False
        self._going_home = False
        self._slide_until = 0.0
        self._stuck_since = 0.0
        self._backoff_until = 0.0
        self._backoff_keys = None
        self._blacklist = []
        self._retreat_until = 0.0
        self._retreat_keys = None
        self._retreat_pause_until = 0.0
        self._last_click = 0.0
        # travel: เก็บ path มาโครวาร์ป (จาก params ของ band ก่อน ไม่มีค่อย fallback config)
        self._travel_macro = None
        self._travel_fired = False    # งานใหม่ = เริ่มยิงมาโครใหม่ได้ (ธง once รีเซ็ต)
        self._travel_fired_ts = 0.0
        if task == "travel":
            params = d.get("params") or {}
            self._travel_macro = str(params.get("macro")
                                     or self.ctx.config.get("warp_macro_file") or "")
        self._status("started", task)

    def _status(self, status, detail=""):
        self.publish(M.T_TASK_STATUS, task_id=self._task_id, agent="navigation",
                     status=status, detail=detail)

    # ---------------- สั่งเดิน (dedupe) ----------------
    def _hold(self, keys):
        keys = set(keys)
        if not keys:
            self._stop()
            return
        now = time.monotonic()
        # ส่งเมื่อชุดปุ่มเปลี่ยน หรือซ้ำทุก ~1s — กันคำสั่งที่ Execution ทิ้ง (rate limit)
        # ทำสถานะไม่ตรงค้าง (Execution diff เองอยู่แล้ว ไม่กดซ้ำ)
        if keys != self._held or now - self._held_ts >= 1.0:
            self._held = keys
            self._held_ts = now
            self.publish(M.T_EXEC_CMD, cmd=M.CMD_HOLD_MOVE, keys=sorted(keys))

    def _stop(self, force=False):
        if force or self._held:
            self.publish(M.T_EXEC_CMD, cmd=M.CMD_STOP_MOVE)
        self._held = set()

    def _keys_for(self, dx, dy):
        """เวกเตอร์ -> ชุดปุ่มเดิน: มี aim_cal ที่ valid ใช้แกนจูนจริง
        ไม่งั้น 8 ทิศเดิม + สวิตช์สลับ walk_swap_lr/ud ตาม config"""
        cfg = self.ctx.config
        cal = cfg.get("aim_cal")
        if cal and cal_is_valid(cal):
            return vec_to_keys_cal(dx, dy, cal)
        keys = vec_to_keys(dx, dy)
        if cfg.get("walk_swap_lr"):
            keys = {{"a": "d", "d": "a"}.get(k, k) for k in keys}
        if cfg.get("walk_swap_ud"):
            keys = {{"w": "s", "s": "w"}.get(k, k) for k in keys}
        return keys

    # ---------------- ลูปหลัก ----------------
    def on_tick(self):
        if self.ctx.halt.is_set() or not self.ctx.session_on.is_set():
            self._held = set()     # Execution ปล่อยปุ่มเองตอน halt/session หลุด — เคลียร์ dedupe ให้ตรง
            return
        now = time.monotonic()
        if self._mode == "seek_cluster":
            self._tick_seek(now)
        elif self._mode == "retreat":
            self._tick_retreat(now)
        elif self._mode == "revive":
            self._tick_revive(now)
        elif self._mode == "travel":
            self._tick_travel(now)
        # idle: STOP_MOVE ไปแล้วตอนรับงาน — เงียบ

    # ---------------- seek_cluster ----------------
    def _tick_seek(self, now):
        st = self._state
        if not st or st.get("screen") != "in_game":
            self._stop()
            return
        cfg = self.ctx.config
        # ถอยออกจากที่เพิ่งติด (เดินสวนสักครู่ให้หลุด) ก่อนไปหากลุ่มใหม่
        if now < self._backoff_until:
            if self._backoff_keys:
                self._hold(self._backoff_keys)
            return
        v = self._leash_vector(st, cfg)         # 1) leash: เกินรัศมี → กลับบ้านก่อน
        going_home = v is not None
        if v is None:
            v = self._target_vector(st, cfg, now)   # 2) เดินหากลุ่มมอนที่ "เข้าถึงได้"
            if v is None:                           # ไม่มีมอน/ถูกแบล็คลิสต์หมด/ถึงระยะแล้ว
                self._stop()
                self._stuck_since = 0.0
                return
        # 3) ติดกำแพง: สไลด์หลบก่อน ถ้ายังไม่หลุดใน GIVEUP_SEC = ยอมแพ้กลุ่มนี้ ไปหากลุ่มอื่น
        if bool(st.get("stuck")):
            if self._stuck_since == 0.0:
                self._stuck_since = now
            if now - self._stuck_since >= GIVEUP_SEC and not going_home:
                self._blacklist_target(st, now)     # จำว่ากลุ่มนี้เข้าไม่ถึง (ข้าม 6 วิ)
                self._backoff_keys = self._keys_for(-v[0], -v[1]) or {"s"}
                self._backoff_until = now + BACKOFF_SEC
                self._stuck_since = 0.0
                self._slide_until = 0.0
                self._hold(self._backoff_keys)      # ถอยออกทันที
                return
            if now >= self._slide_until:            # สไลด์ตั้งฉาก สลับข้างทุกรอบ
                self._slide_left = not self._slide_left
                self._slide_until = now + 0.6
            dx, dy = v
            v = (dy, -dx) if self._slide_left else (-dy, dx)   # หมุน 90°
        else:
            self._stuck_since = 0.0
        self._hold(self._keys_for(v[0], v[1]))

    def _blacklist_target(self, st, now):
        """จำจุดกลุ่มมอนที่เข้าไม่ถึง (หลังกำแพง) ไว้ข้ามชั่วคราว — เลือกกลุ่มอื่นแทน"""
        c = st.get("minimap_center") or [0.0, 0.0]
        tgt = st.get("cluster")
        if not tgt:
            ms = st.get("monsters") or []
            if ms:
                tgt = min(ms, key=lambda m: math.hypot(m[0] - c[0], m[1] - c[1]))
        if tgt:
            self._blacklist.append((float(tgt[0]), float(tgt[1]), now + BLACKLIST_SEC))
            self._status("blocked", "ข้ามกลุ่มมอนที่เข้าไม่ถึง")

    def _leash_vector(self, st, cfg):
        """เวกเตอร์เดินกลับบ้านถ้า leash ทำงานอยู่ — None = ไม่ติด leash"""
        if not cfg.get("leash_on"):
            self._going_home = False
            return None
        leash_r = float(cfg.get("leash_r", 70.0) or 70.0)
        dist = float(st.get("dist_home") or 0.0)
        if dist > leash_r:
            self._going_home = True
        elif dist < leash_r * 0.5:
            self._going_home = False            # ใกล้พอแล้ว ค่อยกลับไปหามอนต่อ
        if not self._going_home:
            return None
        pos = st.get("pos") or [0.0, 0.0]
        home = st.get("home") or [0.0, 0.0]
        # ทิศพื้นหลังเลื่อนสะสม (pos - home) = ทิศเดินกลับบ้านพอดี (ตรรกะ anchor เดิม)
        return (pos[0] - home[0], pos[1] - home[1])

    def _target_vector(self, st, cfg, now):
        """เวกเตอร์จากตัวเรา (minimap_center) ไปกลุ่มมอนที่เข้าถึงได้ — None = ไม่มี/ถึงแล้ว
        ข้ามกลุ่มที่อยู่ในแบล็คลิสต์ (เข้าไม่ถึง เพิ่งยอมแพ้ไป)"""
        c = st.get("minimap_center") or [0.0, 0.0]
        self._blacklist = [b for b in self._blacklist if b[2] > now]   # ล้างที่หมดอายุ

        def blocked(px, py):
            return any((px - bx) ** 2 + (py - by) ** 2 <= BLACKLIST_R * BLACKLIST_R
                       for bx, by, _ in self._blacklist)

        cluster = st.get("cluster")
        target = cluster if (cluster and not blocked(cluster[0], cluster[1])) else None
        if target is None:                      # cluster ถูกแบล็คลิสต์/ไม่มี → มอนใกล้สุดที่ไม่ถูกแบน
            best, bd = None, None
            for m in st.get("monsters") or []:
                if blocked(m[0], m[1]):
                    continue
                d = math.hypot(m[0] - c[0], m[1] - c[1])
                if bd is None or d < bd:
                    best, bd = m, d
            target = best
        if not target:
            return None                         # มอนถูกแบล็คลิสต์หมด → ยืนรอ (blacklist หมดอายุค่อยลองใหม่)
        dx, dy = target[0] - c[0], target[1] - c[1]
        if math.hypot(dx, dy) < float(cfg.get("reach_px", 12) or 12):
            return None                         # ถึงระยะแล้ว — หยุดให้ combat จัดการ
        return (dx, dy)

    # ---------------- retreat ----------------
    def _tick_retreat(self, now):
        if now < self._retreat_pause_until:     # เว้นช่วงระหว่างรอบถอย
            return
        if self._retreat_keys is None:          # เริ่มรอบถอย: ถอยห่างจากภัยคุกคาม
            st = self._state or {}
            bd = st.get("boss_dir")             # มีบอส = ถอยห่างบอสก่อน (ภัยหลัก)
            cd = st.get("cluster_dir")
            if bd and (bd[0] or bd[1]):
                v = (-bd[0], -bd[1])            # สวนทางบอส
            elif cd and (cd[0] or cd[1]):
                v = (-cd[0], -cd[1])            # สวนทางกลุ่มมอน
            else:
                a = random.uniform(0.0, 2.0 * math.pi)
                v = (math.cos(a), math.sin(a))  # ไม่รู้ทิศ → สุ่มทิศ
            self._retreat_keys = self._keys_for(v[0], v[1]) or {"s"}
            self._retreat_until = now + 1.2
        if now < self._retreat_until:
            self._hold(self._retreat_keys)
        else:
            self._stop()
            if not self._done:                  # task.status done ส่งครั้งแรกครั้งเดียว
                self._done = True
                self._status("done", "ถอยครบ 1.2s")
            # FLEE ยังต่อเนื่อง (mode ยังเป็น retreat) → เว้น ~1.5s แล้วถอยรอบใหม่
            self._retreat_keys = None
            self._retreat_pause_until = now + 1.5

    # ---------------- travel ----------------
    def _tick_travel(self, now):
        """travel: ยิงมาโครวาร์ปของ band แล้ว "รอยืนยัน" exec.applied ก่อนค่อยจบ
        (on_tick กันไว้แล้วเมื่อ halt/session หลุด; _done กันทำซ้ำหลังจบ)
        - ไม่มีไฟล์มาโครจริง → ไม่มีอะไรต้องวาร์ป จบ done ทันที
        - มีไฟล์ → ยิง play_macro ครั้งเดียว (ธง _travel_fired) แล้วรอผลใน on_event:
          done=True→done, done=False→failed (คงสถานะ ให้ progression ยัง need_travel)
        - ยิงแล้วเงียบเกิน TRAVEL_TIMEOUT → failed กันแขวน"""
        if self._done:
            return
        path = self._travel_macro or ""
        if not (path and os.path.isfile(path)):
            self._done = True                  # ไม่มีมาโครให้เล่น = ไม่ต้องวาร์ป
            self._status("done", "travel")
            return
        if not self._travel_fired:             # ยิงมาโครครั้งเดียว แล้วรอ exec.applied มายืนยัน
            self._travel_fired = True
            self._travel_fired_ts = now
            self.publish(M.T_EXEC_CMD, cmd=M.CMD_PLAY_MACRO, file=path)
            return
        if now - self._travel_fired_ts >= TRAVEL_TIMEOUT:   # รอผลนานเกิน = ถือว่าล้มเหลว
            self._done = True
            self._status("failed", "travel")

    # ---------------- revive ----------------
    def _finish_revive(self):
        """ปิดงาน revive: ยิง warp macro (ถ้ามีไฟล์) แล้วรายงาน done — once เท่านั้น"""
        if self._done:
            return
        self._done = True
        if not self.ctx.halt.is_set() and self.ctx.session_on.is_set():
            path = str(self.ctx.config.get("warp_macro_file") or "")
            if path and os.path.isfile(path):
                self.publish(M.T_EXEC_CMD, cmd=M.CMD_PLAY_MACRO, file=path)
        self._status("done", "ฟื้นแล้ว")

    def _tick_revive(self, now):
        if self._done:
            return
        st = self._state or {}
        screen = st.get("screen")
        if screen == "dead":
            xy = st.get("respawn_xy")
            if xy and now - self._last_click >= 2.0:   # คลิกปุ่มเกิดใหม่ ไม่ถี่กว่า 2 วิ
                self._last_click = now
                self.publish(M.T_EXEC_CMD, cmd=M.CMD_CLICK,
                             x=int(xy[0]), y=int(xy[1]), button="left")
        elif screen == "in_game":                      # ฟื้นแล้ว (fallback — ปกติจบใน on_event)
            self._finish_revive()

    def on_stop(self):
        self._stop()               # เผื่อยังถือปุ่มอยู่ตอนถูกสั่งปิด
