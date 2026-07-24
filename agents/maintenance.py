"""MaintenanceAgent — ผู้ดูแลตัวละคร (อัพสกิล/สเตต/จัดกระเป๋าอัตโนมัติ)

ฟัง maintenance.request (skill/stat) + world.state
maint_on=False (ดีฟอลต์) -> ไม่ทำอะไร แค่ heartbeat (ปลอดภัยไว้ก่อน)
ทำงานเฉพาะตอน in_game + session เปิด + ไม่ halt เท่านั้น
กดปุ่มผ่าน exec.command TAP เท่านั้น (ไม่แตะอุปกรณ์เอง) — pure python ไม่ใช้ไลบรารีเกม
"""
import time

from . import messages as M
from .base import BaseAgent


class MaintenanceAgent(BaseAgent):
    SUBSCRIPTIONS = (M.T_MAINT_REQUEST, M.T_WORLD_STATE)
    TICK = 0.3

    TAP_GAP = 0.15     # หน่วงระหว่างกดปุ่มในชุดเดียวกัน (วินาที)
    DEBOUNCE = 3.0     # กันสั่งงานชนิดเดิมซ้ำถี่เกิน / กันทับซ้อน (วินาที)

    def __init__(self, ctx):
        super().__init__(ctx)
        self.state = {}        # world.state ล่าสุด
        self._last = {}        # task type -> เวลาเริ่มทำล่าสุด (monotonic) กัน debounce/ทับซ้อน
        self._last_inv = 0.0   # เวลาจัดกระเป๋าล่าสุด (monotonic)
        self._was_on = False   # จับจังหวะ session เริ่มใหม่ -> รีเซ็ตตัวจับเวลา

    # ---- ปุ่มของแต่ละงานจาก config ----
    def _keys_for(self, task):
        cfg = self.ctx.config
        if task == "skill":
            raw = cfg.get("maint_skill_keys")
        elif task == "stat":
            raw = cfg.get("maint_stat_keys")
        elif task == "inventory":
            raw = cfg.get("maint_inv_keys")
        else:
            return []
        return [k for k in (str(x).strip() for x in (raw or [])) if k]  # ตัดปุ่มว่างทิ้ง

    # ---- ทำงานได้ไหม: เปิดใช้ + in_game + session เปิด + ไม่ halt ----
    def _can_act(self):
        if not self.ctx.config.get("maint_on"):
            return False
        if self.ctx.halt.is_set() or not self.ctx.session_on.is_set():
            return False
        return self.state.get("screen") == "in_game"

    # ---- รับ state / รับคำขอ ----
    def on_event(self, ev):
        if ev.topic == M.T_WORLD_STATE:
            self.state = ev.data or {}
            return
        if ev.topic == M.T_MAINT_REQUEST:
            d = ev.data or {}
            task = d.get("task")
            if task in ("skill", "stat"):   # inventory เป็นงานตามรอบเวลา (on_tick) ไม่รับผ่าน request
                self._do_task(task, d.get("reason", ""))

    # ---- จัดกระเป๋าตามรอบเวลา ----
    def on_tick(self):
        on = self.ctx.session_on.is_set()
        if on and not self._was_on:   # session เริ่มใหม่ -> เริ่มนับเวลาใหม่ (ไม่ยิงทันที)
            self._last = {}
            self._last_inv = time.monotonic()
        self._was_on = on
        if not self._can_act():
            return
        try:
            every = float(self.ctx.config.get("maint_inv_every_sec") or 300)
        except (TypeError, ValueError):
            every = 300.0
        if every <= 0:
            return
        if time.monotonic() - self._last_inv >= every and self._keys_for("inventory"):
            self._do_task("inventory", "periodic")

    # ---- กดชุดปุ่มของงาน 1 ชนิด แล้วประกาศ done ----
    def _do_task(self, task, reason):
        if not self._can_act():
            return
        keys = self._keys_for(task)
        if not keys:            # ไม่มีปุ่ม = ไม่ยิงอะไร
            return
        now = time.monotonic()
        # debounce/กันทับซ้อน: ชนิดเดิมเพิ่งเริ่มทำไปในช่วง DEBOUNCE -> ข้ามคำขอใหม่
        if now - self._last.get(task, -1e9) < self.DEBOUNCE:
            return
        self._last[task] = now
        if task == "inventory":
            self._last_inv = now
        pressed = self._tap_sequence(keys)
        ok = pressed == len(keys)
        detail = "%s x%d%s" % (task, pressed, "" if ok else " (หยุดกลางคัน)")
        self.publish(M.T_MAINT_DONE, task=task, ok=ok, detail=detail)

    # ---- ยิง CMD_TAP ทีละปุ่ม คั่นด้วย TAP_GAP (เช็ค stop/halt ระหว่างทาง) ----
    def _tap_sequence(self, keys):
        n = 0
        last = len(keys) - 1
        for i, k in enumerate(keys):
            if self._stop_ev.is_set() or not self._can_act():
                break   # หยุด/halt/หลุด in_game กลางคัน -> เลิกยิงที่เหลือ
            self.publish(M.T_EXEC_CMD, cmd=M.CMD_TAP, key=k)
            n += 1
            if i < last:
                time.sleep(self.TAP_GAP)   # หน่วงสั้นๆ กันปุ่มชนกัน
        return n

    # ---- อนาคต (ยังไม่ทำใน v0) ----
    # TODO: เปิดร้านค้า NPC ซื้อยา/ของใช้อัตโนมัติเมื่อใกล้หมด
    def _open_shop(self):
        pass

    # TODO: ซ่อมอุปกรณ์เมื่อความทนทานต่ำ
    def _repair(self):
        pass
