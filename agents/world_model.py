"""WorldModelAgent — รวม perception เป็น world.state snapshot เดียว + ตรวจ transition เป็น world.event

pure python ล้วน ไม่แตะ main/ไลบรารีเกม — ใช้ในยูนิตเทส headless ได้
"""
import math
import time

from . import messages as M
from .base import BaseAgent

CLUSTER_R = 45.0   # รัศมีจับกลุ่มมอนบนมินิแมพ (px)
MOVE_EPS = 1.0     # |shift| เกินนี้ = แผนที่เลื่อนจริง (กำลังเคลื่อนที่)
MAX_SHIFT = 45.0   # |shift| เกินนี้ = สไปก์จากแผนที่หมุน — จำกัดไว้กัน pos/dist_home เพี้ยน
SCREEN_CONFIRM = 2      # เห็นค่า screen ใหม่ติดกันครบกี่ event ถึงยอมรับ (กันจอกระพริบ)
DEATH_COOLDOWN = 10.0   # วินาที — ห้ามนับ death ใหม่เร็วกว่านี้ (กันนับซ้ำรัว)


def find_cluster(dots, radius=CLUSTER_R):
    """หากลุ่มหนาแน่นสุด: จุดที่มีเพื่อนบ้านในรัศมีเยอะสุด -> (centroid [x,y]|None, ขนาดกลุ่ม)

    O(n^2) พอ — มอนบนมินิแมพไม่เกินหลักร้อยจุด
    """
    if not dots:
        return None, 0
    r2 = radius * radius
    best_i, best_n = 0, -1
    for i, (x, y) in enumerate(dots):
        n = 0
        for x2, y2 in dots:
            if (x - x2) ** 2 + (y - y2) ** 2 <= r2:
                n += 1
        if n > best_n:
            best_n, best_i = n, i
    bx, by = dots[best_i]
    grp = [(x, y) for x, y in dots if (x - bx) ** 2 + (y - by) ** 2 <= r2]
    cx = sum(p[0] for p in grp) / len(grp)
    cy = sum(p[1] for p in grp) / len(grp)
    return [cx, cy], len(grp)


class WorldModelAgent(BaseAgent):
    """โลกจำลอง: ฟัง perception.* + exec.* + task.status -> world.state ทุก tick + world.event ตอน transition"""

    TICK = 0.2
    SUBSCRIPTIONS = ("perception.*", M.T_EXEC_APPLIED, M.T_EXEC_RELEASED,
                     M.T_TASK_STATUS)

    def __init__(self, ctx):
        super().__init__(ctx)
        # ---- ข้อมูลล่าสุดจาก perception ----
        self._got_perc = False       # เคยได้ perception อย่างน้อย 1 ครั้งหรือยัง
        self._perc_ts = 0.0          # ts ของ event perception ล่าสุด
        self._screen = "unknown"
        self._scr_cand = None        # ค่า screen ใหม่ที่รอยืนยัน (debounce กันจอกระพริบ)
        self._scr_cand_n = 0
        self._respawn_xy = None
        self._win_center = None      # จุดกลางหน้าต่างเกม (พิกัดจอ) จาก perception
        self._hp = None
        self._mp = None
        self._dots = []
        self._boss = None
        self._player = None          # ตำแหน่งตัวเราจริงในภาพมินิแมพ (None = ใช้กึ่งกลางภาพ)
        self._size = [0, 0]          # ขนาดภาพมินิแมพ [w,h]
        self._last_shift = None
        self._cluster = None
        self._cluster_size = 0
        # ---- สถานะสะสม ----
        self._pos = [0.0, 0.0]       # ผลรวม shift (ทิศที่พื้นหลังเลื่อน = ทิศเดินกลับบ้าน)
        self._home = [0.0, 0.0]
        self._home_pending = False   # รอเก็บ home ที่ข้อมูลแรกหลัง session เริ่ม
        self._deaths = 0
        self._last_death_ts = None   # monotonic ของ death ที่นับล่าสุด (คูลดาวน์กันนับซ้ำ)
        self._nav_revive = False     # งานปัจจุบันของ navigation คือ revive (ไว้จับตอน done)
        # ---- session ----
        self._sess_prev = False
        self._sess_start = 0.0
        # ---- stuck ----
        self._move_cmd = False       # กำลังถูกสั่งเดิน (เห็น hold_move keys ไม่ว่าง)
        self._move_progress_ts = 0.0 # monotonic ของ "แผนที่เลื่อนจริง" ครั้งล่าสุดระหว่างสั่งเดิน
        self._stuck = False

    # ---------------- รับ event ----------------
    def on_event(self, ev):
        d = ev.data
        if ev.topic == M.T_EXEC_APPLIED:
            self._on_exec(d)
            return
        if ev.topic == M.T_EXEC_RELEASED:  # Execution ปล่อยปุ่มหมด (halt/session หลุด) — จบสถานะสั่งเดิน
            self._end_move_cmd()
            return
        if ev.topic == M.T_TASK_STATUS:
            self._on_task_status(d)
            return
        # perception.* — จำเวลาข้อมูลล่าสุด + เก็บ home ถ้าเพิ่งเริ่ม session
        self._perc_ts = ev.ts
        self._got_perc = True
        if self._home_pending:
            self._home = [self._pos[0], self._pos[1]]
            self._home_pending = False
        if ev.topic == M.T_PERC_MINIMAP:
            self._on_minimap(d)
        elif ev.topic == M.T_PERC_VITALS:
            self._hp = d.get("hp")
            self._mp = d.get("mp")
        elif ev.topic == M.T_PERC_SCREEN:
            self._on_screen(d)

    def _on_minimap(self, d):
        shift = d.get("shift")
        self._last_shift = shift
        mag = math.hypot(shift[0], shift[1]) if shift is not None else 0.0
        if shift is not None:
            # สะสม pos สำหรับ leash — จำกัดสไปก์จากแผนที่หมุนไม่ให้ dist_home กระโดด
            if mag <= MAX_SHIFT:
                self._pos[0] += shift[0]
                self._pos[1] += shift[1]
            else:
                s = MAX_SHIFT / mag
                self._pos[0] += shift[0] * s
                self._pos[1] += shift[1] * s
        # stuck จาก "แผนที่เลื่อนจริง": ถูกสั่งเดินแล้วแผนที่เลื่อน = ยังเดินได้ (ไม่ติด)
        if self._move_cmd and mag > MOVE_EPS:
            self._move_progress_ts = time.monotonic()
            self._set_stuck(False)
        self._dots = [list(p) for p in (d.get("dots") or [])]
        player = d.get("player")     # ตำแหน่งตัวเราจริง (None = perception หาไม่เจอ)
        self._player = list(player) if player is not None else None
        size = d.get("size")
        if size:
            self._size = list(size)
        self._cluster, self._cluster_size = find_cluster(self._dots)
        # transition บอสโผล่/หาย
        boss = d.get("boss")
        if boss is not None and self._boss is None:
            self.publish(M.T_WORLD_EVENT, kind="boss_seen", pos=list(boss))
        elif boss is None and self._boss is not None:
            self.publish(M.T_WORLD_EVENT, kind="boss_gone")
        self._boss = list(boss) if boss is not None else None

    def _on_screen(self, d):
        scr = d.get("screen") or "unknown"
        self._respawn_xy = d.get("respawn_xy")
        wc = d.get("win_center")
        if wc is not None:
            self._win_center = list(wc)   # จุดกลางหน้าต่างเกม (พิกัดจอ) ไว้ฉายคลิกตีมอน
        if scr == self._screen:      # ค่าเดิม — ล้างตัวรอยืนยัน
            self._scr_cand, self._scr_cand_n = None, 0
            return
        # debounce: ยอมรับ transition เมื่อเห็นค่าใหม่เดิมติดกันครบ SCREEN_CONFIRM (กันกระพริบ dead↔in_game)
        if scr == self._scr_cand:
            self._scr_cand_n += 1
        else:
            self._scr_cand, self._scr_cand_n = scr, 1
        if self._scr_cand_n < SCREEN_CONFIRM:
            return
        self._scr_cand, self._scr_cand_n = None, 0
        prev, self._screen = self._screen, scr
        if scr == "dead" and prev != "dead":       # เพิ่งตาย
            now = time.monotonic()
            if self._last_death_ts is None or now - self._last_death_ts >= DEATH_COOLDOWN:
                self._deaths += 1                  # นับครั้งเดียวต่อการตายจริง (คูลดาวน์ 10s)
                self._last_death_ts = now
                self.publish(M.T_WORLD_EVENT, kind="death", deaths=self._deaths)
        elif scr == "in_game" and prev == "dead":  # ฟื้นแล้ว
            self.publish(M.T_WORLD_EVENT, kind="revived")

    def _on_task_status(self, d):
        """จับจังหวะ navigation จบงาน revive → ปักหลักใหม่ (ตำแหน่งหลังวาร์ปไม่ต่อเนื่องกับ dead-reckoning เดิม)"""
        if d.get("agent") != "navigation":
            return
        status = d.get("status")
        txt = "%s %s" % (d.get("task") or "", d.get("detail") or "")
        if status == "started":      # จำว่างานปัจจุบันคือ revive ไหม (detail ตอน started = ชื่องาน)
            self._nav_revive = "revive" in txt
            return
        if status == "done" and (self._nav_revive or "revive" in txt or "ฟื้น" in txt):
            self._nav_revive = False
            self._pos = [0.0, 0.0]   # รีเซ็ต dead-reckoning: จุดปัจจุบัน = บ้านใหม่
            self._home = [0.0, 0.0]
            self.publish(M.T_WORLD_EVENT, kind="reanchored")

    def _on_exec(self, d):
        cmd = d.get("cmd")
        if cmd == M.CMD_HOLD_MOVE and d.get("keys"):
            if not self._move_cmd:  # เริ่มสั่งเดิน — เริ่มนับเวลาจับ stuck ใหม่
                self._move_cmd = True
                self._move_progress_ts = time.monotonic()
        elif cmd in (M.CMD_HOLD_MOVE, M.CMD_STOP_MOVE, M.CMD_RELEASE_ALL):
            self._end_move_cmd()  # keys ว่าง / stop_move / release_all = หยุดสั่งเดิน

    def _end_move_cmd(self):
        self._move_cmd = False
        self._set_stuck(False)

    def _set_stuck(self, flag):
        if flag != self._stuck:  # transition เท่านั้นถึงประกาศ
            self._stuck = flag
            self.publish(M.T_WORLD_EVENT, kind="stuck" if flag else "unstuck")

    # ---------------- ทุก tick ----------------
    def on_tick(self):
        self._tick_session()
        self._tick_stuck()
        if not self._got_perc:
            return  # ยังไม่เคยเห็น perception — ยังไม่มีโลกให้ประกาศ
        now = time.time()
        if self._player is not None:  # ใช้ตำแหน่งตัวเราจริงจาก perception (fallback = กึ่งกลางภาพ)
            cx, cy = float(self._player[0]), float(self._player[1])
        else:
            cx, cy = self._size[0] / 2.0, self._size[1] / 2.0
        dist_home = math.hypot(self._pos[0] - self._home[0],
                               self._pos[1] - self._home[1])
        sh = self._last_shift
        moving = sh is not None and math.hypot(sh[0], sh[1]) > MOVE_EPS
        cluster = list(self._cluster) if self._cluster is not None else None
        sess = self.ctx.session_on.is_set()
        self.publish(
            M.T_WORLD_STATE,
            ts=now,
            perception_ts=self._perc_ts,
            screen=self._screen,
            hp=self._hp,
            mp=self._mp,
            pos=[self._pos[0], self._pos[1]],
            home=[self._home[0], self._home[1]],
            dist_home=dist_home,
            moving=moving,
            stuck=self._stuck,
            minimap_center=[cx, cy],
            monsters=[list(p) for p in self._dots],
            monster_count=len(self._dots),
            cluster=cluster,
            cluster_size=self._cluster_size,
            cluster_dir=([cluster[0] - cx, cluster[1] - cy] if cluster else None),
            boss=list(self._boss) if self._boss is not None else None,
            boss_dir=([self._boss[0] - cx, self._boss[1] - cy]
                      if self._boss is not None else None),
            respawn_xy=list(self._respawn_xy) if self._respawn_xy is not None else None,
            win_center=list(self._win_center) if self._win_center is not None else None,
            deaths=self._deaths,
            session_sec=(now - self._sess_start) if (sess and self._sess_start) else 0.0,
        )

    def _tick_session(self):
        on = self.ctx.session_on.is_set()
        if on and not self._sess_prev:  # session เพิ่งติด (รวมกรณีหลุดแล้วติดใหม่) — ตั้ง home ใหม่
            self._sess_start = time.time()
            self._home_pending = True
        self._sess_prev = on

    def _tick_stuck(self):
        # ถูกสั่งเดินแต่แผนที่ไม่เลื่อนเลยนานเกิน stuck_secs = ชนกำแพง/สิ่งกีดขวาง
        if not self._move_cmd:
            return
        if time.monotonic() - self._move_progress_ts > float(
                self.ctx.config.get("stuck_secs", 2.5)):
            self._set_stuck(True)
