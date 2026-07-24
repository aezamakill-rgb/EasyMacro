"""โครงพื้นฐานของทุก Agent + Context ของกลางทั้งระบบ"""
import threading
import time
import traceback

from . import messages as M
from .bus import EventBus


class Context:
    """ของกลางที่ทุก agent ใช้ร่วมกัน — ส่งเข้า constructor ของทุกตัว: Agent(ctx)"""

    def __init__(self, config=None, dry_run=True, log_dir=None):
        self.bus = EventBus()
        self.halt = threading.Event()        # ธงหยุดฉุกเฉิน — Safety ตั้ง / Execution เช็คก่อนทำทุกคำสั่ง
        self.session_on = threading.Event()  # ธง "บอทกำลังทำงาน" — เคลียร์แล้วทุกตัวพักเฉยๆ
        self.dry_run = dry_run               # True = ห้ามแตะเม้าส์/คีย์บอร์ดจริง (จำลอง+ประกาศอย่างเดียว)
        self.config = dict(config or {})
        self.log_dir = log_dir
        self.started_ts = time.time()


class BaseAgent(threading.Thread):
    """เธรดวนลูป: ดึง event จากคิวตัวเอง -> on_event, ครบคาบ -> on_tick

    subclass กำหนด SUBSCRIPTIONS (tuple ของ topic pattern) และ override
    on_start / on_event(ev) / on_tick / on_stop ตามหน้าที่ตัวเอง
    ทุก hook ถูกครอบ try/except — พังแล้วประกาศ agent.error แต่เธรดไม่ตาย
    """

    TICK = 0.2                # คาบเรียก on_tick (วินาที)
    SUBSCRIPTIONS = ()        # topic patterns ที่ฟัง (ว่าง = ไม่ฟังอะไร เป็นผู้ผลิตล้วน)
    MAX_EVENTS_PER_LOOP = 60  # กัน event ท่วมจน on_tick ไม่ได้ทำงาน

    def __init__(self, ctx, name=None):
        super().__init__(daemon=True, name=name or self.__class__.__name__)
        self.ctx = ctx
        self.bus = ctx.bus
        self._stop_ev = threading.Event()
        self.sub = self.bus.subscribe(*self.SUBSCRIPTIONS) if self.SUBSCRIPTIONS else None

    # ---- ให้ subclass override ----
    def on_start(self):
        pass

    def on_event(self, ev):
        pass

    def on_tick(self):
        pass

    def on_stop(self):
        pass

    # ---- เครื่องมือ ----
    def publish(self, topic, **data):
        self.bus.publish(topic, data, source=self.name)

    def log(self, msg):
        self.publish(M.T_AGENT_LOG, agent=self.name, msg=str(msg))

    # ---- ลูปหลัก ----
    def run(self):
        self._safe(self.on_start)
        last_tick = 0.0
        last_hb = 0.0
        while not self._stop_ev.is_set():
            handled = 0
            if self.sub is not None:
                while handled < self.MAX_EVENTS_PER_LOOP:
                    ev = self.sub.get(timeout=0.03 if handled == 0 else 0)
                    if ev is None:
                        break
                    self._safe(self.on_event, ev)
                    handled += 1
            else:
                time.sleep(0.03)
            now = time.monotonic()
            if now - last_tick >= self.TICK:
                last_tick = now
                self._safe(self.on_tick)
            if now - last_hb >= 2.0:
                last_hb = now
                self.publish(M.T_AGENT_HEARTBEAT, agent=self.name)
        self._safe(self.on_stop)

    def stop(self):
        self._stop_ev.set()

    def _safe(self, fn, *a):
        try:
            fn(*a)
        except Exception as e:  # ห้ามให้เธรด agent ตายเพราะ error เดียว
            try:
                self.publish(M.T_AGENT_ERROR, agent=self.name,
                             error=str(e) or type(e).__name__,
                             trace=traceback.format_exc()[-1500:])
            except Exception:
                pass
            time.sleep(0.3)  # กัน error วนรัวจนกิน CPU
