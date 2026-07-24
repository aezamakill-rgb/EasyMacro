"""SafetyAgent — ยามเฝ้าระวัง: ฟังทุก topic ตรวจความผิดปกติ สั่งหยุดฉุกเฉินทั้งระบบ

กติกา (เช็คทุก tick เมื่อ session_on):
  1) perception เงียบเกิน perception_stale_sec (หลังเคยเห็นครั้งแรก) -> stop
  2) ตายครบ deaths_stop ครั้งใน deaths_window_sec -> stop
  3) exec.applied ถี่เกิน exec_rate_limit/วินาที ต่อเนื่อง >3s -> stop
  4) heartbeat agent ใดหาย >10s (หลังเคยเห็น) -> alert warn / ตัวสำคัญ -> stop
  5) agent.error เกิน 10 ครั้งใน 60s -> alert critical
ทุก stop: ctx.halt.set() ก่อนเสมอ -> ประกาศ safety.stop -> แจ้ง Discord (ถ้าตั้ง notify_url)
"""
import time
from collections import deque

from . import messages as M
from .base import BaseAgent

HB_STALE_SEC = 10.0        # heartbeat เงียบเกินนี้ = agent หาย
RATE_WINDOW_SEC = 3.0      # หน้าต่างนับอัตรา exec.applied
RATE_OVER_SEC = 3.0        # เกิน limit ต่อเนื่องนานเท่านี้ค่อยหยุด
ERR_WINDOW_SEC = 60.0      # หน้าต่างนับ agent.error
ERR_MAX = 10               # error เกินนี้ใน 60s = ผิดปกติ
CRITICAL_AGENTS = ("ExecutionAgent", "PerceptionAgent")  # หายแล้วต้องหยุดทันที


class SafetyAgent(BaseAgent):
    SUBSCRIPTIONS = ("*",)
    TICK = 0.5

    def __init__(self, ctx):
        super().__init__(ctx)
        self._stopped = False          # กันสั่ง stop ซ้ำ (ทำครั้งเดียวต่อ session)
        self._perc_ts = None           # เวลา perception ล่าสุด (None = ยังไม่เคยเห็น)
        self._hb = {}                  # agent -> เวลา heartbeat ล่าสุด
        self._hb_alerted = set()       # agent ที่เตือนไปแล้ว (กันเตือนรัวทุก tick)
        self._deaths = deque()         # timestamp การตาย
        self._exec_ts = deque()        # timestamp ของ exec.applied (หน้าต่าง 3s)
        self._rate_over_since = None   # เริ่มเกิน rate limit ตั้งแต่เมื่อไหร่
        self._errors = deque()         # timestamp ของ agent.error (หน้าต่าง 60s)
        self._err_alert_ts = 0.0       # ครั้งล่าสุดที่เตือน error ถี่ (throttle)
        self._listener = None          # pynput listener ของ panic key

    # ---------------- panic key ----------------
    def on_start(self):
        key = str(self.ctx.config.get("panic_key") or "").strip().lower()
        if not key or self.ctx.config.get("no_panic_listener"):
            return
        try:
            from pynput import keyboard  # lazy — โหมดเทส/dry ไม่บังคับติดตั้ง

            def _on_press(k):
                try:
                    name = getattr(k, "name", None) or getattr(k, "char", None) or ""
                    if str(name).strip().lower() == key:  # เทียบชื่อปุ่มแบบหลวม
                        self._stop_all("panic key")
                except Exception:
                    pass

            self._listener = keyboard.Listener(on_press=_on_press)
            self._listener.start()
            self.log(f"panic key พร้อม: {key}")
        except Exception as e:
            self._listener = None
            self.log(f"ตั้ง panic listener ไม่ได้: {e}")

    def on_stop(self):
        try:
            if self._listener is not None:
                self._listener.stop()
        except Exception:
            pass
        self._listener = None

    # ---------------- เก็บข้อมูลจาก event ที่ไหลผ่าน ----------------
    def on_event(self, ev):
        # stamp เวลารับด้วย monotonic เอง (ไม่ใช้ ev.ts ที่เป็น wall clock —
        # นาฬิกาเครื่องกระโดดจาก NTP sync จะทำ false stop)
        t, now = ev.topic, time.monotonic()
        if t.startswith("perception."):
            self._perc_ts = now
        elif t == M.T_AGENT_HEARTBEAT:
            name = ev.data.get("agent")
            if name:
                self._hb[name] = now
                self._hb_alerted.discard(name)  # กลับมาแล้ว เตือนใหม่ได้รอบหน้า
        elif t == M.T_WORLD_EVENT:
            if ev.data.get("kind") == "death":
                self._deaths.append(now)
        elif t == M.T_EXEC_APPLIED:
            self._exec_ts.append(now)
        elif t == M.T_AGENT_ERROR:
            self._errors.append(now)
        elif t == M.T_SESSION and ev.data.get("action") == "start":
            self._reset_session()  # session ใหม่ = ล้างตัวนับ + ปลดล็อก stop

    def _reset_session(self):
        self._stopped = False
        self._perc_ts = None       # เริ่มนับความสดใหม่หลังเห็นเฟรมแรกของ session
        self._deaths.clear()
        self._exec_ts.clear()
        self._errors.clear()
        self._rate_over_since = None
        self._hb_alerted.clear()
        self._err_alert_ts = 0.0

    # ---------------- ตรวจกติกาทุก tick ----------------
    def on_tick(self):
        now = time.monotonic()  # แกนเวลาเดียวกับที่ stamp ใน on_event
        cfg = self.ctx.config
        # ตัดข้อมูลเก่าพ้นหน้าต่างทิ้ง (sliding window)
        death_win = float(cfg.get("deaths_window_sec", 600))
        while self._deaths and now - self._deaths[0] > death_win:
            self._deaths.popleft()
        while self._exec_ts and now - self._exec_ts[0] > RATE_WINDOW_SEC:
            self._exec_ts.popleft()
        while self._errors and now - self._errors[0] > ERR_WINDOW_SEC:
            self._errors.popleft()

        if not self.ctx.session_on.is_set():
            self._rate_over_since = None  # ไม่มี session = ไม่นับต่อเนื่อง
            return

        # 1) perception เงียบ (เริ่มนับหลังเคยเห็นครั้งแรก)
        stale = float(cfg.get("perception_stale_sec", 6.0))
        if self._perc_ts is not None and now - self._perc_ts > stale:
            self._stop_all("perception หาย")

        # 2) ตายถี่ผิดปกติ
        if len(self._deaths) >= int(cfg.get("deaths_stop", 3)):
            self._stop_all("ตายถี่ผิดปกติ")

        # 3) exec.applied ถี่เกิน limit ต่อเนื่อง >3s
        rate = len(self._exec_ts) / RATE_WINDOW_SEC
        if rate > float(cfg.get("exec_rate_limit", 15.0)):
            if self._rate_over_since is None:
                self._rate_over_since = now
            elif now - self._rate_over_since > RATE_OVER_SEC:
                self._stop_all("คำสั่งถี่ผิดปกติ")
        else:
            self._rate_over_since = None

        # 4) heartbeat หาย (หลังเคยเห็น)
        for name, ts in list(self._hb.items()):
            if name == self.name or now - ts <= HB_STALE_SEC:
                continue
            if name not in self._hb_alerted:
                self._hb_alerted.add(name)
                self._alert("heartbeat", "warn", f"{name} เงียบเกิน {HB_STALE_SEC:.0f}s")
            if name in CRITICAL_AGENTS:
                self._stop_all(f"{name} หยุดตอบสนอง")

        # 5) agent.error ถี่ผิดปกติ
        if len(self._errors) > ERR_MAX and now - self._err_alert_ts > ERR_WINDOW_SEC:
            self._err_alert_ts = now
            self._alert("agent_error", "critical",
                        f"error {len(self._errors)} ครั้งใน {ERR_WINDOW_SEC:.0f}s")

    # ---------------- เครื่องมือ ----------------
    def _alert(self, rule, severity, detail):
        self.publish(M.T_SAFETY_ALERT, rule=rule, severity=severity, detail=detail)
        self.log(f"[{severity}] {rule}: {detail}")

    def _stop_all(self, reason):
        """หยุดฉุกเฉินทั้งระบบ — ตั้ง halt ก่อนเสมอ แล้วค่อยประกาศ/แจ้งเตือน (ทำครั้งเดียว)"""
        if self._stopped:
            return
        self._stopped = True
        self.ctx.halt.set()
        self.publish(M.T_SAFETY_STOP, reason=reason)
        self.log(f"หยุดฉุกเฉิน: {reason}")
        self._notify_discord(reason)

    def _notify_discord(self, reason):
        url = str(self.ctx.config.get("notify_url") or "").strip()
        if not url:
            return
        try:
            import json
            import urllib.request  # stdlib — lazy กันช้าตอน import โมดูล
            body = json.dumps(
                {"content": f"[EasyMacro] หยุดฉุกเฉิน: {reason}"}).encode("utf-8")
            req = urllib.request.Request(
                url, data=body,
                headers={"Content-Type": "application/json", "User-Agent": "EasyMacro"})
            urllib.request.urlopen(req, timeout=5).close()
        except Exception:
            pass  # แจ้งเตือนล้มเหลวห้ามทำให้ระบบพัง
