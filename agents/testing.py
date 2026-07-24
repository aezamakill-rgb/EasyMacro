"""ตาปลอมสำหรับเทส/selftest — FakePerceptionAgent + สถานการณ์จำลอง + wait_for()

ไม่แตะจอ/เกม/เน็ต ใช้ stdlib ล้วน — รันบนเครื่องเปล่าได้ (headless)
สถานการณ์มาตรฐานตาม docs/AGENT_ARCHITECTURE.md ข้อ 8
(ภาพมินิแมพสมมุติ 320x320 กึ่งกลาง [160,160])
"""
import time

from . import messages as M
from .base import BaseAgent

MM_SIZE = [320, 320]      # ขนาดภาพมินิแมพสมมุติ
MM_CENTER = [160, 160]    # ตำแหน่งตัวเราในภาพ
RESPAWN_XY = [1260, 700]  # พิกัดจอจริงของปุ่มเกิดใหม่ (ฉากตาย)

# มอนกอง 4 จุดแถว [200,130] — ห่างกัน <=10px ให้เป็นกลุ่มเดียว
# centroid กลุ่ม ~[192.75,133.75] ระยะจากตัวเรา ~42px: ใกล้กว่า engage_range (45)
# ให้ Combat เริ่มตี แต่ไกลกว่า reach_px (12) ให้ Navigation ต้องเดินเข้าหา
FARM_DOTS = [[190, 132], [195, 130], [190, 137], [196, 136]]


def _mm(dots, player=MM_CENTER, boss=None, shift=(0, 0)):
    """ประกอบ payload perception.minimap ตามสัญญาใน messages.py"""
    return (M.T_PERC_MINIMAP, {
        "player": list(player) if player else None,
        "dots": [list(d) for d in dots],
        "boss": list(boss) if boss else None,
        "shift": list(shift) if shift is not None else None,
        "size": list(MM_SIZE),
    })


def _frame(dots, hp, mp, screen="in_game", respawn=None):
    """ชุด event ครบ 1 เฟรม: minimap + vitals + screen"""
    return [
        _mm(dots),
        (M.T_PERC_VITALS, {"hp": hp, "mp": mp}),
        (M.T_PERC_SCREEN, {"screen": screen, "respawn_xy": respawn}),
    ]


# ---------------- สถานการณ์มาตรฐาน (รับ t วินาทีตั้งแต่เริ่ม) ----------------

def scn_farm(t):
    """in_game มอนกอง 4 จุด hp .85 mp .7"""
    return _frame(FARM_DOTS, 0.85, 0.7)


def scn_farm_then_death(t):
    """ฟาร์ม-ตาย-ฟื้น วนรอบละ 10 วิ: ตายช่วง 4<=tc<7 ของทุกรอบ (ครั้งแรกยัง t=4 เท่าเดิม)
    ปุ่มเกิดใหม่โผล่ มินิแมพไม่มีมอน — ไว้เทสตายซ้ำหลายรอบ/death cooldown"""
    tc = t % 10.0
    if 4.0 <= tc < 7.0:
        return _frame([], None, None, screen="dead", respawn=list(RESPAWN_XY))
    return scn_farm(t)


def scn_low_hp(t):
    """เหมือน farm แต่เลือดใกล้หมด (ไว้เทส FLEE)"""
    return _frame(FARM_DOTS, 0.15, 0.7)


def scn_low_hp_recover(t):
    """เลือดต่ำช่วงแรก (t<3) แล้วฟื้นเป็น .8 — ไว้เทส FLEE hysteresis (เข้า-ออกโหมดหนี)"""
    return _frame(FARM_DOTS, 0.15 if t < 3.0 else 0.8, 0.7)


def scn_empty(t):
    """in_game ไม่มีมอนเลย"""
    return _frame([], 0.85, 0.7)


def scn_farm_level(t):
    """เหมือน farm แต่แนบ perception.level (เลเวล 10 conf .9) ต่อท้ายทุกเฟรม

    ใช้เทส E2E เฟสปั้นตัว: Perception ปลอมป้อนเลเวลให้ Progression เห็น
    (scn_farm คืน list ใหม่ทุกครั้ง จึง append ได้ ไม่กระทบสถานการณ์เดิม)"""
    evs = scn_farm(t)
    evs.append((M.T_PERC_LEVEL, {"level": 10, "conf": 0.9}))
    return evs


SCENARIOS = {
    "farm": scn_farm,
    "farm_then_death": scn_farm_then_death,
    "low_hp": scn_low_hp,
    "low_hp_recover": scn_low_hp_recover,
    "empty": scn_empty,
    "farm_level": scn_farm_level,
}


class FakePerceptionAgent(BaseAgent):
    """แทน PerceptionAgent จริงในโหมด selftest/เทส — ชื่อบนบัสต้องเป็น "PerceptionAgent"
    (Safety เฝ้า heartbeat ชื่อนี้)

    scenario: str ชื่อใน SCENARIOS หรือ callable(t_sec) -> [(topic, data_dict), ...]
    ประกาศชุด event ทุก tick เฉพาะตอน session_on — t นับจากตอนเริ่มประกาศครั้งแรก
    """

    TICK = 0.15
    SUBSCRIPTIONS = ()  # ผู้ผลิตล้วน ไม่ฟังอะไร

    def __init__(self, ctx, scenario="farm", name="PerceptionAgent"):
        super().__init__(ctx, name=name)
        if callable(scenario):
            self._scn = scenario
        else:
            if scenario not in SCENARIOS:
                raise ValueError(f"ไม่รู้จักสถานการณ์: {scenario!r} (มี: {', '.join(SCENARIOS)})")
            self._scn = SCENARIOS[scenario]
        self._t0 = None  # เวลาตั้งต้นสถานการณ์ (เริ่มนับตอน session_on ติด)

    def on_tick(self):
        if not self.ctx.session_on.is_set():
            self._t0 = None  # session หลุด -> รอบหน้าเริ่มสถานการณ์ใหม่
            return
        if self._t0 is None:
            self._t0 = time.monotonic()
        t = time.monotonic() - self._t0
        for topic, data in (self._scn(t) or []):
            self.publish(topic, **data)


def wait_for(sub, predicate, timeout=5.0):
    """วนดึง event จาก Subscription จนเจอตัวที่ predicate(ev) เป็นจริง

    คืน ev ที่เจอ หรือ None เมื่อหมดเวลา (ดึงทีละสั้นๆ ไม่ block ยาว)"""
    deadline = time.monotonic() + timeout
    while True:
        left = deadline - time.monotonic()
        if left <= 0:
            return None
        ev = sub.get(timeout=min(0.1, left))
        if ev is not None and predicate(ev):
            return ev
