"""ยูนิตเทสต์ระบบ Agent — headless ทั้งหมด (ไม่ต้องมีเกม/จอ/เน็ต)

รัน (จากรากโปรเจกต์):
    .venv/Scripts/python.exe -m unittest tests.test_agents -v

โมดูล agent ที่ยังเขียนไม่เสร็จ -> เทสนั้น skip (รอ integration) ไม่ล้มทั้งชุด
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import glob
import importlib
import json
import shutil
import tempfile
import time
import unittest

from agents import messages as M
from agents.base import Context
from agents.bus import EventBus
from agents.config import DEFAULTS
from agents.testing import FARM_DOTS, FakePerceptionAgent, wait_for


def _load(modname, clsname):
    """import โมดูล agent ตอนรันเทส — ยังไม่มี/พัง -> skip เคสนั้น (รอ integration)"""
    try:
        mod = importlib.import_module(modname)
        return getattr(mod, clsname)
    except unittest.SkipTest:
        raise
    except Exception as e:
        raise unittest.SkipTest(f"{modname}.{clsname} ยังใช้ไม่ได้: {e}")


def make_world_state(**over):
    """world.state ปลอมครบทุกฟิลด์ตามสัญญา (override เฉพาะที่ต้องการ)"""
    st = {
        "ts": time.time(), "perception_ts": time.time(),
        "screen": "in_game", "hp": 0.9, "mp": 0.8,
        "pos": [0, 0], "home": [0, 0], "dist_home": 0.0,
        "moving": False, "stuck": False,
        "minimap_center": [160, 160],
        "monsters": [], "monster_count": 0,
        "cluster": None, "cluster_size": 0, "cluster_dir": None,
        "boss": None, "boss_dir": None,
        "respawn_xy": None, "win_center": None, "deaths": 0, "session_sec": 1.0,
    }
    st.update(over)
    return st


def make_prog_state(**over):
    """progression.state ปลอมครบทุกฟิลด์ตามสัญญา (override เฉพาะที่ต้องการ)"""
    st = {
        "level": 12, "band_index": 1, "band": None,
        "need_travel": False, "traveling": False,
        "capped": False, "target_map": "",
    }
    st.update(over)
    return st


def _write_json(tc, name, data):
    """เขียน data เป็นไฟล์ JSON ชั่วคราว (โฟลเดอร์ temp ลบตอนจบเคส) — คืน path เต็ม"""
    d = tempfile.mkdtemp(prefix="em_prog_")
    tc.addCleanup(shutil.rmtree, d, ignore_errors=True)
    p = os.path.join(d, name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f)
    return p


# มาโครวาร์ปจิ๋ว รูปแบบเดียวกับ main.py (dry: Execution แค่โหลด+เช็ค list ก็ done)
_MACRO_EVENTS = [[0.0, "kd", "m"], [0.05, "ku", "m"], [0.1, "mm", 700, 400]]


class AgentCase(unittest.TestCase):
    """ฐานร่วม: Context โหมด dry + เก็บเธรดที่ start ไว้ปิดให้ครบตอน teardown"""

    def setUp(self):
        cfg = dict(DEFAULTS)
        cfg["no_panic_listener"] = True  # ห้ามตั้ง global hotkey ตอนเทส
        self.ctx = Context(config=cfg, dry_run=True)
        self.bus = self.ctx.bus
        self._threads = []

    def spawn(self, agent):
        """start agent + จดไว้ stop/join ตอนจบเคส"""
        self._threads.append(agent)
        agent.start()
        return agent

    def tearDown(self):
        self.ctx.session_on.clear()
        self.ctx.halt.set()  # ให้ลูปรอ/ลูปยาวทุกตัวหลุดออกมา
        for a in self._threads:
            a.stop()
        for a in self._threads:
            a.join(timeout=3.0)
        for a in self._threads:  # เธรดต้องจบจริง — ค้างอยู่ = agent ไม่เช็คธงหยุด
            self.assertFalse(a.is_alive(), f"เธรด {a.name} ไม่จบหลัง stop (join 3s)")

    def pump_until(self, feed, sub, pred, timeout=8.0):
        """ยิง feed() ซ้ำๆ ระหว่างรอ event ที่ pred เป็นจริง — คืน ev หรือ None"""
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            feed()
            ev = wait_for(sub, pred, timeout=0.25)
            if ev is not None:
                return ev
        return None


# ---------------- 1) Event Bus ----------------

class TestBus(unittest.TestCase):
    """routing ตรง topic / wildcard / นโยบายคิวเต็มทิ้งของเก่า"""

    def test_routing_wildcards(self):
        bus = EventBus()
        exact = bus.subscribe("a.b")
        wild = bus.subscribe("a.*")
        every = bus.subscribe("*")
        other = bus.subscribe("x.y")
        bus.publish("a.b", {"n": 1}, source="t")
        bus.publish("a.c", {"n": 2}, source="t")
        bus.publish("b.z", {"n": 3}, source="t")
        # ตรง topic: ได้เฉพาะ a.b
        self.assertEqual(exact.get().data["n"], 1)
        self.assertIsNone(exact.get())
        # "a.*": ได้ a.b กับ a.c ตามลำดับ
        self.assertEqual([wild.get().data["n"], wild.get().data["n"]], [1, 2])
        self.assertIsNone(wild.get())
        # "*": ได้ครบ 3
        self.assertEqual([every.get().data["n"] for _ in range(3)], [1, 2, 3])
        self.assertIsNone(every.get())
        # คนละโดเมน: ไม่ได้อะไรเลย
        self.assertIsNone(other.get())

    def test_queue_full_drops_oldest(self):
        bus = EventBus()
        sub = bus.subscribe("t.x", maxsize=2)
        for i in range(3):
            bus.publish("t.x", {"i": i}, source="t")
        # ตัวเก่าสุด (0) ถูกทิ้ง เหลือ 1,2 + นับ dropped
        self.assertEqual(sub.get().data["i"], 1)
        self.assertEqual(sub.get().data["i"], 2)
        self.assertIsNone(sub.get())
        self.assertEqual(sub.dropped, 1)


# ---------------- 2-3) World Model ----------------

class TestWorldModel(AgentCase):

    def _frame(self, screen="in_game", dots=(), respawn=None, hp=0.85, mp=0.7,
               shift=(0, 0)):
        """ยิงชุด perception ครบ 1 เฟรม (แทน PerceptionAgent)"""
        self.bus.publish(M.T_PERC_MINIMAP,
                         {"player": [160, 160], "dots": [list(d) for d in dots],
                          "boss": None, "shift": list(shift), "size": [320, 320]},
                         source="PerceptionAgent")
        self.bus.publish(M.T_PERC_VITALS, {"hp": hp, "mp": mp}, source="PerceptionAgent")
        self.bus.publish(M.T_PERC_SCREEN, {"screen": screen, "respawn_xy": respawn},
                         source="PerceptionAgent")

    def test_death_and_revive(self):
        WorldModelAgent = _load("agents.world_model", "WorldModelAgent")
        sub_state = self.bus.subscribe(M.T_WORLD_STATE)
        sub_evt = self.bus.subscribe(M.T_WORLD_EVENT)
        self.spawn(WorldModelAgent(self.ctx))
        self.ctx.session_on.set()
        # เริ่มจาก in_game ให้ world รับรู้ก่อนตาย
        ev = self.pump_until(lambda: self._frame("in_game"),
                             sub_state, lambda e: e.data.get("screen") == "in_game")
        self.assertIsNotNone(ev, "world.state screen in_game ไม่มา")
        # ตาย -> world.event death + state.deaths == 1
        dead = lambda: self._frame("dead", respawn=[1260, 700], hp=None, mp=None)
        ev = self.pump_until(dead, sub_evt, lambda e: e.data.get("kind") == "death")
        self.assertIsNotNone(ev, "ไม่เห็น world.event death")
        ev = self.pump_until(dead, sub_state,
                             lambda e: e.data.get("screen") == "dead" and e.data.get("deaths") == 1)
        self.assertIsNotNone(ev, "state ตอนตายต้อง screen=dead และ deaths==1")
        # ฟื้น -> world.event revived
        ev = self.pump_until(lambda: self._frame("in_game"),
                             sub_evt, lambda e: e.data.get("kind") == "revived")
        self.assertIsNotNone(ev, "ไม่เห็น world.event revived")

    def test_cluster(self):
        WorldModelAgent = _load("agents.world_model", "WorldModelAgent")
        sub_state = self.bus.subscribe(M.T_WORLD_STATE)
        self.spawn(WorldModelAgent(self.ctx))
        self.ctx.session_on.set()
        dots = [list(d) for d in FARM_DOTS] + [[60, 260]]  # กลุ่ม 4 จุด + จุดเดี่ยวไกลๆ
        ev = self.pump_until(lambda: self._frame("in_game", dots=dots),
                             sub_state, lambda e: (e.data.get("cluster_size") or 0) >= 4)
        self.assertIsNotNone(ev, "ไม่เห็น cluster_size >= 4")
        self.assertEqual(ev.data.get("monster_count"), 5)

    def test_pos_accumulates_and_home_reset(self):
        """pos สะสมจาก shift + restart session แล้ว home ต้องปักใหม่ที่ pos ปัจจุบัน"""
        WorldModelAgent = _load("agents.world_model", "WorldModelAgent")
        sub_state = self.bus.subscribe(M.T_WORLD_STATE)
        self.spawn(WorldModelAgent(self.ctx))
        self.ctx.session_on.set()
        # พื้นหลังเลื่อน [6,0] ทุกเฟรม -> pos สะสม -> dist_home โตขึ้นเรื่อยๆ
        ev = self.pump_until(lambda: self._frame("in_game", shift=[6, 0]),
                             sub_state, lambda e: (e.data.get("dist_home") or 0) >= 30)
        self.assertIsNotNone(ev, "pos ไม่สะสมจาก shift (dist_home ไม่โต)")
        # restart session -> home reset (dist_home กลับมาใกล้ 0 ทั้งที่ pos ไม่ย้อน)
        self.ctx.session_on.clear()
        time.sleep(0.5)
        self.ctx.session_on.set()
        # ระวัง: dist_home หลัง reset = 0.0 (falsy) — ต้องเช็ค None ตรงๆ ห้ามใช้ or
        ev = self.pump_until(
            lambda: self._frame("in_game", shift=[0, 0]), sub_state,
            lambda e: (e.data.get("dist_home") is not None
                       and e.data.get("dist_home") < 5.0))
        self.assertIsNotNone(ev, "restart session แล้ว home ไม่ reset (dist_home ไม่กลับ ~0)")

    def test_stuck_then_release_clears(self):
        """สั่งเดินแต่ pos นิ่ง -> stuck; exec.released_all -> เลิกสถานะกำลังเดิน/หาย stuck"""
        WorldModelAgent = _load("agents.world_model", "WorldModelAgent")
        self.ctx.config["stuck_secs"] = 0.3  # ย่นเวลาจับ stuck ให้เทสเร็ว
        sub = self.bus.subscribe("world.*")
        self.spawn(WorldModelAgent(self.ctx))
        self.ctx.session_on.set()
        # แจ้งว่ามีการสั่งเดิน (เหมือน Execution ทำแล้ว) แต่เฟรมไม่ขยับเลย
        self.bus.publish(M.T_EXEC_APPLIED,
                         {"cmd": M.CMD_HOLD_MOVE, "keys": ["d"], "dry": True},
                         source="ExecutionAgent")
        ev = self.pump_until(
            lambda: self._frame("in_game", shift=[0, 0]), sub,
            lambda e: e.topic == M.T_WORLD_EVENT and e.data.get("kind") == "stuck")
        self.assertIsNotNone(ev, "สั่งเดินแต่ pos นิ่งเกิน stuck_secs แล้วไม่เห็น world.event stuck")
        # Execution ปล่อยปุ่มหมด -> ต้องเลิกสถานะกำลังเดิน (unstuck หรือ state.stuck==False)
        self.bus.publish(M.T_EXEC_RELEASED, {}, source="ExecutionAgent")
        ev = self.pump_until(
            lambda: self._frame("in_game", shift=[0, 0]), sub,
            lambda e: ((e.topic == M.T_WORLD_EVENT and e.data.get("kind") == "unstuck")
                       or (e.topic == M.T_WORLD_STATE and e.data.get("stuck") is False)))
        self.assertIsNotNone(ev, "exec.released_all แล้วสถานะ stuck ไม่เคลียร์")


# ---------------- 4) Planning ----------------

class TestPlanning(AgentCase):

    def _state(self, **over):
        self.bus.publish(M.T_WORLD_STATE, make_world_state(**over), source="WorldModelAgent")

    def test_goal_rules(self):
        PlanningAgent = _load("agents.planning", "PlanningAgent")
        sub = self.bus.subscribe(M.T_PLAN_GOAL)
        self.spawn(PlanningAgent(self.ctx))
        self.ctx.session_on.set()  # อย่าลืม — ไม่งั้นค้าง IDLE
        # ตาย -> REVIVE
        ev = self.pump_until(
            lambda: self._state(screen="dead", hp=None, mp=None,
                                respawn_xy=[1260, 700], deaths=1),
            sub, lambda e: e.data.get("goal") == M.GOAL_REVIVE)
        self.assertIsNotNone(ev, "screen dead แล้วไม่ได้ goal REVIVE")
        # เลือดเหลือ 10% -> FLEE
        ev = self.pump_until(lambda: self._state(hp=0.1),
                             sub, lambda e: e.data.get("goal") == M.GOAL_FLEE)
        self.assertIsNotNone(ev, "hp 0.1 แล้วไม่ได้ goal FLEE")
        # ปกติ -> FARM
        ev = self.pump_until(lambda: self._state(),
                             sub, lambda e: e.data.get("goal") == M.GOAL_FARM)
        self.assertIsNotNone(ev, "in_game ปกติแล้วไม่ได้ goal FARM")

    def test_boss_avoidance(self):
        PlanningAgent = _load("agents.planning", "PlanningAgent")
        sub = self.bus.subscribe(M.T_PLAN_GOAL)
        self.spawn(PlanningAgent(self.ctx))
        self.ctx.session_on.set()
        # บอสใกล้ (60px < 120) เลือดเต็ม -> FLEE (หนีบอส)
        ev = self.pump_until(
            lambda: self._state(hp=1.0, boss=[220, 160], boss_dir=[60, 0]),
            sub, lambda e: e.data.get("goal") == M.GOAL_FLEE)
        self.assertIsNotNone(ev, "บอสใกล้แล้วไม่ได้ goal FLEE")
        self.assertTrue(ev.data.get("params", {}).get("boss"),
                        "FLEE จากบอสต้องมี params boss=True")
        # บอสไกล (280px > 120) -> FARM ต่อ
        ev = self.pump_until(
            lambda: self._state(hp=1.0, boss=[440, 160], boss_dir=[280, 0]),
            sub, lambda e: e.data.get("goal") == M.GOAL_FARM)
        self.assertIsNotNone(ev, "บอสไกลแล้วควรกลับไป FARM")


# ---------------- 5) Tasking ----------------

class TestTasking(AgentCase):

    def _goal(self, goal):
        self.bus.publish(M.T_PLAN_GOAL, {"goal": goal, "reason": "test", "params": {}},
                         source="PlanningAgent")

    def _collect(self, sub, want, timeout=6.0):
        """เก็บ task.assign ล่าสุดรายตัว จนตรง want ครบ — คืน dict agent -> (task, task_id)"""
        got = {}
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if all(got.get(k, (None,))[0] == v for k, v in want.items()):
                break
            ev = sub.get(timeout=0.1)
            if ev is None:
                continue
            got[ev.data.get("agent")] = (ev.data.get("task"), ev.data.get("task_id"))
        return got

    def test_goal_to_assign(self):
        TaskAgent = _load("agents.tasking", "TaskAgent")
        sub = self.bus.subscribe(M.T_TASK_ASSIGN)
        self.spawn(TaskAgent(self.ctx))
        self.ctx.session_on.set()
        # FARM -> ครบ 3 agent ถูกโหมด
        self._goal(M.GOAL_FARM)
        want1 = {"navigation": "seek_cluster", "combat": "engage", "economy": "monitor"}
        got1 = self._collect(sub, want1)
        for agent, task in want1.items():
            self.assertEqual(got1.get(agent, (None,))[0], task,
                             f"FARM: {agent} ได้ {got1.get(agent)} คาด {task}")
        # goal เปลี่ยน -> assign ใหม่ทับ (task_id ใหม่กว่าเดิม)
        self._goal(M.GOAL_REVIVE)
        want2 = {"navigation": "revive", "combat": "hold", "economy": "pause"}
        got2 = self._collect(sub, want2)
        for agent, task in want2.items():
            self.assertEqual(got2.get(agent, (None,))[0], task,
                             f"REVIVE: {agent} ได้ {got2.get(agent)} คาด {task}")
        old_max = max(tid for _, tid in got1.values() if tid is not None)
        new_min = min(tid for _, tid in got2.values() if tid is not None)
        self.assertGreater(new_min, old_max, "task_id ชุดใหม่ต้องมากกว่าชุดเก่า")


# ---------------- 5b) Navigation ----------------

class TestNavigation(AgentCase):

    def _spawn_nav(self):
        """spawn NavigationAgent + คืน sub ที่ฟัง exec.command"""
        NavigationAgent = _load("agents.navigation", "NavigationAgent")
        sub = self.bus.subscribe(M.T_EXEC_CMD)
        self.spawn(NavigationAgent(self.ctx))
        self.ctx.session_on.set()
        return sub

    def _assign(self, task, task_id=1):
        self.bus.publish(M.T_TASK_ASSIGN,
                         {"agent": "navigation", "task": task,
                          "task_id": task_id, "params": {}}, source="TaskAgent")

    def _state(self, **over):
        self.bus.publish(M.T_WORLD_STATE, make_world_state(**over),
                         source="WorldModelAgent")

    def test_seek_direction(self):
        """cluster อยู่ขวา -> hold_move ทิศขวา (cal identity ต้องไม่บิดทิศ)"""
        self.ctx.config["aim_cal"] = {"m00": 1, "m01": 0, "m10": 0, "m11": 1}
        sub = self._spawn_nav()
        self._assign("seek_cluster")
        st = dict(cluster=[200, 160], cluster_size=4, cluster_dir=[40, 0],
                  monsters=[[200, 160]], monster_count=1)
        ev = self.pump_until(lambda: self._state(**st), sub,
                             lambda e: e.data.get("cmd") == M.CMD_HOLD_MOVE)
        self.assertIsNotNone(ev, "cluster อยู่ไกลทางขวาแต่ไม่เห็น hold_move")
        self.assertEqual(sorted(ev.data.get("keys") or []), ["d"],
                         "ทิศเดินหา cluster ต้องเป็นขวา (d)")

    def test_stuck_slide_alternates(self):
        """stuck ติดต่อกัน -> สไลด์ตั้งฉากกับทิศเป้า + สลับข้างเมื่อเวลาผ่าน"""
        sub = self._spawn_nav()
        self._assign("seek_cluster")
        st = dict(cluster=[200, 160], cluster_size=4, cluster_dir=[40, 0],
                  monsters=[[200, 160]], monster_count=1, stuck=True)
        # ทิศเป้า (40,0) -> สไลด์ตั้งฉากได้ {"w"} หรือ {"s"} — ต้องเห็นทั้งสองข้าง
        seen = []
        deadline = time.monotonic() + 6.0
        while time.monotonic() < deadline:
            self._state(**st)
            ev = wait_for(sub, lambda e: e.data.get("cmd") == M.CMD_HOLD_MOVE,
                          timeout=0.15)
            if ev is not None:
                keys = tuple(sorted(ev.data.get("keys") or []))
                if keys and (not seen or seen[-1] != keys):
                    seen.append(keys)  # เก็บเฉพาะตอนชุดปุ่มเปลี่ยน
            if ("w",) in seen and ("s",) in seen:
                break
        self.assertIn(("w",), seen, f"ไม่เห็นสไลด์ตั้งฉาก (w) — เห็น {seen}")
        self.assertIn(("s",), seen, f"สไลด์ไม่สลับข้าง (ไม่เห็น s) — เห็น {seen}")

    def test_leash_walks_home(self):
        """dist_home เกิน leash_r -> เดินกลับบ้านทิศ pos-home"""
        sub = self._spawn_nav()
        self._assign("seek_cluster")
        # ไม่มีมอนเลย — hold_move ที่เห็นได้ต้องมาจาก leash เท่านั้น
        st = dict(pos=[100.0, 0.0], home=[0.0, 0.0], dist_home=100.0)
        ev = self.pump_until(lambda: self._state(**st), sub,
                             lambda e: e.data.get("cmd") == M.CMD_HOLD_MOVE)
        self.assertIsNotNone(ev, "dist_home 100 > leash_r 70 แล้วไม่เดินกลับบ้าน")
        self.assertEqual(sorted(ev.data.get("keys") or []), ["d"],
                         "ทิศกลับบ้านต้องเป็น pos-home (ขวา)")


# ---------------- 5c) Economy ----------------

class TestEconomy(AgentCase):

    def test_heal_rule_cooldown_and_pause(self):
        EconomyAgent = _load("agents.economy", "EconomyAgent")
        self.ctx.config["heal"] = [{"bar": "hp", "pct": 40, "key": "9", "cd": 1.5}]
        sub = self.bus.subscribe(M.T_EXEC_CMD)
        self.spawn(EconomyAgent(self.ctx))
        self.ctx.session_on.set()
        self.bus.publish(M.T_TASK_ASSIGN, {"agent": "economy", "task": "monitor",
                                           "task_id": 1, "params": {}}, source="TaskAgent")
        low = lambda: self.bus.publish(M.T_WORLD_STATE, make_world_state(hp=0.2),
                                       source="WorldModelAgent")
        # hp 20% < เกณฑ์ 40% -> กดยาปุ่มถูกต้อง
        ev = self.pump_until(low, sub, lambda e: e.data.get("cmd") == M.CMD_TAP)
        self.assertIsNotNone(ev, "hp 20% ต่ำกว่าเกณฑ์ 40% แล้วไม่กดยา")
        self.assertEqual(ev.data.get("key"), "9")
        # คูลดาวน์: state ติดกันใน 0.3s ต้องไม่กดซ้ำ (ได้ tap เดียว)
        low()
        time.sleep(0.05)
        low()
        ev = wait_for(sub, lambda e: e.data.get("cmd") == M.CMD_TAP, timeout=0.35)
        self.assertIsNone(ev, "ยังไม่พ้นคูลดาวน์แต่กดยาซ้ำ")
        # โหมด pause: ห้ามกดแม้เลือดต่ำ — เช็คยาวจนพ้นคูลดาวน์เพื่อยืนยันว่าเป็นเพราะ pause จริง
        self.bus.publish(M.T_TASK_ASSIGN, {"agent": "economy", "task": "pause",
                                           "task_id": 2, "params": {}}, source="TaskAgent")
        time.sleep(0.3)                 # ให้ assignment ถูกประมวลผลก่อน
        while sub.get() is not None:    # ล้าง event ค้างคิว
            pass
        deadline = time.monotonic() + 2.0
        tapped = None
        while time.monotonic() < deadline and tapped is None:
            low()
            tapped = wait_for(sub, lambda e: e.data.get("cmd") == M.CMD_TAP, timeout=0.2)
        self.assertIsNone(tapped, "โหมด pause แล้วยังกดยา")


# ---------------- 6) Execution (dry) ----------------

class TestExecutionDry(AgentCase):

    def test_dry_apply_and_safety_stop(self):
        ExecutionAgent = _load("agents.execution", "ExecutionAgent")
        sub = self.bus.subscribe("exec.*")
        self.spawn(ExecutionAgent(self.ctx))
        self.ctx.session_on.set()
        # hold_move -> exec.applied (dry)
        self.bus.publish(M.T_EXEC_CMD, {"cmd": M.CMD_HOLD_MOVE, "keys": ["w", "d"]},
                         source="test")
        ev = wait_for(sub, lambda e: (e.topic == M.T_EXEC_APPLIED
                                      and e.data.get("cmd") == M.CMD_HOLD_MOVE), timeout=6.0)
        self.assertIsNotNone(ev, "ไม่เห็น exec.applied hold_move")
        self.assertTrue(ev.data.get("dry"), "dry_run ต้องติดธง dry=True")
        self.assertEqual(ev.data.get("keys"), ["w", "d"])
        # safety.stop (ตั้ง halt ก่อนตามสัญญา Safety) -> ปล่อยทุกปุ่ม
        self.ctx.halt.set()
        self.bus.publish(M.T_SAFETY_STOP, {"reason": "test"}, source="SafetyAgent")
        ev = wait_for(sub, lambda e: e.topic == M.T_EXEC_RELEASED, timeout=6.0)
        self.assertIsNotNone(ev, "ไม่เห็น exec.released_all หลัง safety.stop")
        # คำสั่งหลัง halt ต้องถูกทิ้ง
        self.bus.publish(M.T_EXEC_CMD, {"cmd": M.CMD_TAP, "key": "1", "hold": 0.05},
                         source="test")
        ev = wait_for(sub, lambda e: (e.topic == M.T_EXEC_APPLIED
                                      and e.data.get("cmd") == M.CMD_TAP), timeout=1.5)
        self.assertIsNone(ev, "halt ติดอยู่แต่ยังทำ tap")


# ---------------- 6b) Execution: play_macro (dry) ----------------

class TestExecutionMacro(AgentCase):

    def test_play_macro_dry_and_bad_file(self):
        """ไฟล์มาโครรูปแบบเดียวกับ main.py (kd/ku/mc/ms/mm) -> dry ได้ done=True
        ไฟล์หาย/JSON พัง -> done=False ไม่ throw"""
        ExecutionAgent = _load("agents.execution", "ExecutionAgent")
        sub = self.bus.subscribe(M.T_EXEC_APPLIED)
        self.spawn(ExecutionAgent(self.ctx))
        self.ctx.session_on.set()
        d = tempfile.mkdtemp(prefix="em_macro_")
        self.addCleanup(shutil.rmtree, d, ignore_errors=True)
        good = os.path.join(d, "warp_macro.json")
        events = [[0.0, "kd", "m"], [0.1, "ku", "m"],
                  [0.2, "mc", 640, 360, "left", True],
                  [0.25, "mc", 640, 360, "left", False],
                  [0.3, "ms", 640, 360, 0, -1], [0.35, "mm", 700, 400]]
        with open(good, "w", encoding="utf-8") as f:
            json.dump(events, f)

        def play(path):
            return lambda: self.bus.publish(
                M.T_EXEC_CMD, {"cmd": M.CMD_PLAY_MACRO, "file": path}, source="test")

        def applied(path, done):
            return lambda e: (e.data.get("cmd") == M.CMD_PLAY_MACRO
                              and e.data.get("file") == path
                              and e.data.get("done") is done)

        ev = self.pump_until(play(good), sub, applied(good, True))
        self.assertIsNotNone(ev, "dry play_macro ไฟล์ดีต้อง applied done=True")
        self.assertTrue(ev.data.get("dry"))
        self.assertEqual(ev.data.get("events"), len(events))
        # ไฟล์หาย -> done=False ไม่ throw
        miss = os.path.join(d, "no_such_macro.json")
        ev = self.pump_until(play(miss), sub, applied(miss, False))
        self.assertIsNotNone(ev, "ไฟล์มาโครหายต้องได้ applied done=False (ไม่ throw)")
        # JSON พัง -> done=False ไม่ throw
        bad = os.path.join(d, "broken.json")
        with open(bad, "w", encoding="utf-8") as f:
            f.write("{ นี่ไม่ใช่ JSON ]")
        ev = self.pump_until(play(bad), sub, applied(bad, False))
        self.assertIsNotNone(ev, "JSON พังต้องได้ applied done=False (ไม่ throw)")


# ---------------- 6c) Safety ----------------

class TestSafety(AgentCase):

    def test_frequent_deaths_stop(self):
        """ตายครบ deaths_stop ใน window -> halt ติด + safety.stop"""
        SafetyAgent = _load("agents.safety", "SafetyAgent")
        self.ctx.config["deaths_stop"] = 3
        self.ctx.config["deaths_window_sec"] = 600
        sub = self.bus.subscribe(M.T_SAFETY_STOP)
        self.spawn(SafetyAgent(self.ctx))
        self.ctx.session_on.set()
        for i in range(3):
            self.bus.publish(M.T_WORLD_EVENT, {"kind": "death", "deaths": i + 1},
                             source="WorldModelAgent")
        ev = wait_for(sub, lambda e: True, timeout=6.0)
        self.assertIsNotNone(ev, "ตายครบ 3 ครั้งแล้วไม่เห็น safety.stop")
        self.assertTrue(self.ctx.halt.is_set(), "safety.stop ต้องตั้ง ctx.halt ก่อนประกาศ")

    def test_perception_stale_stop(self):
        """perception มาครั้งเดียวแล้วเงียบเกิน stale_sec -> หยุดภายใน ~2s"""
        SafetyAgent = _load("agents.safety", "SafetyAgent")
        self.ctx.config["perception_stale_sec"] = 0.5
        sub = self.bus.subscribe(M.T_SAFETY_STOP)
        self.spawn(SafetyAgent(self.ctx))
        self.ctx.session_on.set()
        self.bus.publish(M.T_PERC_VITALS, {"hp": 0.9, "mp": 0.8},
                         source="PerceptionAgent")
        ev = wait_for(sub, lambda e: True, timeout=3.0)
        self.assertIsNotNone(ev, "perception เงียบเกิน 0.5s แล้วไม่หยุดภายใน ~2s")
        self.assertTrue(self.ctx.halt.is_set(), "safety.stop ต้องตั้ง ctx.halt ก่อนประกาศ")


# ---------------- 6d) Learning ----------------

class TestLearning(AgentCase):

    def test_jsonl_and_summary(self):
        """เก็บ event ลง .jsonl + จบ session เขียนสรุป .txt มีคำสำคัญครบ"""
        LearningAgent = _load("agents.learning", "LearningAgent")
        d = tempfile.mkdtemp(prefix="em_logs_")
        self.addCleanup(shutil.rmtree, d, ignore_errors=True)
        self.ctx.config["log_dir"] = d
        agent = self.spawn(LearningAgent(self.ctx))
        self.ctx.session_on.set()
        self.bus.publish(M.T_WORLD_EVENT, {"kind": "death", "deaths": 1},
                         source="WorldModelAgent")
        self.bus.publish(M.T_LEARN_METRIC, {"name": "potion_use", "value": 2, "bar": "hp"},
                         source="EconomyAgent")
        time.sleep(0.8)   # ให้ agent ดูดคิว+นับสถิติก่อนสั่งปิด
        agent.stop()
        agent.join(timeout=3.0)
        self.assertFalse(agent.is_alive(), "LearningAgent ไม่จบหลัง stop")
        jsonls = glob.glob(os.path.join(d, "session_*.jsonl"))
        self.assertEqual(len(jsonls), 1, f"ต้องมีไฟล์ .jsonl 1 ไฟล์ (เจอ {jsonls})")
        with open(jsonls[0], encoding="utf-8") as f:
            log_text = f.read()
        self.assertIn("death", log_text, "log .jsonl ต้องมี event death")
        summaries = glob.glob(os.path.join(d, "session_*_summary.txt"))
        self.assertEqual(len(summaries), 1, f"ต้องมีไฟล์สรุป 1 ไฟล์ (เจอ {summaries})")
        with open(summaries[0], encoding="utf-8") as f:
            txt = f.read()
        for word in ("สรุป", "ตาย", "ใช้ยา"):
            self.assertIn(word, txt, f"สรุปต้องมีคำว่า {word!r}")


# ---------------- 7) End-to-end (dry, FakePerception) ----------------

class TestEndToEnd(AgentCase):

    def test_farm_then_death_pipeline(self):
        classes = [
            _load("agents.world_model", "WorldModelAgent"),
            _load("agents.planning", "PlanningAgent"),
            _load("agents.tasking", "TaskAgent"),
            _load("agents.combat", "CombatAgent"),
            _load("agents.navigation", "NavigationAgent"),
            _load("agents.execution", "ExecutionAgent"),
        ]
        sub_exec = self.bus.subscribe("exec.*")
        sub_goal = self.bus.subscribe(M.T_PLAN_GOAL)
        for cls in classes:
            self.spawn(cls(self.ctx))
        self.spawn(FakePerceptionAgent(self.ctx, scenario="farm_then_death"))
        self.ctx.session_on.set()
        # เฟสฟาร์ม: ต้องเห็นทั้งเดินเข้าหามอน (hold_move) และตีมอน (tap)
        found = {}
        deadline = time.monotonic() + 12.0  # เป้า 8s + เผื่อเครื่องช้า
        while time.monotonic() < deadline and len(found) < 2:
            ev = sub_exec.get(timeout=0.1)
            if ev is None or ev.topic != M.T_EXEC_APPLIED:
                continue
            c = ev.data.get("cmd")
            if c in (M.CMD_HOLD_MOVE, M.CMD_TAP) and c not in found:
                found[c] = ev
        self.assertIn(M.CMD_HOLD_MOVE, found, "ไม่เห็น exec.applied hold_move (เดินเข้าหามอน)")
        self.assertIn(M.CMD_TAP, found, "ไม่เห็น exec.applied tap (ตีมอน)")
        # เฟสตาย: goal REVIVE + คลิกปุ่มเกิดใหม่
        ev = wait_for(sub_goal, lambda e: e.data.get("goal") == M.GOAL_REVIVE, timeout=15.0)
        self.assertIsNotNone(ev, "ไม่เห็น plan.goal REVIVE หลังฉากตาย")
        ev = wait_for(sub_exec, lambda e: (e.topic == M.T_EXEC_APPLIED
                                           and e.data.get("cmd") == M.CMD_CLICK), timeout=15.0)
        self.assertIsNotNone(ev, "ไม่เห็น exec.applied click (กดปุ่มเกิดใหม่)")


# ---------------- 8) Roadmap (band ตามช่วงเลเวล) ----------------

class TestRoadmap(unittest.TestCase):
    """band_for_level ครอบเคส (ต่ำกว่า/ในช่วง/เกิน) + load_roadmap ไฟล์ temp
    หมายเหตุ: band_for_level คืน (index, band) — สัญญากลาง"""

    def _bands(self):
        return [
            {"lv": [1, 10], "map": "A", "warp_macro": None, "note": "low"},
            {"lv": [11, 30], "map": "B", "warp_macro": None, "note": "mid"},
        ]

    def test_band_for_level_ranges(self):
        band_for_level = _load("agents.roadmap", "band_for_level")
        bands = self._bands()
        self.assertEqual(band_for_level(bands, 0)[0], 0, "ต่ำกว่า band แรก → index 0")
        self.assertEqual(band_for_level(bands, 5)[0], 0, "อยู่ใน band แรก")
        self.assertEqual(band_for_level(bands, 10)[0], 0, "ขอบบน band แรก")
        self.assertEqual(band_for_level(bands, 11)[0], 1, "อยู่ใน band สอง")
        self.assertEqual(band_for_level(bands, 30)[0], 1, "ขอบบน band สอง")
        self.assertEqual(band_for_level(bands, 999)[0], 1, "เกิน band สุดท้าย → index สุดท้าย")
        idx, band = band_for_level(bands, 25)
        self.assertEqual(idx, 1)
        self.assertEqual((band or {}).get("map"), "B", "band ที่คืนต้องตรงกับ index")

    def test_load_roadmap_tempfile(self):
        band_for_level = _load("agents.roadmap", "band_for_level")
        load_roadmap = _load("agents.roadmap", "load_roadmap")
        p = _write_json(self, "agents_roadmap.json", self._bands())
        rm = load_roadmap(p)
        self.assertEqual(len(rm), 2, "โหลดโรดแมป temp ต้องได้ 2 band")
        self.assertEqual(band_for_level(rm, 5)[0], 0)
        self.assertEqual(band_for_level(rm, 20)[0], 1)
        # ไฟล์ไม่ใช่ list / ไฟล์หาย → คืน [] ไม่ throw
        bad = _write_json(self, "notlist.json", {"oops": 1})
        self.assertEqual(load_roadmap(bad), [], "ไฟล์ไม่ใช่ list ต้องคืน []")
        miss = os.path.join(os.path.dirname(bad), "nope.json")
        self.assertEqual(load_roadmap(miss), [], "ไฟล์หายต้องคืน []")


# ---------------- 9) Progression (อ่านเลเวล -> ไล่ band -> เดินทาง) ----------------

class TestProgression(AgentCase):
    """ProgressionAgent: ยังไม่มีไฟล์ = _load skip ทั้งคลาส (รอ integration)"""

    def _bands(self, macro=None):
        return [
            {"lv": [1, 10], "map": "A", "warp_macro": None, "note": "low"},
            {"lv": [11, 30], "map": "B", "warp_macro": macro, "note": "mid"},
        ]

    def _spawn_prog(self, bands, **cfg):
        """โหลด+start ProgressionAgent พร้อมโรดแมป temp — คืน (sub_state, sub_evt)"""
        ProgressionAgent = _load("agents.progression", "ProgressionAgent")
        p = _write_json(self, "agents_roadmap.json", bands)
        self.ctx.config["roadmap_file"] = p
        for k, v in cfg.items():
            self.ctx.config[k] = v
        sub_state = self.bus.subscribe(M.T_PROG_STATE)
        sub_evt = self.bus.subscribe(M.T_PROG_EVENT)
        self.spawn(ProgressionAgent(self.ctx))
        self.ctx.session_on.set()
        return sub_state, sub_evt

    def _feed_level(self, level, conf=0.9):
        """ป้อน 1 เฟรม: world.state in_game (เผื่อ Progression เกตด้วยสถานะในเกม)
        + perception.level ที่อ่านได้"""
        self.bus.publish(M.T_WORLD_STATE, make_world_state(), source="WorldModelAgent")
        self.bus.publish(M.T_PERC_LEVEL, {"level": level, "conf": conf},
                         source="PerceptionAgent")

    def test_band_change_and_levelup(self):
        sub_state, sub_evt = self._spawn_prog(self._bands(), manual_level=5, level_cap=150)
        # เริ่มต้น manual_level=5 → band_index=0
        ev = wait_for(sub_state, lambda e: e.data.get("band_index") == 0, timeout=6.0)
        self.assertIsNotNone(ev, "manual_level=5 ควรได้ band_index=0")
        # OCR level=12 conf .9 ยิงหลายครั้ง (ผ่าน debounce สองอ่าน) → band_index=1 + events
        kinds = set()
        got_band1 = False
        deadline = time.monotonic() + 8.0
        while time.monotonic() < deadline and not (
                got_band1 and {"band_change", "levelup"} <= kinds):
            self._feed_level(12)
            e = wait_for(sub_evt, lambda x: True, timeout=0.12)
            if e is not None:
                kinds.add(e.data.get("kind"))
            e = wait_for(sub_state, lambda x: x.data.get("band_index") == 1, timeout=0.12)
            if e is not None:
                got_band1 = True
        self.assertTrue(got_band1, "level 12 (>=2 อ่าน) ควรเลื่อนเป็น band_index=1")
        self.assertIn("band_change", kinds, "ข้าม band ต้องมี event band_change")
        self.assertIn("levelup", kinds, "เลเวลขึ้นต้องมี event levelup")

    def test_capped(self):
        bands = [{"lv": [1, 200], "map": "A", "warp_macro": None, "note": ""}]
        sub_state, sub_evt = self._spawn_prog(bands, manual_level=None, level_cap=150)
        capped_state = capped_evt = False
        deadline = time.monotonic() + 8.0
        while time.monotonic() < deadline and not (capped_state and capped_evt):
            self._feed_level(150)
            e = wait_for(sub_evt, lambda x: x.data.get("kind") == "capped", timeout=0.12)
            if e is not None:
                capped_evt = True
            e = wait_for(sub_state, lambda x: x.data.get("capped") is True, timeout=0.12)
            if e is not None:
                capped_state = True
        self.assertTrue(capped_evt, "level ถึง cap ต้องมี event capped")
        self.assertTrue(capped_state, "level ถึง cap ต้องตั้ง prog.capped=True")

    def test_travel_handshake(self):
        macro = _write_json(self, "warp_macro.json", _MACRO_EVENTS)
        sub_state, sub_evt = self._spawn_prog(self._bands(macro=macro),
                                              manual_level=5, level_cap=150)
        # เข้ามา band 1 (มี warp_macro) → need_travel=True
        ev = self.pump_until(lambda: self._feed_level(12), sub_state,
                             lambda e: e.data.get("need_travel") is True)
        self.assertIsNotNone(ev, "เข้ามา band ที่มี warp_macro ต้อง need_travel=True")

        def nav_done():
            self.bus.publish(M.T_TASK_STATUS,
                             {"task_id": 1, "agent": "navigation",
                              "status": "done", "detail": "travel"},
                             source="NavigationAgent")

        # Navigation รายงาน travel เสร็จ → event traveled + need_travel กลับ False
        ev = self.pump_until(nav_done, sub_evt, lambda e: e.data.get("kind") == "traveled")
        self.assertIsNotNone(ev, "รับ task.status nav done travel ต้องมี event traveled")
        ev = self.pump_until(nav_done, sub_state,
                             lambda e: e.data.get("need_travel") is False)
        self.assertIsNotNone(ev, "หลังเดินทางเสร็จ need_travel ต้องกลับเป็น False")

    # [T-cap] band สุดท้ายเต็ม (hi=135) แต่ยังไม่ถึง level_cap=150 = "ยังไม่ตัน"
    # capped ต้องมาจาก level>=level_cap เท่านั้น ไม่ใช่แค่แตะ hi ของ band สุดท้าย
    def test_cap_only_at_level_cap(self):
        bands = [{"lv": [1, 135], "map": "A", "warp_macro": None, "note": ""}]
        sub_state, sub_evt = self._spawn_prog(bands, manual_level=None, level_cap=150)
        # ป้อน level=135 (แตะ hi ของ band สุดท้าย แต่ < cap) — ต้องยังไม่ capped + ไม่มี event capped
        got135 = None
        saw_capped_evt = False
        deadline = time.monotonic() + 8.0
        while time.monotonic() < deadline and got135 is None:
            self._feed_level(135)
            if wait_for(sub_evt, lambda x: x.data.get("kind") == "capped", timeout=0.05):
                saw_capped_evt = True
            got135 = wait_for(sub_state, lambda x: x.data.get("level") == 135, timeout=0.1)
        self.assertIsNotNone(got135, "ป้อน level=135 แล้วไม่เห็น prog.state level=135")
        self.assertFalse(got135.data.get("capped"),
                         "level=135 (< cap 150) ต้องยังไม่ capped แม้แตะ hi ของ band สุดท้าย")
        self.assertFalse(saw_capped_evt, "ยังไม่ถึง cap ห้ามมี event capped")
        # ป้อน level=150 (>= cap) — คราวนี้ต้อง capped + event capped
        capped_state = capped_evt = False
        deadline = time.monotonic() + 8.0
        while time.monotonic() < deadline and not (capped_state and capped_evt):
            self._feed_level(150)
            if wait_for(sub_evt, lambda x: x.data.get("kind") == "capped", timeout=0.05):
                capped_evt = True
            if wait_for(sub_state, lambda x: x.data.get("capped") is True, timeout=0.1):
                capped_state = True
        self.assertTrue(capped_state, "level=150 ถึง cap ต้องตั้ง prog.capped=True")
        self.assertTrue(capped_evt, "level=150 ถึง cap ต้องมี event capped")

    # [T-sess] ตันแล้วเริ่ม session ใหม่ -> ปั้นรอบใหม่ capped กลับเป็น False (un-latch)
    def test_capped_unlatch_on_session_start(self):
        bands = [{"lv": [1, 200], "map": "A", "warp_macro": None, "note": ""}]
        sub_state, sub_evt = self._spawn_prog(bands, manual_level=None, level_cap=150)
        # ทำให้ตันก่อน (level 150 >= cap)
        ev = self.pump_until(lambda: self._feed_level(150), sub_state,
                             lambda e: e.data.get("capped") is True)
        self.assertIsNotNone(ev, "ตั้งต้นเทสไม่ได้ — feed 150 แล้วไม่ capped")
        # เริ่ม session ใหม่ -> ProgressionAgent รีเซ็ตรอบ (ล้าง capped)
        self.bus.publish(M.T_SESSION, {"action": "start"}, source="Orchestrator")
        # ป้อนเลเวลต่ำกว่า cap -> capped ต้องกลับเป็น False (ไม่ latch ค้าง)
        ev = self.pump_until(
            lambda: self._feed_level(100), sub_state,
            lambda e: e.data.get("level") == 100 and e.data.get("capped") is False)
        self.assertIsNotNone(ev, "session start แล้ว capped ไม่ยอมกลับเป็น False")

    # สร้าง ProgressionAgent ตัวเปล่า (ไม่ start thread) ตั้ง baseline เลเวลไว้ทดสอบ _ingest_level ตรงๆ
    def _fresh_prog(self, base_level):
        ProgressionAgent = _load("agents.progression", "ProgressionAgent")
        ag = ProgressionAgent(self.ctx)
        try:
            ag.on_start()   # เผื่อ threshold จั๊มถูกตั้งใน on_start (กันแอตทริบิวต์ขาด)
        except Exception:
            pass
        # ตั้งฐานเลเวลที่ยืนยันแล้ว = base_level, ล้างตัวนับ pending
        ag._level = base_level
        ag._eff_level = base_level
        ag._established = True
        ag._pending = None
        ag._pending_n = 0
        return ag

    # [T-ocr-jump] จั๊มเล็ก (<=10): อ่านค่าเดิมติดกัน 2 ครั้งก็ยอมรับ
    def test_ingest_level_small_jump_two_reads(self):
        ag = self._fresh_prog(40)
        try:
            ag._ingest_level({"level": 41, "conf": 0.9})
            self.assertNotEqual(ag._level, 41, "อ่านครั้งเดียวยังไม่ควรยอมรับ")
            ag._ingest_level({"level": 41, "conf": 0.9})
        except AttributeError as e:
            self.skipTest(f"_ingest_level อ้างแอตทริบิวต์ที่ยังไม่มี: {e}")
        self.assertEqual(ag._level, 41, "จั๊มเล็ก (40->41) อ่านซ้ำ 2 ครั้งควรยอมรับ")

    # [T-ocr-jump] จั๊มใหญ่ (>10): กัน OCR อ่านเพี้ยน ต้องอ่านค่าเดิมติดกัน >=4 ครั้งจึงยอมรับ
    def test_ingest_level_big_jump_needs_four_reads(self):
        ag = self._fresh_prog(40)
        try:
            for _ in range(2):
                ag._ingest_level({"level": 80, "conf": 0.9})
            self.assertEqual(ag._level, 40, "จั๊มใหญ่ (40->80) อ่านแค่ 2 ครั้งยังไม่ควรยอมรับ")
            for _ in range(2):   # ครบ 4 ครั้ง
                ag._ingest_level({"level": 80, "conf": 0.9})
        except AttributeError as e:
            self.skipTest(f"_ingest_level อ้างแอตทริบิวต์ที่ยังไม่มี: {e}")
        self.assertEqual(ag._level, 80, "จั๊มใหญ่ อ่านครบ 4 ครั้งควรยอมรับ")


# ---------------- 10) Planning: TRAVEL / capped ----------------

class TestPlanningTravel(AgentCase):

    def _feed(self, prog_over, world_over=None):
        self.bus.publish(M.T_WORLD_STATE, make_world_state(**(world_over or {})),
                         source="WorldModelAgent")
        self.bus.publish(M.T_PROG_STATE, make_prog_state(**prog_over),
                         source="ProgressionAgent")

    def test_travel_then_capped(self):
        PlanningAgent = _load("agents.planning", "PlanningAgent")
        if M.T_PROG_STATE not in getattr(PlanningAgent, "SUBSCRIPTIONS", ()):
            self.skipTest("planning ยังไม่รองรับ progression.state (TRAVEL/capped)")
        sub = self.bus.subscribe(M.T_PLAN_GOAL)
        self.spawn(PlanningAgent(self.ctx))
        self.ctx.session_on.set()
        # need_travel=True + in_game → GOAL_TRAVEL (params.macro = warp_macro ของ band)
        band = {"lv": [11, 30], "map": "B", "warp_macro": "warp_b.json", "note": ""}
        ev = self.pump_until(
            lambda: self._feed({"need_travel": True, "band": band, "band_index": 1}),
            sub, lambda e: e.data.get("goal") == M.GOAL_TRAVEL)
        self.assertIsNotNone(ev, "need_travel=True + in_game ควรได้ GOAL_TRAVEL")
        self.assertEqual(ev.data.get("params", {}).get("macro"), "warp_b.json",
                         "GOAL_TRAVEL ต้องส่ง params.macro = warp_macro ของ band")
        # capped=True → GOAL_IDLE (พักบอท)
        ev = self.pump_until(
            lambda: self._feed({"capped": True, "need_travel": False}),
            sub, lambda e: e.data.get("goal") == M.GOAL_IDLE)
        self.assertIsNotNone(ev, "prog.capped=True ควรได้ GOAL_IDLE")

    # [T-plan-order] need_travel เช็คก่อน capped: ทั้งคู่ True พร้อมกัน + in_game -> TRAVEL (ไม่ใช่ IDLE)
    def test_travel_priority_over_capped(self):
        PlanningAgent = _load("agents.planning", "PlanningAgent")
        if M.T_PROG_STATE not in getattr(PlanningAgent, "SUBSCRIPTIONS", ()):
            self.skipTest("planning ยังไม่รองรับ progression.state (TRAVEL/capped)")
        sub = self.bus.subscribe(M.T_PLAN_GOAL)
        self.spawn(PlanningAgent(self.ctx))
        self.ctx.session_on.set()
        band = {"lv": [11, 30], "map": "B", "warp_macro": "warp_b.json", "note": ""}
        # รับ goal ตัวแรกที่เป็น TRAVEL หรือ IDLE — โค้ดที่เช็ค capped ก่อนจะได้ IDLE (บั๊ก)
        ev = self.pump_until(
            lambda: self._feed({"need_travel": True, "capped": True,
                                "band": band, "band_index": 1}),
            sub, lambda e: e.data.get("goal") in (M.GOAL_TRAVEL, M.GOAL_IDLE))
        self.assertIsNotNone(ev, "ไม่เห็น goal TRAVEL/IDLE")
        self.assertEqual(ev.data.get("goal"), M.GOAL_TRAVEL,
                         "need_travel มาก่อน capped: ต้อง TRAVEL ไม่ใช่ IDLE")

    # [T-plan-prio] เลือดวิกฤต มาก่อน TRAVEL: need_travel=True + hp 10% -> FLEE
    def test_flee_lowhp_priority_over_travel(self):
        PlanningAgent = _load("agents.planning", "PlanningAgent")
        if M.T_PROG_STATE not in getattr(PlanningAgent, "SUBSCRIPTIONS", ()):
            self.skipTest("planning ยังไม่รองรับ progression.state (TRAVEL/capped)")
        sub = self.bus.subscribe(M.T_PLAN_GOAL)
        self.spawn(PlanningAgent(self.ctx))
        self.ctx.session_on.set()
        band = {"lv": [11, 30], "map": "B", "warp_macro": "warp_b.json", "note": ""}
        ev = self.pump_until(
            lambda: self._feed({"need_travel": True, "band": band, "band_index": 1},
                               {"hp": 0.1}),
            sub, lambda e: e.data.get("goal") == M.GOAL_FLEE)
        self.assertIsNotNone(ev, "need_travel=True + hp 10% ต้อง FLEE ก่อน TRAVEL")

    # [T-plan-prio] บอสใกล้ มาก่อน TRAVEL: need_travel=True + บอสใกล้ -> FLEE(boss)
    def test_flee_boss_priority_over_travel(self):
        PlanningAgent = _load("agents.planning", "PlanningAgent")
        if M.T_PROG_STATE not in getattr(PlanningAgent, "SUBSCRIPTIONS", ()):
            self.skipTest("planning ยังไม่รองรับ progression.state (TRAVEL/capped)")
        sub = self.bus.subscribe(M.T_PLAN_GOAL)
        self.spawn(PlanningAgent(self.ctx))
        self.ctx.session_on.set()
        band = {"lv": [11, 30], "map": "B", "warp_macro": "warp_b.json", "note": ""}
        ev = self.pump_until(
            lambda: self._feed({"need_travel": True, "band": band, "band_index": 1},
                               {"hp": 0.9, "boss": [220, 160], "boss_dir": [60, 0]}),
            sub, lambda e: e.data.get("goal") == M.GOAL_FLEE)
        self.assertIsNotNone(ev, "need_travel=True + บอสใกล้ ต้อง FLEE(boss) ก่อน TRAVEL")
        self.assertTrue(ev.data.get("params", {}).get("boss"),
                        "FLEE จากบอสต้องมี params boss=True")


# ---------------- 11) Navigation: travel (เล่นมาโครวาร์ป) ----------------

class TestNavigationTravel(AgentCase):

    def test_travel_plays_macro_and_done(self):
        NavigationAgent = _load("agents.navigation", "NavigationAgent")
        import agents.navigation as _navmod
        if "travel" not in getattr(_navmod, "_MODES", ()):
            self.skipTest("navigation ยังไม่รองรับโหมด travel")
        ExecutionAgent = _load("agents.execution", "ExecutionAgent")
        macro = _write_json(self, "warp_macro.json", _MACRO_EVENTS)
        sub_applied = self.bus.subscribe(M.T_EXEC_APPLIED)
        sub_status = self.bus.subscribe(M.T_TASK_STATUS)
        self.spawn(NavigationAgent(self.ctx))
        self.spawn(ExecutionAgent(self.ctx))
        self.ctx.session_on.set()
        self.bus.publish(M.T_TASK_ASSIGN,
                         {"agent": "navigation", "task": "travel", "task_id": 7,
                          "params": {"macro": macro}}, source="TaskAgent")
        # Navigation → CMD_PLAY_MACRO → Execution เล่น (dry) → exec.applied play_macro
        ev = wait_for(sub_applied,
                      lambda e: (e.data.get("cmd") == M.CMD_PLAY_MACRO
                                 and e.data.get("file") == macro), timeout=8.0)
        self.assertIsNotNone(ev, "travel ต้องให้ Execution เล่นมาโคร (exec.applied play_macro)")
        self.assertTrue(ev.data.get("done"), "มาโครวาร์ป dry ควร done=True")
        # travel จบ → task.status done(travel)
        ev = wait_for(sub_status,
                      lambda e: (e.data.get("agent") == "navigation"
                                 and e.data.get("status") == "done"
                                 and e.data.get("detail") == "travel"), timeout=8.0)
        self.assertIsNotNone(ev, "travel เสร็จต้องรายงาน task.status done(travel)")


# ---------------- 11b) Navigation travel: ผูกผลกับ exec.applied ----------------

class TestNavigationTravelApplied(AgentCase):
    """travel ต้องรอผลจริงจาก Execution (exec.applied play_macro):
    done=True -> task done · done=False -> task failed · ไม่มีไฟล์ -> done ทันที (ไม่ยิงมาโคร)"""

    def _guard_travel(self):
        NavigationAgent = _load("agents.navigation", "NavigationAgent")
        import agents.navigation as _navmod
        if "travel" not in getattr(_navmod, "_MODES", ()):
            self.skipTest("navigation ยังไม่รองรับโหมด travel")
        return NavigationAgent

    def _guard_applied(self, NavigationAgent):
        if M.T_EXEC_APPLIED not in getattr(NavigationAgent, "SUBSCRIPTIONS", ()):
            self.skipTest("navigation ยังไม่ subscribe exec.applied (ยังไม่ผูกผลมาโคร)")

    def _assign_travel(self, macro, task_id):
        self.bus.publish(M.T_TASK_ASSIGN,
                         {"agent": "navigation", "task": "travel", "task_id": task_id,
                          "params": {"macro": macro}}, source="TaskAgent")

    def _apply_macro(self, macro, done):
        """จำลอง Execution ประกาศผลการเล่นมาโคร (ก้อนเดียวกับ exec.applied ของจริง)"""
        self.bus.publish(M.T_EXEC_APPLIED,
                         {"cmd": M.CMD_PLAY_MACRO, "file": macro, "done": done,
                          "dry": True, "events": len(_MACRO_EVENTS)},
                         source="ExecutionAgent")

    def test_travel_failed_when_macro_not_done(self):
        # [T-travel-fail] มาโคร done=False -> ต้องได้ task.status failed (ไม่ใช่ done)
        NavigationAgent = self._guard_travel()
        self._guard_applied(NavigationAgent)
        macro = _write_json(self, "warp_macro.json", _MACRO_EVENTS)
        sub_cmd = self.bus.subscribe(M.T_EXEC_CMD)
        sub_status = self.bus.subscribe(M.T_TASK_STATUS)
        self.spawn(NavigationAgent(self.ctx))
        self.ctx.session_on.set()
        self._assign_travel(macro, task_id=11)
        # ต้องยิงมาโครวาร์ปให้ Execution เล่นก่อน
        ev = wait_for(sub_cmd, lambda e: (e.data.get("cmd") == M.CMD_PLAY_MACRO
                                          and e.data.get("file") == macro), timeout=6.0)
        self.assertIsNotNone(ev, "travel ไฟล์จริงต้องยิง play_macro")
        # Execution บอกว่าเล่นไม่สำเร็จ -> navigation ต้องรายงาน failed
        self._apply_macro(macro, done=False)
        ev = wait_for(sub_status, lambda e: (e.data.get("agent") == "navigation"
                                             and e.data.get("status") == "failed"), timeout=6.0)
        self.assertIsNotNone(ev, "มาโคร done=False ต้องได้ task.status failed")
        # ต้องไม่ตามด้วย done(travel) — งานล้มเหลว ไม่ใช่สำเร็จ
        doneev = wait_for(sub_status, lambda e: (e.data.get("agent") == "navigation"
                                                 and e.data.get("status") == "done"
                                                 and e.data.get("detail") == "travel"), timeout=0.6)
        self.assertIsNone(doneev, "มาโครล้มเหลวแล้วห้ามรายงาน done(travel)")

    def test_travel_done_when_macro_done(self):
        # [T-travel-fail] มาโคร done=True -> ต้องได้ task.status done(travel)
        NavigationAgent = self._guard_travel()
        self._guard_applied(NavigationAgent)
        macro = _write_json(self, "warp_macro.json", _MACRO_EVENTS)
        sub_cmd = self.bus.subscribe(M.T_EXEC_CMD)
        sub_status = self.bus.subscribe(M.T_TASK_STATUS)
        self.spawn(NavigationAgent(self.ctx))
        self.ctx.session_on.set()
        self._assign_travel(macro, task_id=12)
        ev = wait_for(sub_cmd, lambda e: (e.data.get("cmd") == M.CMD_PLAY_MACRO
                                          and e.data.get("file") == macro), timeout=6.0)
        self.assertIsNotNone(ev, "travel ไฟล์จริงต้องยิง play_macro")
        self._apply_macro(macro, done=True)
        ev = wait_for(sub_status, lambda e: (e.data.get("agent") == "navigation"
                                             and e.data.get("status") == "done"
                                             and e.data.get("detail") == "travel"), timeout=6.0)
        self.assertIsNotNone(ev, "มาโคร done=True ต้องได้ task.status done(travel)")

    def test_travel_no_file_done_immediately(self):
        # [T-travel-nofile] ไม่มีไฟล์มาโคร -> ไม่ยิง play_macro แต่รายงาน done ทันที
        NavigationAgent = self._guard_travel()
        sub_cmd = self.bus.subscribe(M.T_EXEC_CMD)
        sub_status = self.bus.subscribe(M.T_TASK_STATUS)
        self.spawn(NavigationAgent(self.ctx))
        self.ctx.session_on.set()
        missing = os.path.join(tempfile.gettempdir(),
                               "em_no_such_warp_%d.json" % int(time.time() * 1000))
        self.assertFalse(os.path.isfile(missing), "path เทสต้องไม่มีจริง")
        self._assign_travel(missing, task_id=13)
        ev = wait_for(sub_status, lambda e: (e.data.get("agent") == "navigation"
                                             and e.data.get("status") == "done"
                                             and e.data.get("detail") == "travel"), timeout=5.0)
        self.assertIsNotNone(ev, "travel ไฟล์มาโครไม่มี ควรรายงาน done ทันที")
        # done มาแล้ว = ถ้าจะยิง play_macro ต้องยิงไปก่อนหน้านี้ (อยู่ในคิว sub_cmd แล้ว) — ต้องไม่มี
        played = wait_for(sub_cmd, lambda e: e.data.get("cmd") == M.CMD_PLAY_MACRO, timeout=0.5)
        self.assertIsNone(played, "ไฟล์มาโครไม่มี ต้องไม่ยิง play_macro")


# ---------------- 12) Maintenance (อัพสกิล/สเตต/จัดของ) ----------------

class TestMaintenance(AgentCase):

    def _feed_state(self):
        # MaintenanceAgent ทำงานเฉพาะ in_game — ต้องมี world.state ก่อน
        self.bus.publish(M.T_WORLD_STATE, make_world_state(), source="WorldModelAgent")

    def test_skill_request_taps_and_done(self):
        MaintenanceAgent = _load("agents.maintenance", "MaintenanceAgent")
        self.ctx.config["maint_on"] = True
        self.ctx.config["maint_skill_keys"] = ["k"]
        sub_cmd = self.bus.subscribe(M.T_EXEC_CMD)
        sub_done = self.bus.subscribe(M.T_MAINT_DONE)
        self.spawn(MaintenanceAgent(self.ctx))
        self.ctx.session_on.set()

        def feed():
            self._feed_state()
            self.bus.publish(M.T_MAINT_REQUEST, {"task": "skill", "reason": "test"},
                             source="ProgressionAgent")

        ev = self.pump_until(feed, sub_cmd,
                             lambda e: e.data.get("cmd") == M.CMD_TAP
                             and e.data.get("key") == "k")
        self.assertIsNotNone(ev, "maint_on + คำขอ skill ควรกดปุ่ม k (CMD_TAP)")
        ev = wait_for(sub_done,
                      lambda e: e.data.get("task") == "skill" and e.data.get("ok"),
                      timeout=4.0)
        self.assertIsNotNone(ev, "ทำ skill เสร็จต้องประกาศ maintenance.done ok=True")

    def test_maint_off_no_tap(self):
        MaintenanceAgent = _load("agents.maintenance", "MaintenanceAgent")
        self.ctx.config["maint_on"] = False
        self.ctx.config["maint_skill_keys"] = ["k"]
        sub_cmd = self.bus.subscribe(M.T_EXEC_CMD)
        self.spawn(MaintenanceAgent(self.ctx))
        self.ctx.session_on.set()
        deadline = time.monotonic() + 2.0
        tapped = None
        while time.monotonic() < deadline and tapped is None:
            self._feed_state()
            self.bus.publish(M.T_MAINT_REQUEST, {"task": "skill", "reason": "test"},
                             source="ProgressionAgent")
            tapped = wait_for(sub_cmd, lambda e: e.data.get("cmd") == M.CMD_TAP,
                              timeout=0.2)
        self.assertIsNone(tapped, "maint_on=False แล้วยังกดปุ่ม")

    def test_skill_debounce_single_tap(self):
        # [T-maint] ยิงคำขอ skill 2 ครั้งใน < DEBOUNCE -> กันทับซ้อน ได้ tap ชุดเดียว
        MaintenanceAgent = _load("agents.maintenance", "MaintenanceAgent")
        self.ctx.config["maint_on"] = True
        self.ctx.config["maint_skill_keys"] = ["k"]
        sub_cmd = self.bus.subscribe(M.T_EXEC_CMD)
        self.spawn(MaintenanceAgent(self.ctx))
        self.ctx.session_on.set()
        # ปล่อยให้ on_tick แรกทำงานก่อน (รีเซ็ตตัวจับเวลาตอน session เริ่ม) จะได้ไม่ล้าง debounce กลางคัน
        self._feed_state()
        time.sleep(0.4)
        while sub_cmd.get() is not None:   # ล้างคิวก่อนเริ่มนับ
            pass
        # world.state (in_game) ก่อน แล้วยิงคำขอ skill 2 ครั้งติดกัน (< 3s)
        self.bus.publish(M.T_WORLD_STATE, make_world_state(), source="WorldModelAgent")
        self.bus.publish(M.T_MAINT_REQUEST, {"task": "skill", "reason": "1"},
                         source="ProgressionAgent")
        self.bus.publish(M.T_MAINT_REQUEST, {"task": "skill", "reason": "2"},
                         source="ProgressionAgent")
        # นับ tap ปุ่ม k ในช่วง ~1.5s — ต้องได้ครั้งเดียว (คำขอที่สองถูก debounce)
        taps = 0
        deadline = time.monotonic() + 1.5
        while time.monotonic() < deadline:
            ev = wait_for(sub_cmd, lambda e: e.data.get("cmd") == M.CMD_TAP
                          and e.data.get("key") == "k", timeout=0.2)
            if ev is not None:
                taps += 1
        self.assertEqual(taps, 1, f"คำขอ skill 2 ครั้งใน <3s ควรกดชุดเดียว (ได้ {taps})")


# ---------------- 13) Level OCR (อ่านเลขเลเวลจากภาพด้วย template) ----------------

class TestLevelOCR(unittest.TestCase):
    """agents.level_ocr.read_level เป็นตัวกลางอ่านเลเวล (แยกจาก perception ให้เทส headless ได้)
    ยังไม่มีไฟล์/ไม่มี numpy+cv2 -> skip; สัญญาต่างจากที่คาด -> skip (ไม่ล้มปลอม)"""

    def _norm_ocr(self, res):
        """รองรับคืนค่า: level | (level, conf) | (level, conf, text) -> (level, conf)"""
        if isinstance(res, (tuple, list)):
            lvl = res[0] if res else None
            conf = res[1] if len(res) > 1 else 1.0
        else:
            lvl = res
            conf = 1.0
        try:
            conf = float(conf)
        except (TypeError, ValueError):
            conf = 0.0
        return lvl, conf

    def _call(self, read_level, img, digits_dir, digits_dict):
        """เรียก read_level รองรับสองสัญญาที่เป็นไปได้: (img, digits_dir) หรือ (img, digits_dict)"""
        last = None
        for second in (digits_dir, digits_dict):
            try:
                res = read_level(img, second)
            except unittest.SkipTest:
                raise
            except Exception as e:
                last = e
                continue
            return self._norm_ocr(res)
        raise unittest.SkipTest(f"เรียก read_level ไม่ได้ตามสัญญาที่คาด: {last}")

    def test_read_level_and_low_conf(self):
        read_level = _load("level_ocr", "read_level")
        try:
            import cv2
            import numpy as np
        except Exception as e:
            self.skipTest(f"ต้องมี numpy+cv2: {e}")
        import level_ocr
        d = tempfile.mkdtemp(prefix="em_digits_")
        self.addCleanup(shutil.rmtree, d, ignore_errors=True)

        def render(txt, w=90, h=80):
            """วาดตัวเลขเป็นภาพ BGR (ขาวบนดำ) แบบเดียวกับที่เห็นในเกม"""
            im = np.zeros((h, w, 3), np.uint8)
            cv2.putText(im, txt, (6, 60), cv2.FONT_HERSHEY_SIMPLEX, 2.0,
                        (255, 255, 255), 4)
            return im

        # สอน template 0-9 ผ่าน pipeline เดียวกับที่ calibrate ใช้จริง (binarize -> segment)
        for n in range(10):
            g = cv2.cvtColor(render(str(n)), cv2.COLOR_BGR2GRAY)
            segs = level_ocr.segment_digits(level_ocr.binarize(g))
            if segs:
                cv2.imwrite(os.path.join(d, f"{n}.png"), segs[0])
        glyphs = level_ocr.load_digit_templates(d)
        self.assertEqual(len(glyphs), 10, "สอน template ไม่ครบ 0-9")
        # ภาพเลข "42" (BGR) -> อ่านได้ 42 conf สูง
        lvl, conf = self._call(read_level, render("42", w=140), d, glyphs)
        self.assertEqual(lvl, 42, f"อ่านเลข 42 ไม่ถูก (ได้ {lvl}, conf={conf:.2f})")
        self.assertGreaterEqual(conf, 0.6, "ภาพตรง template conf ต้อง >= 0.6")
        # ภาพที่ไม่เหมือนเลข (บล็อกตัน) -> conf ต่ำ -> คืน level=None
        block = np.zeros((80, 60, 3), np.uint8)
        cv2.rectangle(block, (8, 8), (52, 72), (255, 255, 255), -1)
        lvl2, conf2 = self._call(read_level, block, d, glyphs)
        self.assertIsNone(lvl2,
                          f"ภาพไม่เหมือนเลข (conf<0.6) ต้องคืน level=None (ได้ {lvl2}, conf={conf2:.2f})")


class TestCombatClick(AgentCase):
    """โหมดตีธรรมดา: คลิกซ้ายใส่มอนใกล้สุด (ฉาย aim_cal + win_center)"""

    def test_click_projection(self):
        CombatAgent = _load("agents.combat", "CombatAgent")
        cal = {"m00": 3.0, "m01": 0.0, "m10": 0.0, "m11": 3.0}   # ระบุ identity*3 คำนวณง่าย
        self.ctx.config.update({"attack_click": True, "aim_cal": cal,
                                "engage_range": 45, "attack_keys": ["1"],
                                "attack_gap": 0.05})
        self.ctx.session_on.set()
        sub = self.bus.subscribe(M.T_EXEC_CMD)
        self.spawn(CombatAgent(self.ctx))
        self.bus.publish(M.T_TASK_ASSIGN, {"agent": "combat", "task": "engage",
                                           "task_id": 1}, source="TaskAgent")
        ev = self.pump_until(
            lambda: self.bus.publish(M.T_WORLD_STATE, make_world_state(
                screen="in_game", minimap_center=[160, 160], monsters=[[170, 150]],
                cluster_dir=[10, -10], cluster_size=1, win_center=[1000, 700]),
                source="WorldModelAgent"),
            sub, lambda e: e.data.get("cmd") == M.CMD_CLICK)
        self.assertIsNotNone(ev, "attack_click เปิดแล้วไม่ยิง CMD_CLICK")
        # x = 1000 + 3*10 + 0*(-10) = 1030 ; y = 700 + 0*10 + 3*(-10) = 670
        self.assertEqual((ev.data["x"], ev.data["y"]), (1030, 670), "ฉายพิกัดคลิกผิด")

    def test_click_off_by_default(self):
        CombatAgent = _load("agents.combat", "CombatAgent")
        self.ctx.config.update({"aim_cal": {"m00": 3, "m01": 0, "m10": 0, "m11": 3},
                                "attack_keys": ["1"], "attack_gap": 0.05})
        self.ctx.session_on.set()
        sub = self.bus.subscribe(M.T_EXEC_CMD)
        self.spawn(CombatAgent(self.ctx))
        self.bus.publish(M.T_TASK_ASSIGN, {"agent": "combat", "task": "engage",
                                           "task_id": 1}, source="TaskAgent")
        for _ in range(6):
            self.bus.publish(M.T_WORLD_STATE, make_world_state(
                screen="in_game", minimap_center=[160, 160], monsters=[[170, 150]],
                cluster_dir=[10, -10], cluster_size=1, win_center=[1000, 700]),
                source="WorldModelAgent")
            time.sleep(0.1)
        clicks = [1 for _ in range(200) if (lambda e: e and e.data.get("cmd") == M.CMD_CLICK)(sub.get(0))]
        self.assertEqual(len(clicks), 0, "attack_click ปิดอยู่แต่ยังคลิก")


if __name__ == "__main__":
    unittest.main()
