"""ExecutionAgent — "มือ" ของบอท ตัวเดียวในระบบที่แตะเม้าส์/คีย์บอร์ด

รับ exec.command จากบัสแล้วลงมือทำ (โหมด dry_run = จำลองอย่างเดียว ไม่ import ไลบรารีอุปกรณ์)
ทุกคำสั่งที่ทำ (จริง/จำลอง) ประกาศ exec.applied ก้อนเดิม + ธง dry

กติกาความปลอดภัย:
- gate: ctx.halt ติด หรือ session ไม่ทำงาน → ทิ้งคำสั่ง (ยกเว้น release_all ทำเสมอ)
- ปุ่มค้าง (hold_move) ต้องถูกปล่อยครบทุกตัวเมื่อ stop_move/release_all/safety.stop/
  session stop/on_stop — แล้วประกาศ exec.released_all
- rate limit กันคำสั่ง spam จาก bug, humanize หน่วงสุ่มก่อนทำ (เฉพาะ live)
- play_macro จำกัดยาวสุด 120s เช็คธงหยุดทุก <=0.2s ปล่อยปุ่มเสมอไม่ว่าจบแบบไหน
- ลูปรอนาน (มาโคร/tap ค้าง) ยิง heartbeat เองทุก ~1.5s — กัน Safety เข้าใจว่าเธรดค้าง
- live: บังคับหน้าต่างเกมโฟกัสก่อนส่งปุ่ม/คลิก (dry ไม่แตะส่วนนี้)
"""
import json
import random
import time

from . import messages as M
from .base import BaseAgent

MACRO_MAX_SEC = 120.0   # เพดานความยาวมาโครรวม (วินาที)
TAP_HOLD_MAX = 2.0      # กันค่า hold ของ tap เพี้ยนจนกดค้างนาน


class ExecutionAgent(BaseAgent):
    """ตัวเดียวที่แตะอุปกรณ์ — agent อื่นส่ง exec.command มาให้เท่านั้น"""

    SUBSCRIPTIONS = (M.T_EXEC_CMD, M.T_SAFETY_STOP, M.T_SESSION)
    TICK = 0.1

    def __init__(self, ctx):
        super().__init__(ctx)
        self.held = set()      # ชุดปุ่มเดินที่ค้างอยู่ (จาก hold_move) — dry ก็จำลองชุดนี้
        self.applied = 0       # นับคำสั่งที่ทำสำเร็จ
        self.dropped = 0       # นับคำสั่งที่ถูกทิ้ง (gate/rate limit/พารามิเตอร์ผิด)
        self._pdi = None       # pydirectinput (lazy — โหมด live เท่านั้น)
        self._mouse = None     # pynput mouse Controller (lazy — โหมด live เท่านั้น)
        self._btn_map = {}
        self._rl_sec = -1      # หน้าต่างวินาทีของ rate limit
        self._rl_count = 0
        self._last_hb = 0.0    # เวลายิง heartbeat ล่าสุดจากลูปรอนาน (E1)
        self._hwnd = None      # hwnd หน้าต่างเกม (cache — live เท่านั้น)
        self._hwnd_ts = 0.0    # เวลาค้นหา hwnd ล่าสุด (ตรวจใหม่ทุก ~5s)
        self._focus_warned = False  # log "หาหน้าต่างเกมไม่เจอ" แค่ครั้งเดียว

    # ---------------- อุปกรณ์ (lazy import — ห้ามแตะในโหมด dry) ----------------
    def _kb(self):
        """pydirectinput สำหรับคีย์บอร์ด — ตั้งค่าเหมือน main.py (PAUSE=0, no failsafe)"""
        if self._pdi is None:
            import pydirectinput
            pydirectinput.PAUSE = 0
            pydirectinput.FAILSAFE = False
            self._pdi = pydirectinput
        return self._pdi

    def _mc(self):
        """pynput mouse Controller สำหรับเลื่อน/คลิก — แบบเดียวกับ _play_events ใน main.py"""
        if self._mouse is None:
            from pynput.mouse import Button, Controller
            self._mouse = Controller()
            self._btn_map = {"left": Button.left, "right": Button.right,
                             "middle": Button.middle}
        return self._mouse

    def _hb_ping(self):
        """ยิง heartbeat ระหว่างลูปรอนาน (มาโคร/tap ค้าง) — ลูปหลักไม่ได้หมุน Safety จะเงียบ"""
        now = time.monotonic()
        if now - self._last_hb >= 1.5:
            self._last_hb = now
            self.publish(M.T_AGENT_HEARTBEAT, agent=self.name)

    def _focus_game(self):
        """live เท่านั้น: ให้หน้าต่างเกมอยู่ foreground ก่อนส่งปุ่ม/คลิก — dry ห้ามแตะส่วนนี้
        หา hwnd ไม่เจอ/โฟกัสพลาด = ทำต่อแบบเดิม (log ครั้งเดียว)"""
        if self.ctx.dry_run:
            return
        try:
            import ctypes
            now = time.monotonic()
            if self._hwnd is None or now - self._hwnd_ts >= 5.0:  # cache + ตรวจใหม่ทุก ~5s
                import main as em   # lazy — เฉพาะ live
                wins = em.find_game_windows(str(self.ctx.config.get("window_title", "Spirit")))
                self._hwnd = wins[0][0] if wins else None
                self._hwnd_ts = now
            if not self._hwnd:
                if not self._focus_warned:
                    self._focus_warned = True
                    self.log("หาหน้าต่างเกมไม่เจอ — ส่งคำสั่งโดยไม่บังคับโฟกัส")
                return
            if ctypes.windll.user32.GetForegroundWindow() != self._hwnd:
                import main as em
                em.focus_window(self._hwnd)
                time.sleep(0.15)   # รอเกมรับโฟกัสก่อนส่งปุ่ม
        except Exception:
            pass   # โฟกัสพลาดไม่ใช่เหตุให้ทิ้งคำสั่ง

    # ---------------- วงจรชีวิต ----------------
    def on_start(self):
        self.log(f"Execution พร้อม (dry_run={self.ctx.dry_run})")

    def on_event(self, ev):
        if ev.topic == M.T_SAFETY_STOP:
            self._release_all("safety.stop")
            self._drain_pending()
        elif ev.topic == M.T_SESSION:
            if (ev.data or {}).get("action") == "stop":
                self._release_all("session stop")
                self._drain_pending()
        elif ev.topic == M.T_EXEC_CMD:
            self._handle_cmd(dict(ev.data or {}))

    def on_tick(self):
        # ตาข่ายนิรภัย: ธงหยุดติด/ไม่มี session แต่ยังมีปุ่มค้าง → ปล่อยทันที
        if self.held and (self.ctx.halt.is_set() or not self.ctx.session_on.is_set()):
            self._release_all("safety net")

    def on_stop(self):
        self._release_all("on_stop")

    # ---------------- แกนจัดการคำสั่ง ----------------
    def _handle_cmd(self, data):
        cmd = data.get("cmd")
        # release_all ทำเสมอ — ไม่ผ่าน gate/rate limit/humanize (ปล่อยปุ่มต้องได้ทุกกรณี)
        if cmd == M.CMD_RELEASE_ALL:
            self._release_all("release_all")
            self._applied(data)
            return
        # gate: หยุดฉุกเฉิน หรือ session ไม่ทำงาน → ทิ้งคำสั่ง
        if self.ctx.halt.is_set() or not self.ctx.session_on.is_set():
            self._drop(cmd, "halt/session")
            return
        # stop_move = แค่ปล่อยปุ่ม — ไม่ให้ rate limit/humanize ขวาง (ความปลอดภัยก่อน)
        if cmd == M.CMD_STOP_MOVE:
            self._release_all("stop_move")
            self._applied(data)
            return
        if not self._rate_ok():
            self._drop(cmd, "rate_limit")
            return
        if not self._humanize():   # โดนสั่งหยุดระหว่างหน่วง → ทิ้งคำสั่งนี้
            self._drop(cmd, "halt")
            return
        if cmd == M.CMD_PLAY_MACRO:
            self._focus_game()          # live: เกมต้องโฟกัสก่อนเล่นมาโคร
            self._do_play_macro(data)   # ประกาศ applied เอง (มีฟิลด์ done)
            return
        handlers = {M.CMD_HOLD_MOVE: self._do_hold_move, M.CMD_TAP: self._do_tap,
                    M.CMD_CLICK: self._do_click, M.CMD_MOVE_MOUSE: self._do_move_mouse}
        fn = handlers.get(cmd)
        if fn is None:
            self._drop(cmd, "unknown_cmd")
            return
        if cmd in (M.CMD_HOLD_MOVE, M.CMD_TAP, M.CMD_CLICK):
            self._focus_game()          # live: ปุ่ม/คลิกต้องลงหน้าต่างเกม
        if fn(data):
            self._applied(data)
        else:
            self._drop(cmd, "bad_params")

    def _applied(self, data):
        self.applied += 1
        self.publish(M.T_EXEC_APPLIED, **{**data, "dry": self.ctx.dry_run})

    def _drop(self, cmd, why):
        self.dropped += 1
        if self.dropped <= 3 or self.dropped % 25 == 0:  # log แค่ตัวอย่าง กัน log ท่วม
            self.log(f"ทิ้งคำสั่ง {cmd} ({why}) รวมทิ้งแล้ว {self.dropped}")

    def _rate_ok(self):
        """นับคำสั่งที่ทำจริงต่อวินาที — เกิน exec_rate_limit*1.5 = ผิดปกติ ทิ้งส่วนเกิน"""
        sec = int(time.monotonic())
        if sec != self._rl_sec:
            self._rl_sec, self._rl_count = sec, 0
        limit = max(1.0, float(self.ctx.config.get("exec_rate_limit", 15.0)) * 1.5)
        if self._rl_count >= limit:
            return False
        self._rl_count += 1
        return True

    def _humanize(self):
        """หน่วงสุ่มแบบคนก่อนทำ (เฉพาะ live) — คืน False ถ้าโดนสั่งหยุดระหว่างรอ"""
        if self.ctx.dry_run:
            return True
        time.sleep(random.uniform(0.03, 0.08))
        if random.random() < 0.02:   # 2% พักยาวขึ้นเหมือนคนเผลอ
            end = time.monotonic() + random.uniform(0.3, 0.8)
            while time.monotonic() < end:
                if self.ctx.halt.is_set() or self._stop_ev.is_set():
                    return False
                self._hb_ping()
                time.sleep(0.05)
        return not (self.ctx.halt.is_set() or self._stop_ev.is_set())

    # ---------------- คำสั่งรายชนิด (คืน True=ทำแล้ว / False=พารามิเตอร์ใช้ไม่ได้) ----------------
    def _do_hold_move(self, data):
        """แทนชุดปุ่มเดินค้างทั้งชุด — diff กับของเดิม ไม่กดซ้ำตัวที่ค้างอยู่แล้ว"""
        want = {str(k) for k in (data.get("keys") or []) if str(k).strip()}
        up, down = self.held - want, want - self.held
        if not self.ctx.dry_run and (up or down):
            kb = self._kb()
            for k in up:
                try:
                    kb.keyUp(k)
                except Exception:
                    pass
            for k in down:
                try:
                    kb.keyDown(k)
                except Exception:
                    pass
        self.held = want
        return True

    def _do_tap(self, data):
        key = str(data.get("key") or "").strip()
        if not key:
            return False
        try:
            hold = float(data.get("hold", 0.05))
        except (TypeError, ValueError):
            hold = 0.05
        hold = min(max(hold, 0.01), TAP_HOLD_MAX)
        if self.ctx.dry_run:
            return True
        kb = self._kb()
        try:
            kb.keyDown(key)
            end = time.monotonic() + hold
            while time.monotonic() < end and not self.ctx.halt.is_set():
                self._hb_ping()   # hold ยาวได้ถึง 2s — อย่าให้ heartbeat เงียบ
                time.sleep(min(0.05, hold))
        finally:
            try:
                kb.keyUp(key)   # ปล่อยเสมอ แม้โดน halt กลางคัน
            except Exception:
                pass
        return True

    def _do_click(self, data):
        try:
            x, y = int(data["x"]), int(data["y"])
        except (KeyError, TypeError, ValueError):
            return False
        if self.ctx.dry_run:
            return True
        m = self._mc()
        btn = self._btn_map.get(str(data.get("button") or "left"), self._btn_map["left"])
        try:
            m.position = (x, y)
            time.sleep(0.02)
            m.press(btn)
            time.sleep(0.04)
            m.release(btn)
        except Exception:
            try:
                m.release(btn)   # กันปุ่มเม้าส์ค้างถ้าพังกลางคัน
            except Exception:
                pass
            return False
        return True

    def _do_move_mouse(self, data):
        try:
            x, y = int(data["x"]), int(data["y"])
        except (KeyError, TypeError, ValueError):
            return False
        if self.ctx.dry_run:
            return True
        try:
            self._mc().position = (x, y)
        except Exception:
            return False
        return True

    # ---------------- มาโครวาร์ป ----------------
    def _do_play_macro(self, data):
        """เล่นไฟล์มาโครที่อัดจากแอปหลัก (รูปแบบเดียวกับ _play_events ใน main.py)

        ไฟล์ = JSON list ของ event: [t,"kd",key] [t,"ku",key] [t,"mc",x,y,btn,pressed]
        [t,"ms",x,y,dx,dy] [t,"mm",x,y]  (t = วินาทีนับจากเริ่มอัด)"""
        path = str(data.get("file") or self.ctx.config.get("warp_macro_file") or "")
        events, err = [], ""
        try:
            with open(path, encoding="utf-8") as f:
                events = json.load(f)
        except Exception as e:
            err = str(e) or type(e).__name__
        if not isinstance(events, list):
            events, err = [], err or "รูปแบบไฟล์ผิด"
        played = False
        if err:
            self.log(f"เปิดมาโครไม่ได้: {path} ({err})")
            done = False
        elif self.ctx.dry_run:
            done = True   # dry: ไม่เล่นจริง ไม่ต้องรอเวลา
        else:
            done = self._replay(events)
            played = True
        self.applied += 1
        self.publish(M.T_EXEC_APPLIED, **{**data, "dry": self.ctx.dry_run,
                                          "done": done, "events": len(events)})
        if played:
            self._drain_stale(time.time())   # คำสั่งที่ค้างคิวระหว่างเล่น = stale ทิ้ง

    def _drain_stale(self, end_ts):
        """ทิ้ง exec.command ที่เกิดก่อนมาโครจบ (stale — ทำย้อนหลังจะเพี้ยน)
        event ควบคุม (safety/session) และคำสั่งสดยังส่งเข้า on_event ตามปกติ"""
        n = 0
        while True:
            ev = self.sub.get()
            if ev is None:
                break
            if ev.ts < end_ts:
                if ev.topic == M.T_EXEC_CMD:
                    n += 1          # stale — ทิ้ง
                else:
                    self.on_event(ev)   # safety/session ห้ามทิ้ง
                continue
            self.on_event(ev)   # ถึงตัวสดตัวแรก — ที่เหลือสดหมด ให้ลูปหลักจัดการต่อ
            break
        if n:
            self.dropped += n
            self.log(f"ทิ้งคำสั่ง stale ค้างคิวหลังมาโคร {n} รายการ")

    def _replay(self, events):
        """ไล่ event ตาม timestamp — คืน True ถ้าจบครบ, โดนตัด (halt/หยุด/เกินเพดาน) คืน False
        ไม่ว่าจบแบบไหน ปล่อยปุ่ม/เม้าส์ที่มาโครกดค้างไว้ทุกตัวเสมอ"""
        kb = self._kb()
        m = self._mc()
        keys_down, btns_down = set(), set()
        t_start = time.monotonic()
        last_t, done = 0.0, True
        prev_dl = t_start - 1.0   # deadline ของ event ก่อนหน้า (บังคับ gap ขั้นต่ำ)

        def running():
            return (not self.ctx.halt.is_set() and not self._stop_ev.is_set()
                    and self.ctx.session_on.is_set()
                    and time.monotonic() - t_start < MACRO_MAX_SEC)

        try:
            for ev in events:
                try:
                    t, kind = float(ev[0]), ev[1]
                except (TypeError, ValueError, IndexError):
                    continue   # event เพี้ยน — ข้าม
                if t > MACRO_MAX_SEC:   # ตัดส่วนที่ยาวเกินเพดาน
                    done = False
                    break
                deadline = time.monotonic() + max(0.0, t - last_t)
                deadline = max(deadline, prev_dl + 0.005)   # timestamp ถี่/เพี้ยน → อย่างน้อย 5ms/ event
                prev_dl = deadline
                while running():
                    self._hb_ping()   # มาโครยาวได้ 120s — heartbeat ต้องไม่ขาด
                    remain = deadline - time.monotonic()
                    if remain <= 0:
                        break
                    time.sleep(min(remain, 0.2))   # รอเป็นช่วงสั้นๆ เช็คธงหยุดทุก <=0.2s
                if not running():
                    done = False
                    break
                last_t = t
                try:
                    if kind == "kd":
                        kb.keyDown(ev[2])
                        keys_down.add(ev[2])
                    elif kind == "ku":
                        kb.keyUp(ev[2])
                        keys_down.discard(ev[2])
                    elif kind == "mc":
                        _, _, x, y, bname, pressed = ev
                        m.position = (x, y)
                        b = self._btn_map.get(bname, self._btn_map["left"])
                        if pressed:
                            m.press(b)
                            btns_down.add(b)
                        else:
                            m.release(b)
                            btns_down.discard(b)
                    elif kind == "ms":
                        m.position = (ev[2], ev[3])
                        m.scroll(ev[4], ev[5])
                    elif kind == "mm":
                        m.position = (ev[2], ev[3])
                except Exception:
                    pass
        finally:
            for k in keys_down:
                try:
                    kb.keyUp(k)
                except Exception:
                    pass
            for b in btns_down:
                try:
                    m.release(b)
                except Exception:
                    pass
        return done

    # ---------------- ปล่อยปุ่ม / ล้างคิว ----------------
    def _release_all(self, why=""):
        """keyUp ปุ่มเดินค้างครบทุกตัว แล้วประกาศ exec.released_all"""
        had = bool(self.held)
        # live เท่านั้นถึงแตะอุปกรณ์ — ถ้า _pdi ยังไม่เคย import แปลว่าไม่เคยกดจริง
        if had and not self.ctx.dry_run and self._pdi is not None:
            for k in list(self.held):
                try:
                    self._pdi.keyUp(k)
                except Exception:
                    pass
        self.held = set()
        self.publish(M.T_EXEC_RELEASED)
        if had and why:
            self.log(f"ปล่อยปุ่มค้างทั้งหมด ({why})")

    def _drain_pending(self):
        """ทิ้งคำสั่งที่ค้างคิว (halt/session หลุด — คำสั่งเก่าห้ามหลุดไปทำทีหลัง)"""
        n = 0
        while True:
            ev = self.sub.get()
            if ev is None:
                break
            if ev.topic == M.T_EXEC_CMD:
                n += 1
            # event ควบคุมอื่นในคิว (safety/session) ไม่ต้องทำซ้ำ — ปล่อยปุ่มไปแล้ว
        if n:
            self.dropped += n
            self.log(f"ทิ้งคำสั่งค้างคิว {n} รายการ")
