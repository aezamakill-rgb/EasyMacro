"""PlanningAgent — สมองวางแผน: อ่าน world.state แล้วประกาศเป้าหมาย (plan.goal)

กติกา v0 (เรียงตามความสำคัญ — ดู docs/AGENT_ARCHITECTURE.md ข้อ 4):
  halt/ไม่มี session → IDLE · ไม่มี state/unknown → IDLE · dead → REVIVE
  hp*100 < flee_hp_pct → FLEE (ออกเมื่อฟื้น >= เกณฑ์+margin — hysteresis กันแกว่ง) · in_game → FARM
ประกาศเมื่อ goal เปลี่ยน + ยืนยันซ้ำทุก REAFFIRM_SEC (กัน agent ที่เพิ่งเกิด/พลาด event)
pure python — ไม่แตะไลบรารีเกม
"""
import json
import math
import os
import time

from . import messages as M
from .base import BaseAgent
from .config import APP_DIR

REAFFIRM_SEC = 3.0       # ยืนยัน goal เดิมซ้ำทุกกี่วินาที
FLEE_EXIT_MARGIN = 10.0  # ออกจาก FLEE เมื่อ hp ฟื้นถึงเกณฑ์+margin (%) — กัน FLEE↔FARM รัว
BOSS_FLEE_MAX = 8.0      # หนีบอสนานสุด (วิ) ถ้าสลัดไม่หลุด+เลือดดี = ยอมรับ กลับไปฟาร์ม


class PlanningAgent(BaseAgent):
    SUBSCRIPTIONS = (M.T_WORLD_STATE, M.T_PROG_STATE, M.T_SESSION, M.T_SAFETY_STOP)
    TICK = 0.5

    def __init__(self, ctx, name=None):
        super().__init__(ctx, name)
        self.state = None      # world.state ล่าสุด
        self._prog = None      # progression.state ล่าสุด (level/band/need_travel/capped)
        self.last_goal = None  # goal ที่ประกาศครั้งก่อน
        self.last_pub = 0.0    # monotonic ตอนประกาศครั้งล่าสุด
        self.roadmap = None    # โรดแมป band ต่อเลเวล (อนาคต)
        self._fleeing = False  # ธง hysteresis: กำลังอยู่ในโหมดหนี
        self._boss_fleeing = False   # กำลังหนีบอสอยู่ (จับเวลากันหนีค้าง)
        self._boss_flee_since = 0.0

    # ---- เริ่มงาน ----
    def on_start(self):
        # เผื่ออนาคต: อ่านโรดแมป band ถ้ามีไฟล์ — ตอนนี้แค่เก็บไว้เฉยๆ
        # TODO: ใช้คู่กับ OCR เลเวลภายหลัง (เลือกแมพ/จุดฟาร์มตาม band — ดู AUTOPLAY_FLOW.md)
        try:
            with open(os.path.join(APP_DIR, "agents_roadmap.json"), encoding="utf-8") as f:
                self.roadmap = json.load(f)
            self.log("โหลด agents_roadmap.json แล้ว")
        except FileNotFoundError:
            pass  # ไม่มีไฟล์ = ข้ามเงียบๆ
        except Exception:
            self.roadmap = None  # ไฟล์เสียก็ข้าม ไม่ให้ล้มทั้งตัว

    # ---- รับ event ----
    def on_event(self, ev):
        if ev.topic == M.T_WORLD_STATE:
            self.state = ev.data
        elif ev.topic == M.T_PROG_STATE:
            self._prog = ev.data
        # session/safety/prog เปลี่ยน หรือ state ใหม่ → ตัดสินใจทันที ไม่รอ tick
        self._evaluate()

    def on_tick(self):
        self._evaluate()

    # ---- ตัดสินใจ ----
    def _decide(self):
        """คืน (goal, reason, params) ตามกติกาเรียงความสำคัญ"""
        if self.ctx.halt.is_set():
            return M.GOAL_IDLE, "halt ติด", {}
        if not self.ctx.session_on.is_set():
            return M.GOAL_IDLE, "session ปิด", {}
        st = self.state
        if not st:
            return M.GOAL_IDLE, "ไม่มี state", {}
        screen = st.get("screen")
        if screen == "unknown":
            return M.GOAL_IDLE, "screen unknown", {}
        if screen == "dead":
            return M.GOAL_REVIVE, "screen dead", {}
        hp = st.get("hp")
        flee = float(self.ctx.config.get("flee_hp_pct", 20.0))
        # hysteresis: เข้า FLEE เมื่อ hp ต่ำกว่าเกณฑ์ ออกต่อเมื่อฟื้นถึงเกณฑ์+margin (กันแกว่งรัว)
        if flee <= 0:
            self._fleeing = False  # flee_hp_pct == 0 = ปิดระบบหนี
        elif hp is not None:
            if hp * 100 < flee:
                self._fleeing = True
            elif hp * 100 >= flee + FLEE_EXIT_MARGIN:
                self._fleeing = False
            # ช่วงกลาง (เกณฑ์..เกณฑ์+margin): คงสถานะเดิม
        if self._fleeing:
            hp_txt = f"{hp * 100:.0f}%" if hp is not None else "ไม่ทราบ"
            return M.GOAL_FLEE, f"hp {hp_txt} (หนีที่ <{flee:.0f}% ออกที่ >={flee + FLEE_EXIT_MARGIN:.0f}%)", {}
        # หนีบอสแบบมีจังหวะ: ถอยห่างแป๊บนึง ถ้าสลัดไม่หลุด (บอสอยู่กับที่/เดินตาม) และเลือดยังดี
        # -> ยอมรับบอสนี้ กลับไปฟาร์มต่อ (กันหนีค้างตลอดจนฟาร์มไม่ได้ — เลือดต่ำจริงมี hp-flee รับ)
        if self.ctx.config.get("avoid_boss", True):
            bd = st.get("boss_dir")
            near = bd is not None and math.hypot(bd[0], bd[1]) < float(
                self.ctx.config.get("boss_avoid_r", 120.0))
            if near:
                now = time.monotonic()
                if not self._boss_fleeing:
                    self._boss_fleeing = True
                    self._boss_flee_since = now
                if now - self._boss_flee_since < BOSS_FLEE_MAX:
                    bdist = math.hypot(bd[0], bd[1])
                    return M.GOAL_FLEE, f"เจอบอสใกล้ ({bdist:.0f}px) — ถอยห่าง", {"boss": True}
                # ถอยครบเวลาแล้วยังเจอบอส = ยอมรับ กลับไปฟาร์ม (fall through)
            else:
                self._boss_fleeing = False
        # ปั้นตัวละคร (Progression): ต้องเดินทาง = TRAVEL ก่อน, ตัน = พักบอท (หลัง flee, ก่อน FARM)
        # ลำดับสำคัญ: เช็ค need_travel ก่อน capped — ไม่งั้น band สุดท้ายที่ต้องวาร์ป (แต่เลเวลถึง cap
        # แล้ว capped=True) จะโดน IDLE ดักไว้ตั้งแต่ยังไม่ได้เดินทางไปแมพ band นั้นเลย
        prog = self._prog
        if prog:
            if prog.get("need_travel") and screen == "in_game":
                band = prog.get("band") or {}
                return M.GOAL_TRAVEL, "เดินทางไปแมพ band", {"macro": band.get("warp_macro")}
            if prog.get("capped"):
                # Progression ประกาศ event capped เองแล้ว — Planning แค่พักบอท ไม่ต้องแจ้งซ้ำ
                return M.GOAL_IDLE, "ตันแล้ว 🎉 (Lv.cap)", {}
        if screen == "in_game":
            cfg = self.ctx.config
            params = {"leash_on": bool(cfg.get("leash_on", True)),
                      "leash_r": float(cfg.get("leash_r", 70.0))}
            return M.GOAL_FARM, f"in_game มอน {st.get('monster_count', 0)}", params
        return M.GOAL_IDLE, f"screen ไม่รู้จัก: {screen}", {}

    def _evaluate(self):
        goal, reason, params = self._decide()
        now = time.monotonic()
        # ประกาศเมื่อเปลี่ยน + reaffirm ซ้ำทุก REAFFIRM_SEC
        if goal != self.last_goal or now - self.last_pub >= REAFFIRM_SEC:
            self.publish(M.T_PLAN_GOAL, goal=goal, reason=reason, params=params)
            self.last_goal = goal
            self.last_pub = now
