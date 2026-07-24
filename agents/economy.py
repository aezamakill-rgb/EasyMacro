"""EconomyAgent — ผู้ดูแลทรัพยากรตัวละคร (v0: กติกายา HP/MP)

ฟัง task.assign (agent=="economy") สลับโหมด monitor/pause
โหมด monitor: เช็คกติกายาใน config["heal"] ทุก tick — หลอดต่ำกว่าเกณฑ์ + พ้นคูลดาวน์
→ ส่ง exec.command TAP ให้ Execution กด (ตัวนี้ไม่แตะอุปกรณ์เอง)
pure python — ไม่ใช้ไลบรารีเกม
"""
import time

from . import messages as M
from .base import BaseAgent


class EconomyAgent(BaseAgent):
    SUBSCRIPTIONS = (M.T_TASK_ASSIGN, M.T_WORLD_STATE)
    TICK = 0.2

    def __init__(self, ctx):
        super().__init__(ctx)
        self.mode = "pause"       # "monitor" | "pause"
        self.task_id = None
        self.state = {}           # world.state ล่าสุด
        self._last_press = {}     # index กติกา -> เวลากดล่าสุด (monotonic)
        self.stats = {}           # สถิติใช้ยาต่อ session เช่น {"hp": 3, "mp": 1, "total": 4}
        self._was_on = False      # จับจังหวะ session เริ่มใหม่ -> ล้างสถิติ/คูลดาวน์

    # ---- รับงาน / รับ state ----
    def on_event(self, ev):
        if ev.topic == M.T_WORLD_STATE:
            self.state = ev.data or {}
            return
        if ev.topic == M.T_TASK_ASSIGN:
            d = ev.data or {}
            if d.get("agent") != "economy":
                return
            # โหมดที่รู้จักมีแค่ monitor — อย่างอื่นถือเป็น pause ทั้งหมด
            self.mode = "monitor" if d.get("task") == "monitor" else "pause"
            self.task_id = d.get("task_id")
            self.publish(M.T_TASK_STATUS, task_id=self.task_id, agent="economy",
                         status="started", detail=self.mode)

    # ---- เช็คกติกายาทุก tick ----
    def on_tick(self):
        on = self.ctx.session_on.is_set()
        if on and not self._was_on:  # session เริ่มใหม่ -> เริ่มนับสถิติใหม่
            self.stats = {}
            self._last_press = {}
        self._was_on = on
        if self.mode != "monitor" or not on or self.ctx.halt.is_set():
            return
        now = time.monotonic()
        for i, rule in enumerate(self.ctx.config.get("heal") or []):
            if self.ctx.halt.is_set():
                break
            try:
                bar = rule.get("bar", "hp")            # "hp" | "mp"
                val = self.state.get(bar)              # 0..1 | None
                if val is None:
                    continue
                if val * 100.0 >= float(rule.get("pct", 40)):
                    continue                           # ยังไม่ต่ำกว่าเกณฑ์
                if now - self._last_press.get(i, -1e9) < float(rule.get("cd", 1.0)):
                    continue                           # ยังไม่พ้นคูลดาวน์
                key = str(rule.get("key", "")).strip()
                if not key:
                    continue
                self._last_press[i] = now
                self.publish(M.T_EXEC_CMD, cmd=M.CMD_TAP, key=key)
                self.stats[bar] = self.stats.get(bar, 0) + 1
                self.stats["total"] = self.stats.get("total", 0) + 1
                self.publish(M.T_LEARN_METRIC, name="potion_use", value=1, bar=bar)
            except Exception:
                continue  # กติกาเสีย 1 อัน ไม่ล้มทั้งลูป

    # ---- อนาคต (Economy เต็มรูป — ยังไม่ทำใน v0) ----
    # TODO: ซื้อยาจาก NPC อัตโนมัติเมื่อยาในกระเป๋าใกล้หมด
    def buy_potions(self):
        pass

    # TODO: ซ่อมของเมื่อความทนทานต่ำ
    def repair_gear(self):
        pass

    # TODO: จัดกระเป๋า/ทิ้งของไม่ใช้เมื่อกระเป๋าเต็ม
    def manage_inventory(self):
        pass

    # TODO: ฝากของ/เงินเข้าคลังเมื่อเกินเกณฑ์
    def deposit_storage(self):
        pass
