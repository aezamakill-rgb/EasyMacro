"""GUI ของ EasyMacro Agent Edition (บอทตัวใหม่) — ครอบ AgentSystem ด้วยหน้าต่างกดง่าย

โหมด: 👁 ดูเฉยๆ (shadow — อ่านจอ+คิด ไม่แตะเม้าส์/คีย์) / ⚔ เล่นจริง (live)
สถานะสดอ่านจาก Event Bus โดยตรง — ปุ่ม END = หยุดฉุกเฉินทั้งระบบ (SafetyAgent)
"""
import os
import sys
import threading
import time
import tkinter as tk
from tkinter import messagebox

ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import customtkinter as ctk

from agents import messages as M
from agents.orchestrator import AgentSystem

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

GREEN = "#2fa572"
RED = "#e05555"
ORANGE = "#e8a33d"
GRAY = "#8a8a8a"


class AgentGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("EasyMacro — บอทตัวใหม่ (Agent Edition)")
        self.geometry("540x600")
        self.minsize(460, 520)

        self.system = None      # AgentSystem ที่กำลังรัน (None = หยุดอยู่)
        self.sub = None         # subscription ไว้อ่าน event มาโชว์
        self._stopping = False
        self._stat = {"goal": "-", "hp": None, "mp": None, "mon": 0, "clu": 0,
                      "dist": 0.0, "cmds": 0, "deaths": 0, "t0": 0.0,
                      "level": None, "band": None, "target_map": ""}

        # ---- หัว ----
        head = ctk.CTkFrame(self, corner_radius=0)
        head.pack(fill="x")
        ctk.CTkLabel(head, text="🤖 บอทตัวใหม่ (Agent Edition)",
                     font=ctk.CTkFont(size=20, weight="bold")).pack(side="left", padx=14, pady=10)
        self.dot = ctk.CTkLabel(head, text="●  หยุดอยู่", text_color=GRAY,
                                font=ctk.CTkFont(size=14, weight="bold"))
        self.dot.pack(side="right", padx=14)

        # ---- ปุ่มโหมด ----
        btns = ctk.CTkFrame(self, fg_color="transparent")
        btns.pack(fill="x", padx=12, pady=(10, 4))
        self.btn_shadow = ctk.CTkButton(
            btns, text="👁 ดูเฉยๆ (ไม่แตะเม้าส์/คีย์)", height=44,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#3a6ea5", hover_color="#4a7eb5",
            command=lambda: self._start("shadow"))
        self.btn_shadow.pack(side="left", expand=True, fill="x", padx=(0, 4))
        self.btn_live = ctk.CTkButton(
            btns, text="⚔️ เล่นจริง", height=44,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color=GREEN, hover_color="#268c60",
            command=lambda: self._start("live"))
        self.btn_live.pack(side="left", expand=True, fill="x", padx=(4, 4))
        self.btn_stop = ctk.CTkButton(
            btns, text="⏹ หยุด", height=44, width=90,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#444444", hover_color="#555555", state="disabled",
            command=self._stop)
        self.btn_stop.pack(side="left", padx=(4, 0))

        ctk.CTkLabel(self, text="เริ่ม 'ดูเฉยๆ' ก่อนเสมอ — เห็นว่าบอทคิดถูกค่อยกด 'เล่นจริง'   |   ปุ่ม END = หยุดฉุกเฉิน",
                     text_color=GRAY, font=ctk.CTkFont(size=11)).pack(pady=(0, 4))

        # ---- เครื่องมือ ----
        tools = ctk.CTkFrame(self, fg_color="transparent")
        tools.pack(fill="x", padx=12, pady=(0, 2))
        ctk.CTkButton(tools, text="🎚 สอนอ่านเลเวล", height=30,
                      fg_color="#444444", hover_color="#555555",
                      font=ctk.CTkFont(size=12),
                      command=self._open_calibrator).pack(side="left")
        self.click_var = tk.BooleanVar(value=self._read_cfg_flag("attack_click"))
        ctk.CTkCheckBox(tools, text="👊 ตีธรรมดา (คลิกมอน)", variable=self.click_var,
                        font=ctk.CTkFont(size=12), checkbox_width=20, checkbox_height=20,
                        command=self._toggle_attack_click).pack(side="left", padx=14)

        # ---- แผงสถานะ ----
        panel = ctk.CTkFrame(self)
        panel.pack(fill="x", padx=12, pady=4)
        self.lbl = {}
        rows = [("goal", "🎯 กำลังทำ"), ("hpmp", "💚 เลือด/มานา"),
                ("level", "🎚 เลเวล"), ("band", "🗺 แมพ (band)"),
                ("mon", "👹 มอนที่เห็น"), ("dist", "📍 ห่างจุดเริ่ม"),
                ("cmds", "🎮 คำสั่งที่ทำ"), ("deaths", "☠️ ตาย"), ("up", "⏱ เวลารัน")]
        for i, (key, label) in enumerate(rows):
            r, c = divmod(i, 2)
            cell = ctk.CTkFrame(panel, fg_color="transparent")
            cell.grid(row=r, column=c, sticky="w", padx=10, pady=3)
            ctk.CTkLabel(cell, text=label + ":", text_color=GRAY, width=95,
                         anchor="w").pack(side="left")
            self.lbl[key] = ctk.CTkLabel(cell, text="-", anchor="w",
                                         font=ctk.CTkFont(size=13, weight="bold"))
            self.lbl[key].pack(side="left")
        panel.grid_columnconfigure((0, 1), weight=1)

        # ---- log เหตุการณ์สำคัญ ----
        ctk.CTkLabel(self, text="เหตุการณ์:", text_color=GRAY, anchor="w"
                     ).pack(fill="x", padx=16, pady=(6, 0))
        self.logbox = ctk.CTkTextbox(self, font=ctk.CTkFont(size=12))
        self.logbox.pack(fill="both", expand=True, padx=12, pady=(2, 10))
        self.logbox.configure(state="disabled")

        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.after(200, self._pump)
        self._log("พร้อมใช้งาน — เปิดเกม SpiritVale (มุม top-down + ซูมมินิแมพใกล้สุด) แล้วกดเริ่ม")

    # ---------------- ควบคุมระบบ ----------------
    def _start(self, mode):
        if self.system is not None:
            return
        if mode == "live":
            if not messagebox.askyesno(
                    "เล่นจริง", "บอทจะควบคุมเม้าส์/คีย์บอร์ดจริง!\n\n"
                    "ใช้กับไอดีเทสเท่านั้น และเปิดเกมค้างไว้\n"
                    "หยุดฉุกเฉิน: กดปุ่ม END\n\nเริ่มเลยไหม?"):
                return
        try:
            self.system = AgentSystem(mode=mode)
            self.sub = self.system.ctx.bus.subscribe("*", maxsize=3000)
            self.system.start()
        except Exception as e:
            self.system = None
            self.sub = None
            messagebox.showerror("เริ่มไม่ได้", str(e))
            return
        self._stat.update({"goal": "-", "hp": None, "mp": None, "mon": 0, "clu": 0,
                           "dist": 0.0, "cmds": 0, "deaths": 0, "t0": time.time(),
                           "level": None, "band": None, "target_map": ""})
        name = "ดูเฉยๆ (shadow)" if mode == "shadow" else "เล่นจริง (LIVE)"
        color = "#3a6ea5" if mode == "shadow" else GREEN
        self.dot.configure(text=f"●  กำลังทำงาน — {name}", text_color=color)
        self.btn_shadow.configure(state="disabled")
        self.btn_live.configure(state="disabled")
        self.btn_stop.configure(state="normal")
        self._log(f"▶ เริ่มโหมด {name}")

    def _stop(self):
        if self.system is None or self._stopping:
            return
        self._stopping = True
        self.btn_stop.configure(state="disabled", text="กำลังหยุด...")
        self._log("⏹ กำลังหยุด...")

        def work():
            try:
                self.system.stop()
            except Exception:
                pass
            self.after(0, self._stopped)

        threading.Thread(target=work, daemon=True).start()

    def _stopped(self):
        self.system = None
        self.sub = None
        self._stopping = False
        self.dot.configure(text="●  หยุดอยู่", text_color=GRAY)
        self.btn_shadow.configure(state="normal")
        self.btn_live.configure(state="normal")
        self.btn_stop.configure(state="disabled", text="⏹ หยุด")
        self._log("หยุดเรียบร้อย — ปุ่มถูกปล่อยครบ")

    def _agents_cfg_path(self):
        return os.path.join(ROOT, "agents_config.json")

    def _read_cfg_flag(self, key, default=False):
        try:
            import json
            with open(self._agents_cfg_path(), encoding="utf-8") as f:
                return bool(json.load(f).get(key, default))
        except Exception:
            return default

    def _toggle_attack_click(self):
        """เปิด/ปิด 'ตีธรรมดา' — เขียนลง agents_config.json (มีผลรอบเริ่มถัดไป)"""
        try:
            import json
            p = self._agents_cfg_path()
            try:
                with open(p, encoding="utf-8") as f:
                    d = json.load(f)
                    if not isinstance(d, dict):
                        d = {}
            except Exception:
                d = {}
            d["attack_click"] = bool(self.click_var.get())
            with open(p, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False, indent=2)
            on = d["attack_click"]
            self._log(("เปิด" if on else "ปิด") + " โหมดตีธรรมดา (คลิกมอน)" +
                      ("" if self.system is None else " — มีผลรอบเริ่มถัดไป (กดหยุดแล้วเริ่มใหม่)"))
        except Exception as e:
            messagebox.showerror("บันทึกไม่ได้", str(e))

    def _open_calibrator(self):
        """เปิดเครื่องมือสอนอ่านเลเวลเป็นโปรเซสแยก (มี CTk root ของตัวเอง)"""
        import subprocess
        try:
            if getattr(sys, "frozen", False):
                subprocess.Popen([sys.executable, "--calibrate"])
            else:
                subprocess.Popen([sys.executable, os.path.abspath(__file__), "--calibrate"])
            self._log("🎚 เปิดหน้าต่างสอนอ่านเลเวล (ลากกรอบครอบเลข Lv. + พิมพ์เลเวล)")
        except Exception as e:
            messagebox.showerror("เปิดไม่ได้", str(e))

    def _on_close(self):
        if self.system is not None:
            try:
                self.system.stop()
            except Exception:
                pass
        self.destroy()

    # ---------------- อ่าน event มาอัปเดตจอ ----------------
    def _pump(self):
        s = self._stat
        if self.sub is not None:
            for _ in range(400):
                ev = self.sub.get(timeout=0)
                if ev is None:
                    break
                d = ev.data
                if ev.topic == M.T_WORLD_STATE:
                    s["hp"], s["mp"] = d.get("hp"), d.get("mp")
                    s["mon"] = d.get("monster_count", 0)
                    s["clu"] = d.get("cluster_size", 0)
                    s["dist"] = d.get("dist_home", 0.0)
                elif ev.topic == M.T_PLAN_GOAL:
                    g = d.get("goal", "-")
                    if g != s["goal"]:
                        s["goal"] = g
                        names = {"FARM": "🌾 ฟาร์มมอน", "FLEE": "🏃 ถอยหนี (เลือดต่ำ)",
                                 "REVIVE": "☠️ เกิดใหม่", "IDLE": "😴 รอ (ยังไม่เห็นเกม)",
                                 "STOP": "หยุด", "TRAVEL": "✈️ กำลังเดินทาง"}
                        self._log(f"🎯 {names.get(g, g)} — {d.get('reason', '')}")
                elif ev.topic == M.T_EXEC_APPLIED:
                    s["cmds"] += 1
                elif ev.topic == M.T_PROG_STATE:
                    s["level"] = d.get("level")
                    s["band"] = d.get("band_index", 0)
                    s["target_map"] = d.get("target_map", "")
                elif ev.topic == M.T_PROG_EVENT:
                    k = d.get("kind")
                    lvl = d.get("level")
                    if k == "levelup":
                        self._log(f"⬆️ เลเวลอัพ! Lv.{lvl}")
                    elif k == "band_change":
                        self._log(f"🗺 เปลี่ยนโซนฟาร์ม band {d.get('band_index', 0)}")
                    elif k == "capped":
                        self._log(f"🎉 ตันแล้ว Lv.{lvl}")
                    elif k == "traveled":
                        self._log("✈️ เดินทางถึงแล้ว")
                elif ev.topic == M.T_WORLD_EVENT:
                    k = d.get("kind")
                    if k == "death":
                        s["deaths"] += 1
                        self._log("☠️ ตัวละครตาย — กำลังเกิดใหม่")
                    elif k == "revived":
                        self._log("✨ ฟื้นแล้ว")
                    elif k == "stuck":
                        self._log("🧱 ติดสิ่งกีดขวาง — กำลังสไลด์หลบ")
                elif ev.topic == M.T_SAFETY_ALERT:
                    self._log(f"⚠️ {d.get('rule', '')}: {d.get('detail', '')}")
                elif ev.topic == M.T_SAFETY_STOP:
                    self._log(f"🛑 หยุดฉุกเฉิน: {d.get('reason', '')}")
                elif ev.topic == M.T_LEARN_SUGGEST:
                    self._log(f"💡 {d.get('text', '')}")
                elif ev.topic == M.T_AGENT_LOG:
                    msg = d.get("msg", "")
                    if "กรอบแผนที่" in msg:   # ข่าวสำคัญ: relocate สำเร็จ
                        self._log(f"🗺 {msg}")
        # วาดค่า
        self.lbl["goal"].configure(text={"FARM": "🌾 ฟาร์มมอน", "FLEE": "🏃 ถอยหนี",
                                         "REVIVE": "☠️ เกิดใหม่", "IDLE": "😴 รอ",
                                         "TRAVEL": "✈️ กำลังเดินทาง",
                                         "-": "-"}.get(s["goal"], s["goal"]))
        # เลเวล/band — band=None คือยังไม่ได้ข่าว progression; level=None คือยังไม่คาลิเบรต OCR
        band = s.get("band")
        lvl = s.get("level")
        self.lbl["level"].configure(
            text=(f"Lv.{lvl}" if lvl is not None else ("?" if band is not None else "-")))
        if band is None:
            self.lbl["band"].configure(text="-")
        else:
            tm = s.get("target_map") or ""
            self.lbl["band"].configure(text=f"band {band}" + (f" · {tm}" if tm else ""))
        hp = f"{s['hp']*100:.0f}%" if s["hp"] is not None else "?"
        mp = f"{s['mp']*100:.0f}%" if s["mp"] is not None else "?"
        self.lbl["hpmp"].configure(text=f"{hp} / {mp}")
        self.lbl["mon"].configure(text=f"{s['mon']} ตัว (กองใหญ่ {s['clu']})")
        self.lbl["dist"].configure(text=f"{s['dist']:.0f} px")
        self.lbl["cmds"].configure(text=str(s["cmds"]))
        self.lbl["deaths"].configure(text=str(s["deaths"]))
        up = int(time.time() - s["t0"]) if self.system else 0
        self.lbl["up"].configure(text=f"{up // 60}:{up % 60:02d}" if self.system else "-")
        # ระบบโดน halt (หยุดฉุกเฉิน) — สะท้อนบนหัว
        if self.system is not None and self.system.ctx.halt.is_set() and not self._stopping:
            self.dot.configure(text="●  หยุดฉุกเฉิน (กด ⏹ เพื่อรีเซ็ต)", text_color=RED)
        self.after(200, self._pump)

    def _log(self, msg):
        ts = time.strftime("%H:%M:%S")
        self.logbox.configure(state="normal")
        self.logbox.insert("end", f"[{ts}] {msg}\n")
        self.logbox.see("end")
        self.logbox.configure(state="disabled")


if __name__ == "__main__":
    # ตรวจ build แบบ headless (ไม่เปิด GUI/ไม่ถาม PIN) — ใช้ยืนยันว่า exe ประกอบครบ
    if "--selftest" in sys.argv:
        from agents.orchestrator import AgentSystem
        passed, _report = AgentSystem(mode="selftest").run_selftest()
        print("agent-gui selftest:", "ok" if passed else "fail")
        sys.exit(0 if passed else 1)
    # โหมดเครื่องมือสอนอ่านเลเวล (เปิดจากปุ่มในตัว GUI ที่ผ่าน PIN แล้ว)
    if "--calibrate" in sys.argv:
        import calibrate_level
        calibrate_level.main()
        sys.exit(0)
    # ด่านรหัส PIN ก่อนเข้าใช้บอท
    from agent_auth import check_pin_gui
    if not check_pin_gui():
        sys.exit(0)
    app = AgentGUI()
    app.mainloop()
