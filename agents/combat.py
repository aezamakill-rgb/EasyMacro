"""CombatAgent — นักรบ: กดสกิลตีมอนเมื่อมอนเข้าระยะ (engage) / เงียบสนิท (hold)

ฟัง task.assign (เฉพาะ agent=="combat") + world.state
โหมด engage: กดสกิลวน attack_keys คั่น attack_gap — มอนกองใหญ่พอจึงผสม aoe_keys เข้าวงรอบ
pure python — ไม่แตะไลบรารีเกมเอง ส่งทุกอย่างผ่าน exec.command ให้ Execution ทำแทน
"""
import math
import time

from . import messages as M
from .base import BaseAgent


def _cal_ok(cal):
    """เมทริกซ์จูน aim_cal ใช้ได้ไหม (มีครบ 4 ค่า + ขนาดสมเหตุผล + ไม่เสื่อม)"""
    if not isinstance(cal, dict):
        return False
    try:
        exx, exy, eyx, eyy = cal["m00"], cal["m01"], cal["m10"], cal["m11"]
    except (KeyError, TypeError):
        return False
    mx = math.hypot(exx, exy)
    my = math.hypot(eyx, eyy)
    if not (1.0 <= mx <= 60 and 1.0 <= my <= 60):
        return False
    dot = abs((exx / mx) * (eyx / my) + (exy / mx) * (eyy / my))
    return dot <= 0.6


class CombatAgent(BaseAgent):
    TICK = 0.15
    SUBSCRIPTIONS = (M.T_TASK_ASSIGN, M.T_WORLD_STATE)

    def on_start(self):
        self._mode = "hold"        # "engage" | "hold" — เริ่มเงียบไว้ก่อน
        self._state = None         # world.state ล่าสุด
        self._last_tap = 0.0       # เวลากดสกิลล่าสุด (monotonic)
        self._last_click = 0.0     # เวลาคลิกตีมอนล่าสุด (monotonic)
        self._rr = 0               # ตัวนับวงรอบสกิล (round-robin)
        self._prev_cluster = None  # cluster_size ของ engage tick ก่อนหน้า (ไว้นับคิลโดยประมาณ)

    def on_event(self, ev):
        if ev.topic == M.T_WORLD_STATE:
            self._state = ev.data
        elif ev.topic == M.T_TASK_ASSIGN and ev.data.get("agent") == "combat":
            # งานใหม่ทับงานเก่าเสมอ — task อื่นนอกจาก engage ถือเป็น hold ทั้งหมด
            self._mode = "engage" if ev.data.get("task") == "engage" else "hold"
            self._prev_cluster = None
            self.publish(M.T_TASK_STATUS, task_id=ev.data.get("task_id"),
                         agent="combat", status="started", detail=f"mode={self._mode}")

    def on_tick(self):
        if (self._mode != "engage" or not self.ctx.session_on.is_set()
                or self.ctx.halt.is_set()):
            return
        st = self._state
        if not st or st.get("screen") != "in_game":
            return
        dist = self._nearest_dist(st)
        if dist is None or dist >= float(self.ctx.config.get("engage_range", 45)):
            self._prev_cluster = None  # หลุดระยะ = เริ่มนับกลุ่มใหม่ (กันนับคิลมั่ว)
            return
        self._count_kills(st)
        self._tap_next(st)
        self._click_target(st)     # เล็ง+คลิกตีมอน (ถ้าเปิด attack_click)

    # ---------------- helper ----------------
    def _nearest_offset(self, st):
        """offset (dx,dy) ของมอนใกล้สุดจากกลางมินิแมพ — คลิกเล็งไปตัวที่ใกล้จริง
        (cluster_dir คือ centroid กลุ่ม อาจไม่ใช่ตัวที่กัดเราอยู่)"""
        best, bd = None, None
        cen = st.get("minimap_center")
        for m in st.get("monsters") or []:
            if not cen:
                break
            dd = math.hypot(m[0] - cen[0], m[1] - cen[1])
            if bd is None or dd < bd:
                best, bd = (m[0] - cen[0], m[1] - cen[1]), dd
        if best is None:
            cd = st.get("cluster_dir")   # ไม่มีรายตัว ใช้ทิศกลุ่มแทน
            if cd and (cd[0] or cd[1]):
                best = (cd[0], cd[1])
        return best

    def _click_target(self, st):
        """ฉายตำแหน่งมอนบนมินิแมพ -> พิกัดจอ แล้วคลิกซ้ายตีมอน (โหมด 'ตีธรรมดา')
        จอ = กลางหน้าต่างเกม + M·(offset มินิแมพจากกลาง)   (M = aim_cal)
        เปิดด้วย config attack_click; ต้องมี aim_cal ที่ใช้ได้ + จุดกลางหน้าต่าง"""
        cfg = self.ctx.config
        if not cfg.get("attack_click"):
            return
        cal = cfg.get("aim_cal")
        wc = st.get("win_center")
        if not _cal_ok(cal) or not wc:
            return
        off = self._nearest_offset(st)
        if off is None:
            return
        now = time.monotonic()
        if now - self._last_click < float(cfg.get("attack_gap", 0.35)):
            return
        self._last_click = now
        dx, dy = off
        sx = wc[0] + cal["m00"] * dx + cal["m01"] * dy
        sy = wc[1] + cal["m10"] * dx + cal["m11"] * dy
        self.publish(M.T_EXEC_CMD, cmd=M.CMD_CLICK,
                     x=int(round(sx)), y=int(round(sy)), button="left")

    def _nearest_dist(self, st):
        """ระยะมอนใกล้สุด (px มินิแมพ) — รวมทั้ง |cluster_dir| และมอนเดี่ยวใกล้สุด เอาค่าน้อยสุด
        (centroid อย่างเดียวพลาดมอนที่กัดตัวเราอยู่แต่อยู่นอกกลุ่ม)"""
        cands = []
        cd = st.get("cluster_dir")
        if cd:
            cands.append(math.hypot(cd[0], cd[1]))
        mons = st.get("monsters") or []
        cen = st.get("minimap_center")
        if mons and cen:
            cands.append(min(math.hypot(m[0] - cen[0], m[1] - cen[1]) for m in mons))
        return min(cands) if cands else None

    def _count_kills(self, st):
        """heuristic: cluster_size ลดลงระหว่าง engage ติดกัน = ฆ่าได้ราวๆ เท่าที่ลด"""
        cur = int(st.get("cluster_size") or 0)
        if self._prev_cluster is not None and cur < self._prev_cluster:
            self.publish(M.T_LEARN_METRIC, name="kill_est",
                         value=float(self._prev_cluster - cur))
        self._prev_cluster = cur

    def _tap_next(self, st):
        """กดสกิลถัดไปแบบวนรอบ คั่นอย่างน้อย attack_gap วินาที"""
        cfg = self.ctx.config
        keys = list(cfg.get("attack_keys") or [])
        aoe = list(cfg.get("aoe_keys") or [])
        if aoe and int(st.get("cluster_size") or 0) >= int(cfg.get("aoe_min_cluster", 3)):
            keys += aoe  # มอนกองใหญ่ — ผสมสาย AOE เข้าวงรอบด้วย
        if not keys:
            return
        now = time.monotonic()
        if now - self._last_tap < float(cfg.get("attack_gap", 0.35)):
            return  # ยังไม่ครบช่วงคั่น
        self._last_tap = now
        key = keys[self._rr % len(keys)]
        self._rr += 1
        self.publish(M.T_EXEC_CMD, cmd=M.CMD_TAP, key=key)
