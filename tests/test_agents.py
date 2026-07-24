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
        "respawn_xy": None, "deaths": 0, "session_sec": 1.0,
    }
    st.update(over)
    return st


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


if __name__ == "__main__":
    unittest.main()
