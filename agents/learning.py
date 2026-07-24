"""LearningAgent — นักวิเคราะห์: ฟังทุก topic เก็บ log JSONL + นับสถิติ + รายงาน/ข้อเสนอแนะ

pure python (stdlib: json, os, time เท่านั้น) — ไม่แตะไลบรารีเกม รันได้ทุกโหมดรวม dry/test
"""
import json
import os
import time

from . import messages as M
from .base import BaseAgent


class LearningAgent(BaseAgent):
    """เขียนทุก event ลง agents_logs/session_<stamp>.jsonl นับสถิติสะสม
    ประกาศ learn.report เป็นระยะ + learn.suggestion เมื่อสถิติเข้าเงื่อนไข
    จบ session เขียนสรุปอ่านง่ายเป็น session_<stamp>_summary.txt"""

    SUBSCRIPTIONS = ("*",)
    TICK = 1.0

    # (code, ชื่อสถิติ, เพดานต่อชั่วโมง, ข้อความแนะนำ) — แนะนำครั้งเดียวต่อ session ต่อ code
    SUGGEST_RULES = (
        ("leash", "stuck", 30.0,
         "ติดกำแพงบ่อย — ลองลด leash_r หรือย้ายจุดฟาร์ม"),
        ("deaths", "deaths", 2.0,
         "ตายบ่อย — ลดความหนาแน่นมอน/เพิ่มกติกาฮีล/เพิ่ม flee_hp_pct"),
        ("potions", "potion_use", 60.0,
         "ใช้ยาถี่มาก — พิจารณาลงจุดฟาร์มที่อ่อนกว่า"),
    )
    SUGGEST_MIN_UPTIME = 300.0  # วิ — ช่วงสั้นกว่านี้อัตราต่อชม.ยังเพี้ยน ไม่ตัดสิน

    # ---- วงจรชีวิต ----
    def on_start(self):
        self._t0 = time.time()
        self._stamp = time.strftime("%Y%m%d_%H%M%S")
        self._fp = None
        self._dirty = False               # มีบรรทัดค้างยังไม่ flush
        self._last_flush = time.monotonic()
        self._last_report = time.monotonic()
        self._suggested = {}              # code -> text ที่แนะนำไปแล้ว (กันซ้ำ)
        self._log_lines = 0
        self._stats = {"deaths": 0, "kill_est": 0.0, "potion_use": 0.0,
                       "safety_alerts": 0, "safety_stops": 0,
                       "taps": 0, "holds": 0, "stuck": 0, "errors": 0}
        d = self.ctx.config.get("log_dir") or "agents_logs"
        self._path = os.path.join(d, f"session_{self._stamp}.jsonl")
        os.makedirs(d, exist_ok=True)
        self._fp = open(self._path, "w", encoding="utf-8")
        self.log(f"เริ่มเก็บ log -> {self._path}")

    def on_event(self, ev):
        self._count(ev)
        t = ev.topic
        if t == M.T_AGENT_HEARTBEAT:
            return  # heartbeat ถี่และไม่มีสาระ — ไม่เก็บเลย
        # perception ถี่มาก — สุ่มเก็บ 1 ใน 5 (ใช้เศษนาฬิกา ns แทน random ตามข้อจำกัด stdlib)
        if t.startswith("perception.") and (time.time_ns() // 100) % 5:
            return
        if self._fp is None:
            return
        line = json.dumps({"ts": ev.ts, "topic": t, "source": ev.source,
                           "data": ev.data}, ensure_ascii=False, default=str)
        self._fp.write(line + "\n")
        self._log_lines += 1
        self._dirty = True  # flush รวมทีเดียวใน on_tick (~2s) — ไม่ flush ทุกบรรทัด

    def on_tick(self):
        now = time.monotonic()
        # flush ทุก ~2s เมื่อมีของค้าง
        if self._dirty and self._fp is not None and now - self._last_flush >= 2.0:
            self._last_flush = now
            self._dirty = False
            try:
                self._fp.flush()
            except OSError:
                pass  # ดิสก์มีปัญหาไม่ควรล้มรายงาน/ข้อเสนอแนะ
        # รายงานสถิติเป็นระยะ
        every = float(self.ctx.config.get("report_every_sec", 60) or 60)
        if now - self._last_report >= every:
            self._last_report = now
            self.publish(M.T_LEARN_REPORT, **self._report())
        self._check_suggestions()

    def on_stop(self):
        stats = self._report()
        if self._fp is not None:  # ปิดไฟล์ log ให้เรียบร้อยก่อนเสมอ
            try:
                self._fp.flush()
                self._fp.close()
            except OSError:
                pass
            self._fp = None
        self._write_summary(stats)

    # ---- สถิติ ----
    def _count(self, ev):
        """นับสถิติสะสมจาก event เดียว"""
        s, d, t = self._stats, ev.data or {}, ev.topic
        if t == M.T_WORLD_EVENT:
            kind = d.get("kind")
            if kind == "death":
                s["deaths"] += 1
            elif kind == "stuck":
                s["stuck"] += 1
        elif t == M.T_LEARN_METRIC:
            try:
                v = float(d.get("value", 1))
            except (TypeError, ValueError):
                v = 1.0
            name = d.get("name")
            if name == "kill_est":
                s["kill_est"] += v
            elif name == "potion_use":
                s["potion_use"] += v
        elif t == M.T_SAFETY_ALERT:
            s["safety_alerts"] += 1
        elif t == M.T_SAFETY_STOP:
            s["safety_stops"] += 1
        elif t == M.T_EXEC_APPLIED:
            cmd = d.get("cmd")
            if cmd == M.CMD_TAP:
                s["taps"] += 1
            elif cmd == M.CMD_HOLD_MOVE:
                s["holds"] += 1
        elif t == M.T_AGENT_ERROR:
            s["errors"] += 1

    def _report(self):
        """ก้อนสถิติสำหรับ learn.report / สรุปท้าย session"""
        r = dict(self._stats)
        r["uptime_sec"] = round(time.time() - self._t0, 1)
        r["log_lines"] = self._log_lines
        return r

    def _check_suggestions(self):
        """อัตราต่อชั่วโมงเกินเพดาน -> ประกาศ learn.suggestion (ครั้งเดียวต่อ code)"""
        up = time.time() - self._t0
        if up < self.SUGGEST_MIN_UPTIME:
            return
        hours = up / 3600.0
        for code, stat, limit, text in self.SUGGEST_RULES:
            if code in self._suggested:
                continue
            if self._stats[stat] / hours > limit:
                self._suggested[code] = text
                self.publish(M.T_LEARN_SUGGEST, code=code, text=text)

    # ---- สรุปท้าย session ----
    def _write_summary(self, st):
        h, rem = divmod(int(st["uptime_sec"]), 3600)
        m, s = divmod(rem, 60)
        lines = [
            f"สรุป session {self._stamp} — EasyMacro Agent Edition",
            f"เริ่ม     : {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(self._t0))}",
            f"สิ้นสุด   : {time.strftime('%Y-%m-%d %H:%M:%S')}",
            f"เวลาทำงาน : {h} ชม. {m} นาที {s} วิ",
            "",
            f"ตาย              : {st['deaths']} ครั้ง",
            f"ฆ่ามอน (ประมาณ)  : {st['kill_est']:g}",
            f"ใช้ยา            : {st['potion_use']:g} ครั้ง",
            f"ติดกำแพง (stuck) : {st['stuck']} ครั้ง",
            f"กดสกิล (tap)     : {st['taps']} | ชุดเดินค้าง (hold_move) : {st['holds']}",
            f"แจ้งเตือน safety : {st['safety_alerts']} | สั่งหยุดฉุกเฉิน : {st['safety_stops']}",
            f"ข้อผิดพลาด agent : {st['errors']}",
            f"เก็บ log         : {st['log_lines']} บรรทัด -> {os.path.basename(self._path)}",
            "",
            "ข้อเสนอแนะ:",
        ]
        if self._suggested:
            lines += [f"  - [{c}] {t}" for c, t in self._suggested.items()]
        else:
            lines.append("  - ไม่มี (สถิติอยู่ในเกณฑ์ปกติ)")
        path = os.path.join(os.path.dirname(self._path),
                            f"session_{self._stamp}_summary.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
