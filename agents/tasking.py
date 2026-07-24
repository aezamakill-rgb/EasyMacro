"""TaskAgent — คนแจกงาน: แปลง plan.goal เป็น task.assign รายตัว (navigation/combat/economy)

กติกา: goal ใหม่ = แจกงานชุดใหม่ทับของเดิมทันที (preempt), goal ซ้ำ = เงียบ,
safety.stop = สั่ง idle/hold/pause ทุกตัวทันที  task_id นับเพิ่มทีละ 1 ต่อ assignment
"""
from . import messages as M
from .base import BaseAgent

# ตารางแปลง goal -> งานราย agent (docs/AGENT_ARCHITECTURE.md ข้อ 5)
GOAL_TASKS = {
    M.GOAL_FARM:   {"navigation": "seek_cluster", "combat": "engage", "economy": "monitor"},
    M.GOAL_FLEE:   {"navigation": "retreat",      "combat": "hold",   "economy": "monitor"},
    M.GOAL_TRAVEL: {"navigation": "travel",       "combat": "hold",   "economy": "monitor"},
    M.GOAL_REVIVE: {"navigation": "revive",       "combat": "hold",   "economy": "pause"},
    M.GOAL_IDLE:   {"navigation": "idle",         "combat": "hold",   "economy": "pause"},
    M.GOAL_STOP:   {"navigation": "idle",         "combat": "hold",   "economy": "pause"},
}

_AGENTS = ("navigation", "combat", "economy")


class TaskAgent(BaseAgent):
    SUBSCRIPTIONS = (M.T_PLAN_GOAL, M.T_TASK_STATUS, M.T_SAFETY_STOP)
    TICK = 0.5

    def __init__(self, ctx, name=None):
        super().__init__(ctx, name)
        self._goal = None        # goal ปัจจุบันที่แจกงานไปแล้ว
        self._task_id = 0        # นับเพิ่มทีละ 1 ต่อ assignment
        self._assigned = False   # เคยแจกงานแล้วหรือยัง (goal แรกต้องแจกเสมอแม้ซ้ำ None ไม่ได้)
        self.last_status = {}    # agent -> payload task.status ล่าสุด (เผื่อ debug/learning ดึงดู)

    # ---- รับ event ----
    def on_event(self, ev):
        if ev.topic == M.T_SAFETY_STOP:
            # หยุดฉุกเฉิน — สั่ง idle/hold/pause ทับของเดิมทุกตัวทันที
            self._goal = M.GOAL_STOP
            self._assign(M.GOAL_STOP, {"reason": ev.data.get("reason", "")})
        elif ev.topic == M.T_PLAN_GOAL:
            goal = ev.data.get("goal")
            if goal not in GOAL_TASKS:
                return
            if self.ctx.halt.is_set() and goal not in (M.GOAL_IDLE, M.GOAL_STOP):
                return  # halt อยู่ — ไม่แจกงานลุย (Safety สั่งหยุดไปแล้ว)
            if goal != self._goal or not self._assigned:
                self._goal = goal
                self._assign(goal, ev.data.get("params") or {})
            # goal เดิมซ้ำ (reaffirm) — เงียบ ไม่แจกซ้ำ
        elif ev.topic == M.T_TASK_STATUS:
            d = ev.data
            agent = d.get("agent")
            if agent:
                self.last_status[agent] = dict(d)
            if d.get("status") == "failed":
                self.log(f"task {d.get('task_id')} ของ {agent} ล้มเหลว: {d.get('detail', '')}")

    # ---- แจกงานครบ 3 ตัวตาม goal ----
    def _assign(self, goal, params):
        tasks = GOAL_TASKS[goal]
        for agent in _AGENTS:
            self._task_id += 1
            self.publish(M.T_TASK_ASSIGN, agent=agent, task=tasks[agent],
                         task_id=self._task_id, params=dict(params))
        self._assigned = True
        self.log(f"goal {goal} -> " + ", ".join(f"{a}:{tasks[a]}" for a in _AGENTS))
