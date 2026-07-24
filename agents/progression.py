"""ProgressionAgent — ปั้นตัวละคร: อ่านเลเวล -> ติดตาม band ตามโรดแมป -> สั่งเดินทาง

การไหล (ดู messages.py หัวข้อ Progression):
  Perception อ่านเลเวล (perception.level) -> ที่นี่ยืนยันเลเวล (กัน OCR กระพริบ)
  -> คำนวณ band ปัจจุบันจากโรดแมป -> band เปลี่ยน + band มี warp macro จริง
  -> need_travel=True -> Planning ออก GOAL_TRAVEL -> Navigation เล่น warp macro
  -> task.status done(travel) -> need_travel=False + event traveled -> กลับ FARM
  levelup -> (ถ้าเปิด maint) ขอ maintenance อัพสกิล/สเตต
  capped (เลเวลถึง cap หรือ band สุดท้ายเต็ม) -> event capped (ครั้งเดียว) -> Planning IDLE

pure python — ไม่แตะไลบรารีเกม; โรดแมป import แบบ lazy ใน on_start (dry/test รันบนเครื่องเปล่าได้)
"""
import os

from . import messages as M
from .base import BaseAgent


def _int(x, default):
    try:
        return int(x)
    except (TypeError, ValueError):
        return default


def _int_or_none(x):
    if x is None:
        return None
    try:
        return int(x)
    except (TypeError, ValueError):
        return None


def _fallback_band_for_level(bands, level):
    """สำรอง band_for_level เผื่อ import agents.roadmap ไม่ได้ — ยึดสัญญาเดียวกัน
    คืน index ของ band ที่ lo<=level<=hi; เกิน hi ตัวสุดท้าย=index สุดท้าย; ต่ำกว่า=0
    """
    if not bands:
        return 0
    if level is None:
        return 0
    for i, b in enumerate(bands):
        lv = (b.get("lv") if isinstance(b, dict) else None) or [0, 0]
        try:
            lo, hi = int(lv[0]), int(lv[1])
        except (TypeError, ValueError, IndexError):
            continue
        if lo <= level <= hi:
            return i
    last = bands[-1]
    lv = (last.get("lv") if isinstance(last, dict) else None) or [0, 0]
    try:
        if level > int(lv[1]):
            return len(bands) - 1
    except (TypeError, ValueError, IndexError):
        pass
    return 0


class ProgressionAgent(BaseAgent):
    # ฟัง: เลเวลจาก perception, world.state (เผื่ออนาคต), task.status (handshake เดินทาง), session
    SUBSCRIPTIONS = (M.T_PERC_LEVEL, M.T_WORLD_STATE, M.T_TASK_STATUS, M.T_SESSION)
    TICK = 0.5

    def __init__(self, ctx, name=None):
        super().__init__(ctx, name)
        # โรดแมป + ฟังก์ชันหา band (ตั้งใน on_start)
        self._bands = []
        self._bfl = _fallback_band_for_level
        # config ปั้นตัวละคร
        self._level_cap = 150
        self._manual_level = None
        self._maint_on = False
        # สถานะเลเวล (ยืนยันแล้ว) + ตัวกัน OCR กระพริบ
        self._level = None      # เลเวลที่ยืนยันจาก OCR (ค่าเดิมติดกัน 2 ครั้ง)
        self._pending = None    # ค่า OCR ดิบล่าสุดที่รอยืนยัน
        self._pending_n = 0     # อ่านค่าเดิมติดกันกี่ครั้ง
        # baseline สำหรับตรวจ transition
        self._eff_level = None  # เลเวลที่ใช้จริงล่าสุด (OCR หรือ manual)
        self._band_index = 0
        self._band = None
        self._established = False  # ตั้งฐานเลเวลแล้วหรือยัง (กันยิง event ตอนเพิ่งเริ่ม)
        # ธงเดินทาง / capped
        self._need_travel = False
        self._traveling = False
        self._capped = False
        self._capped_fired = False  # ยิง event capped ครั้งเดียว
        self._world = None          # world.state ล่าสุด (เก็บไว้เผื่ออนาคต)

    # ---------------- เริ่มงาน ----------------
    def on_start(self):
        cfg = self.ctx.config
        # อ่าน config แบบกันพลาด (เผื่อคีย์ยังไม่ครบ)
        self._level_cap = _int(cfg.get("level_cap"), 150)
        self._manual_level = _int_or_none(cfg.get("manual_level"))
        self._maint_on = bool(cfg.get("maint_on", False))
        # โหลดโรดแมป band (lazy import — pure helper, ไม่ใช่ไลบรารีเกม)
        try:
            from .roadmap import load_roadmap, band_for_level, default_roadmap
            self._bfl = band_for_level
            rf = cfg.get("roadmap_file")
            # มีไฟล์โรดแมปจริง = ใช้ไฟล์นั้นเป็นหลัก (แม้เป็น list ว่าง — เจตนาตั้งไว้อย่างนั้น
            # เช่น selftest เขียน [] ไว้ ต้อง hermetic ไม่ไปอ่านโรดแมปจริง/autogen)
            if rf and os.path.isfile(rf):
                bands = load_roadmap(rf)
            else:
                bands = default_roadmap()
            self._bands = list(bands or [])
            self.log(f"โหลดโรดแมป {len(self._bands)} band")
        except Exception as e:  # ไม่มี roadmap.py / ไฟล์เสีย = โหมดไม่มีโรดแมป (ไม่ล้มทั้งตัว)
            self._bands = []
            self._bfl = _fallback_band_for_level
            self.log(f"โหลดโรดแมปไม่ได้ ({e}) — โหมดไม่มีโรดแมป")

    # ---------------- รับ event ----------------
    def on_event(self, ev):
        t = ev.topic
        if t == M.T_PERC_LEVEL:
            self._ingest_level(ev.data or {})
        elif t == M.T_WORLD_STATE:
            self._world = ev.data  # เก็บไว้เฉยๆ (เผื่ออนาคตใช้ screen/สถานะโลก)
        elif t == M.T_TASK_STATUS:
            self._on_task_status(ev.data or {})
        elif t == M.T_SESSION:
            if (ev.data or {}).get("action") == "start":
                self._reset_cycle()  # ปั้นรอบใหม่ — ล้างสถานะสะสม

    # กัน OCR กระพริบ: ยอมรับค่าใหม่เมื่ออ่านค่าเดิมติดกัน 2 ครั้ง (conf>0.5)
    # [P2] ค่าใหม่ที่กระโดดไกลจากเลเวลเดิม (>10) ต้องยืนยัน >=4 ครั้ง กันอ่านเพี้ยนครั้งเดียวทำวาร์ปมั่ว
    def _ingest_level(self, d):
        lvl = d.get("level")
        try:
            conf = float(d.get("conf", 0.0))
        except (TypeError, ValueError):
            conf = 0.0
        if lvl is None or conf <= 0.5:
            return  # อ่านไม่ได้/มั่นใจต่ำ — ข้าม (ไม่รีเซ็ต pending)
        lvl = _int_or_none(lvl)
        if lvl is None:
            return
        if lvl == self._pending:
            self._pending_n += 1
        else:
            self._pending = lvl
            self._pending_n = 1
        # ค่าใกล้เดิม = ยืนยัน 2 ครั้งเหมือนเดิม; กระโดดไกล (>10) จากเลเวลที่ยืนยันไว้ = ต้อง 4 ครั้ง
        need = 2
        if self._level is not None and abs(lvl - self._level) > 10:
            need = 4
        if self._pending_n >= need:
            self._level = lvl  # ยืนยันแล้ว

    # travel handshake: nav รายงานงาน "travel" started/done
    def _on_task_status(self, d):
        if d.get("agent") != "navigation":
            return
        blob = f"{d.get('detail', '')} {d.get('task', '')}".lower()
        status = d.get("status")
        if "travel" not in blob:
            # [P4] nav เริ่มงานอื่นที่ไม่ใช่ travel = travel ถูก preempt แล้ว — ปลดธง _traveling ที่ค้าง
            if status == "started":
                self._traveling = False
            return
        if status == "started":
            self._traveling = True
        elif status == "done":
            self._need_travel = False
            self._traveling = False
            tm = self._band.get("map", "") if isinstance(self._band, dict) else ""
            self.publish(M.T_PROG_EVENT, kind="traveled", level=self._eff_level,
                         band_index=self._band_index, target_map=tm)

    def _reset_cycle(self):
        self._level = None
        self._pending = None
        self._pending_n = 0
        self._eff_level = None
        self._established = False
        self._band_index = 0
        self._band = None
        self._need_travel = False
        self._traveling = False
        self._capped = False
        self._capped_fired = False

    # ---------------- ทุก tick: คำนวณ band + ตรวจ transition + รายงาน state ----------------
    def on_tick(self):
        if self.ctx.halt.is_set():
            pass  # มารยาท: halt อยู่ก็ยังรายงาน state ต่อได้ (ไม่มีลูปยาว)
        bands = self._bands
        # เลเวลที่ใช้: OCR ยืนยันก่อน, ไม่มีเลยค่อยใช้ manual_level
        level = self._level if self._level is not None else self._manual_level
        # หา band ปัจจุบัน
        if bands:
            if level is not None:
                band_index, band = self._lookup_band(bands, level)
            elif self._established:
                band_index = self._band_index  # ไม่รู้เลเวลชั่วคราว → คงเดิม (กัน band ตกไป 0)
                band = bands[band_index] if 0 <= band_index < len(bands) else bands[0]
            else:
                band_index, band = 0, bands[0]
        else:
            band_index, band = 0, None

        self._detect_transitions(level, band_index, band, bands)

        # อัปเดต baseline หลังตรวจ transition แล้ว
        self._band_index = band_index
        self._band = band
        if level is not None:
            self._eff_level = level

        target_map = band.get("map", "") if isinstance(band, dict) else ""
        self.publish(M.T_PROG_STATE, level=level, band_index=band_index, band=band,
                     need_travel=self._need_travel, traveling=self._traveling,
                     capped=self._capped, target_map=target_map)

    def _lookup_band(self, bands, level):
        """เรียก band_for_level แล้วปรับผลเป็น (index:int, band:dict|None)

        รองรับทั้งรูปที่คืน index (int) และรูปที่คืน (index, band) — ต่าง subagent
        อาจให้สัญญาต่างกัน; ปรับ index ให้อยู่ในช่วง 0..len-1 เสมอ
        """
        try:
            res = self._bfl(bands, level)
        except Exception:
            res = 0
        if isinstance(res, (tuple, list)) and len(res) == 2:
            idx, band = res
        else:
            idx, band = res, None
        try:
            idx = int(idx)
        except (TypeError, ValueError):
            idx = 0
        if bands:
            idx = max(0, min(idx, len(bands) - 1))
        else:
            idx = 0
        if not isinstance(band, dict):
            band = bands[idx] if 0 <= idx < len(bands) else None
        return idx, band

    def _detect_transitions(self, level, band_index, band, bands):
        # ครั้งแรกที่รู้เลเวล — ตั้งฐานเงียบๆ (ไม่ยิง levelup/band_change) แต่เช็ค capped ได้
        if not self._established:
            if level is not None:
                self._established = True
                self._eff_level = level
                self._band_index = band_index
                self._band = band
                # [P3] baseline: ประเมิน need_travel ของ band เริ่มต้นด้วย
                # (band มี warp_macro เป็นไฟล์จริง = ต้องเดินทางแม้เป็น band แรกที่เจอ)
                wm = band.get("warp_macro") if isinstance(band, dict) else None
                self._need_travel = bool(wm and os.path.isfile(str(wm)))
                self._check_capped(level, band_index, band, bands)
            return
        # เลเวลเพิ่มขึ้น -> levelup (+ ขอ maintenance ถ้าเปิด)
        if level is not None and self._eff_level is not None and level > self._eff_level:
            self.publish(M.T_PROG_EVENT, kind="levelup", level=level, band_index=band_index)
            if self._maint_on:
                self.publish(M.T_MAINT_REQUEST, task="skill", reason="levelup")
                self.publish(M.T_MAINT_REQUEST, task="stat", reason="levelup")
        # band เปลี่ยน -> band_change; band ใหม่มี warp macro จริง = ต้องเดินทาง
        if band_index != self._band_index:
            tm = band.get("map", "") if isinstance(band, dict) else ""
            self.publish(M.T_PROG_EVENT, kind="band_change", level=level,
                         band_index=band_index, target_map=tm)
            wm = band.get("warp_macro") if isinstance(band, dict) else None
            self._need_travel = bool(wm and os.path.isfile(str(wm)))
        # capped
        self._check_capped(level, band_index, band, bands)

    def _check_capped(self, level, band_index, band, bands):
        # [P1] capped state = คำนวณใหม่ทุก tick จาก level_cap เท่านั้น
        # (ตัดตัวจับ "band สุดท้ายเต็ม" ทิ้ง — มันทำให้ตันที่ hi ของ band สุดท้ายก่อนถึง cap จริง)
        if level is None:
            return  # ไม่รู้เลเวลชั่วคราว — คงสถานะ capped เดิมไว้
        if level >= self._level_cap:
            self._capped = True
            if not self._capped_fired:  # rising edge — ยิง event ครั้งเดียว
                self._capped_fired = True
                self.publish(M.T_PROG_EVENT, kind="capped", level=level, band_index=band_index)
        else:
            # เลเวลตกกลับต่ำกว่า cap — un-latch (เผื่ออ่านผิดชั่วคราว) ให้ยิง capped ใหม่ได้อีก
            self._capped = False
            self._capped_fired = False
