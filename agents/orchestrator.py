"""AgentSystem — ประกอบร่างระบบ agent ทั้งหมด: สร้าง/start/stop ตามลำดับ + โหมด selftest

โหมด: "selftest" (FakePerception + dry) | "shadow" (Perception จริง + dry) | "live" (จริง + จริง)
perception/testing ถูก import แบบ lazy — selftest ต้องรันได้บนเครื่องที่ไม่มีเกม/ไม่มีจอ
"""
import json
import os
import sys
import tempfile
import threading
import time

# ให้ import agents.* ได้เสมอ ไม่ว่ารันจากไหน
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from agents import messages as M
from agents.base import Context
from agents.combat import CombatAgent
from agents.config import load_config
from agents.economy import EconomyAgent
from agents.execution import ExecutionAgent
from agents.learning import LearningAgent
from agents.navigation import NavigationAgent
from agents.planning import PlanningAgent
from agents.safety import SafetyAgent
from agents.tasking import TaskAgent
from agents.world_model import WorldModelAgent
# PerceptionAgent / FakePerceptionAgent import ใน start() เท่านั้น (lazy)

# กลุ่มปั้นตัวละคร (เฟสใหม่) — อาจยังไม่พร้อมตอน integration แรก
# import แบบ try เพื่อไม่ให้ import orchestrator พังถ้าโมดูลยังไม่มี
try:
    from agents.progression import ProgressionAgent
except Exception:
    ProgressionAgent = None
try:
    from agents.maintenance import MaintenanceAgent
except Exception:
    MaintenanceAgent = None


class AgentSystem:
    """สร้าง Context + agent ทุกตัว แล้วคุมวงจร start/stop ทั้งระบบ"""

    def __init__(self, mode="shadow", config=None, scenario="farm"):
        self.mode = mode
        self.scenario = scenario
        cfg = dict(config) if config else load_config()
        if mode == "selftest":
            # selftest ต้อง hermetic: บังคับค่าคุมเอง ไม่พึ่ง config.json ของผู้ใช้
            # (เช่น reach_px ผู้ใช้ตั้ง 100 จะทำให้ nav ไม่เดิน เพราะมอนจำลองห่าง ~42px)
            tmp_dir = tempfile.mkdtemp(prefix="easymacro_selftest_")  # โฟลเดอร์ชั่วคราวเฉพาะเทส
            cfg.update({
                "no_panic_listener": True,  # เทสห้ามตั้ง global hotkey
                "reach_px": 12, "engage_range": 45, "leash_on": False,
                "attack_keys": ["1"], "aoe_keys": [], "attack_gap": 0.3,
                "heal": [], "flee_hp_pct": 20.0, "stuck_secs": 2.5,
                "perception_stale_sec": 6.0, "exec_rate_limit": 15.0,
                "deaths_stop": 3, "deaths_window_sec": 600,  # ข้อ 5: ตาย 3 ครั้งในหน้าต่างกว้างพอ
                "notify_url": "",  # เทสห้ามยิง Discord จริง
                "log_dir": tmp_dir,  # ไม่เขียน log ลงโฟลเดอร์จริงของเครื่อง
                "warp_macro_file": os.path.join(tmp_dir, "warp_macro.json"),  # ไม่มีไฟล์จริง — คงที่ทุกเครื่อง
                # เฟสปั้นตัวละคร — hermetic: ไม่พึ่ง OCR/roadmap จริง, ปิดงานดูแล
                "manual_level": None, "maint_on": False,
                "roadmap_file": os.path.join(tmp_dir, "roadmap.json"),
            })
            # เขียนโรดแมปว่าง '[]' ลงไฟล์ temp ก่อนสร้าง Context — ให้ load_roadmap
            # คืนค่าคุมได้จากไฟล์จริง (ไม่ให้ ProgressionAgent ไปอ่านโรดแมปจริง
            # ของเครื่องผ่าน default_roadmap ซึ่งทำให้ selftest ไม่ hermetic)
            with open(cfg["roadmap_file"], "w", encoding="utf-8") as f:
                json.dump([], f)
        self.ctx = Context(config=cfg, dry_run=(mode != "live"),
                           log_dir=cfg.get("log_dir"))
        self.agents = []
        self.started_ts = None

    # ---------------- วงจรชีวิต ----------------
    def start(self):
        """สร้าง+start ตามลำดับ (ปลายทางก่อน ต้นทางทีหลัง — ผู้ผลิตมาสุดท้าย)"""
        ctx = self.ctx
        ctx.halt.clear()  # restart ใน process เดิม: ล้างธงหยุดเก่า ไม่งั้นระบบเกิดใหม่เป็น zombie
        self.agents = [LearningAgent(ctx), SafetyAgent(ctx), ExecutionAgent(ctx),
                       EconomyAgent(ctx), CombatAgent(ctx), NavigationAgent(ctx),
                       TaskAgent(ctx), PlanningAgent(ctx)]
        # กลุ่มปั้นตัวละคร — วางหลัง Planning ก่อน WorldModel (เพิ่มถ้าโมดูลพร้อม)
        if ProgressionAgent is not None:
            self.agents.append(ProgressionAgent(ctx))
        if MaintenanceAgent is not None:
            self.agents.append(MaintenanceAgent(ctx))
        self.agents.append(WorldModelAgent(ctx))
        if self.mode == "selftest":
            from agents.testing import FakePerceptionAgent  # lazy — ใช้เฉพาะเทส
            self.agents.append(FakePerceptionAgent(ctx, scenario=self.scenario))
        else:
            from agents.perception import PerceptionAgent   # lazy — ต้องมีจอ/เกมจริง
            self.agents.append(PerceptionAgent(ctx))
        for a in self.agents:
            a.start()
        ctx.session_on.set()
        ctx.bus.publish(M.T_SESSION, {"action": "start"}, source="AgentSystem")
        self.started_ts = time.time()
        return self

    def stop(self):
        """หยุดทั้งระบบย้อนลำดับ — คืน bus.stats() ไว้สรุป"""
        ctx = self.ctx
        ctx.bus.publish(M.T_SESSION, {"action": "stop"}, source="AgentSystem")
        ctx.session_on.clear()
        time.sleep(0.6)  # ให้ execution ได้ปล่อยปุ่มค้างก่อนปิดเธรด
        for a in reversed(self.agents):
            try:
                a.stop()
            except Exception:
                pass
        for a in reversed(self.agents):
            try:
                a.join(timeout=2)
            except Exception:
                pass
        return ctx.bus.stats()

    def status(self):
        """สรุปสถานะระบบเป็น dict เดียว"""
        return {
            "mode": self.mode,
            "dry_run": self.ctx.dry_run,
            "halt": self.ctx.halt.is_set(),
            "session_on": self.ctx.session_on.is_set(),
            "uptime_sec": round(time.time() - self.started_ts, 1) if self.started_ts else 0.0,
            "agents": {a.name: a.is_alive() for a in self.agents},
            "bus": self.ctx.bus.stats(),
        }

    # ---------------- selftest ----------------
    def run_selftest(self, scenario="farm_then_death"):
        """รัน selftest เต็มวงจรแล้วตรวจ 5 ข้อตาม docs ข้อ 7 — คืน (passed, report)"""
        self.scenario = scenario
        ctx = self.ctx
        events = []                    # เก็บทุก event บนบัสไว้ตรวจ
        ev_lock = threading.Lock()
        sub = ctx.bus.subscribe("*", maxsize=10000)  # สมัครก่อน start — ไม่พลาดสักอัน
        stop_col = threading.Event()

        def _collect():  # เธรดเบาๆ ดูดจากคิว sub ลง list
            while not stop_col.is_set():
                ev = sub.get(timeout=0.1)
                if ev is not None:
                    with ev_lock:
                        events.append(ev)

        col = threading.Thread(target=_collect, daemon=True, name="SelftestCollector")
        col.start()

        def _seen(pred):
            with ev_lock:
                return any(pred(e) for e in events)

        def _wait_until(pred, deadline, stop_on_halt=True):
            """รอจนเห็น event ที่ตรง pred หรือหมดเวลา — เช็ค halt เสมอ"""
            while time.monotonic() < deadline:
                if _seen(pred):
                    return True
                if stop_on_halt and ctx.halt.is_set():
                    break  # halt ก่อนเวลา = มีอะไรผิด เลิกรอ
                time.sleep(0.1)
            return _seen(pred)

        # ---- predicate ของแต่ละข้อ ----
        def p_world(e):
            return e.topic == M.T_WORLD_STATE

        def p_goal_farm(e):
            return e.topic == M.T_PLAN_GOAL and e.data.get("goal") == M.GOAL_FARM

        def p_hold(e):
            return e.topic == M.T_EXEC_APPLIED and e.data.get("cmd") == M.CMD_HOLD_MOVE

        def p_tap(e):
            return e.topic == M.T_EXEC_APPLIED and e.data.get("cmd") == M.CMD_TAP

        def p_goal_revive(e):
            return e.topic == M.T_PLAN_GOAL and e.data.get("goal") == M.GOAL_REVIVE

        def p_click(e):
            return e.topic == M.T_EXEC_APPLIED and e.data.get("cmd") == M.CMD_CLICK

        report = []
        ok_all = True

        def _check(label, ok):
            nonlocal ok_all
            report.append(("✅ " if ok else "❌ ") + label)
            ok_all = ok_all and ok

        self.start()
        try:
            t0 = time.monotonic()
            d_farm = t0 + 8.0    # ช่วงฟาร์ม (ฉากตายเริ่มวินาทีที่ 4)
            d_death = t0 + 15.0  # รวมทั้งเทสไม่เกิน 15s
            _check("1) world.state ไหลจาก WorldModel", _wait_until(p_world, d_farm))
            _check("2) Planning ประกาศ goal FARM", _wait_until(p_goal_farm, d_farm))
            _check("3) exec.applied hold_move + tap",
                   _wait_until(p_hold, d_farm) and _wait_until(p_tap, d_farm))
            _check("4) ฉากตาย -> goal REVIVE + exec.applied click",
                   _wait_until(p_goal_revive, d_death) and _wait_until(p_click, d_death))
            # ---- ข้อ 5: inject เหตุจริง — ตาย 3 ครั้งติด แล้วรอ SafetyAgent สั่งหยุด "เอง" ----
            last = None
            for _ in range(3):   # deaths_stop=3 ใน hermetic config (window 600s กว้างพอ)
                last = ctx.bus.publish(M.T_WORLD_EVENT, {"kind": "death"},
                                       source="Selftest")
            mark_seq = last.seq  # นับเฉพาะ event ที่เกิด "หลัง" inject เท่านั้น

            def p_safety_stop(e):
                return e.topic == M.T_SAFETY_STOP and e.source == "SafetyAgent"

            def p_released_after(e):
                return e.topic == M.T_EXEC_RELEASED and e.seq > mark_seq

            d_stop = time.monotonic() + 3.0
            ok_stop = _wait_until(p_safety_stop, d_stop, stop_on_halt=False)
            ok_rel = _wait_until(p_released_after, d_stop, stop_on_halt=False)
            _check("5) ตาย 3 ครั้ง -> SafetyAgent สั่ง stop เอง + halt ติด + released_all",
                   ok_stop and ok_rel and ctx.halt.is_set())
        finally:
            self.stop()
            stop_col.set()
            col.join(timeout=1)
            ctx.bus.unsubscribe(sub)
        return ok_all, report
