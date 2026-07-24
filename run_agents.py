"""CLI ระบบ Agent Edition — โหมด selftest / shadow / live

ตัวอย่าง:
  python run_agents.py --selftest              เทสวงจรเต็มแบบไม่มีเกม (exit 0/1)
  python run_agents.py                         shadow: บอท "คิด" จริงแต่ไม่แตะเม้าส์/คีย์
  python run_agents.py --live --minutes 30     เล่นจริง จำกัด 30 นาที
"""
import argparse
import os
import sys
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

# คอนโซล Windows บางแบบไม่ใช่ UTF-8 — บังคับไว้กันตัวหนังสือไทย/อีโมจิพัง
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass


def parse_args():
    ap = argparse.ArgumentParser(description="EasyMacro Agent Edition — รันระบบ multi-agent")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--selftest", action="store_true",
                   help="เทส pipeline ครบวงจรแบบไม่มีเกม (FakePerception + dry)")
    g.add_argument("--shadow", action="store_true",
                   help="จอจริง + dry run — ดูบอทคิดโดยไม่แตะเม้าส์/คีย์ (ค่าเริ่มต้น)")
    g.add_argument("--live", action="store_true",
                   help="บอทเล่นจริง ควบคุมเม้าส์/คีย์บอร์ดจริง (ไอดีเทสเท่านั้น)")
    ap.add_argument("--minutes", type=float, default=0.0,
                    help="จำกัดเวลารัน (นาที) 0 = ไม่จำกัด")
    ap.add_argument("--scenario", default="farm_then_death",
                    choices=["farm", "farm_then_death", "low_hp", "empty"],
                    help="สถานการณ์จำลองสำหรับ --selftest — ชุด assert ออกแบบกับ "
                         "farm_then_death (ค่าเริ่มต้น) สถานการณ์อื่นอาจไม่ผ่านครบทุกข้อ")
    return ap.parse_args()


def _num(x, d=0.0):
    return x if isinstance(x, (int, float)) else d


def _status_line(goal, st, cmds, prog=None):
    """บรรทัดสถานะสั้นๆ เช่น  [FARM] hp 82% มอน 5 กอง3 dist_home 12 | cmds 132 | Lv.42 band 1"""
    hp = st.get("hp")
    hp_s = f"{hp * 100:.0f}%" if isinstance(hp, (int, float)) else "?"
    line = (f"[{goal}] hp {hp_s} มอน {st.get('monster_count', 0)} "
            f"กอง{st.get('cluster_size', 0)} "
            f"dist_home {_num(st.get('dist_home')):.0f} | cmds {cmds}")
    if prog:  # มีข้อมูลเลเวล/band แล้วค่อยต่อท้าย
        lvl = prog.get("level")
        lvl_s = f"Lv.{lvl}" if lvl is not None else "Lv.?"
        line += f" | {lvl_s} band {prog.get('band_index', 0)}"
    return line


def run_selftest(args):
    from agents.orchestrator import AgentSystem
    print("=== EasyMacro Agent Edition — SELFTEST ===")
    print(f"สถานการณ์: {args.scenario}  (FakePerception + dry run ไม่แตะอุปกรณ์)")
    system = AgentSystem(mode="selftest", scenario=args.scenario)
    passed, report = system.run_selftest(scenario=args.scenario)
    for line in report:
        print("  " + line)
    if passed:
        print("ผลรวม: ✅ ผ่านครบทุกข้อ")
        return 0
    print("ผลรวม: ❌ ไม่ผ่าน — ดูรายข้อด้านบน")
    return 1


def run_system(args, mode):
    from agents import messages as M
    from agents.orchestrator import AgentSystem

    system = AgentSystem(mode=mode)
    if mode == "live":
        print("=" * 62)
        print("!! โหมด LIVE — บอทจะควบคุมเม้าส์/คีย์บอร์ด 'จริง' บนเครื่องนี้ !!")
        print("   หยุดได้ทุกเมื่อ: กด Ctrl+C ในหน้าต่างนี้")
        print(f"   หรือปุ่ม panic = '{system.ctx.config.get('panic_key', 'end')}' (หยุดฉุกเฉินทั้งระบบ)")
        print("=" * 62)
    else:
        print("โหมด SHADOW — อ่านจอจริงแต่ dry run (ไม่แตะเม้าส์/คีย์) กด Ctrl+C เพื่อหยุด")

    # สมัครฟังเองไว้ทำบรรทัดสถานะ (ก่อน start จะได้ไม่พลาด)
    sub = system.ctx.bus.subscribe(M.T_WORLD_STATE, M.T_PLAN_GOAL, M.T_EXEC_APPLIED,
                                   M.T_PROG_STATE, maxsize=2000)
    system.start()
    deadline = (time.monotonic() + args.minutes * 60.0) if args.minutes > 0 else None
    state, goal, cmds, prog = {}, "-", 0, {}
    last_print = 0.0
    rc = 0
    try:
        while True:
            # ดูดข่าวสารล่าสุดจากบัส
            ev = sub.get(timeout=0.2)
            while ev is not None:
                if ev.topic == M.T_WORLD_STATE:
                    state = ev.data
                elif ev.topic == M.T_PLAN_GOAL:
                    goal = ev.data.get("goal", "-")
                elif ev.topic == M.T_PROG_STATE:
                    prog = ev.data
                else:  # exec.applied
                    cmds += 1
                ev = sub.get(timeout=0)
            now = time.monotonic()
            if now - last_print >= 2.0:
                last_print = now
                print(_status_line(goal, state, cmds, prog))
            if system.ctx.halt.is_set():
                print("ระบบถูกสั่งหยุดฉุกเฉิน (safety/panic) — กำลังปิด")
                rc = 1
                break
            if deadline is not None and now >= deadline:
                print(f"ครบ {args.minutes:g} นาทีที่กำหนด — กำลังปิด")
                break
    except KeyboardInterrupt:
        print("\nรับ Ctrl+C — กำลังหยุดอย่างเรียบร้อย...")
    finally:
        stats = system.stop()
        st = system.status()
        print("---- สรุป ----")
        print(f"เวลารัน {st['uptime_sec']:.0f}s | คำสั่งที่ทำ {cmds} | ตาย {_num(state.get('deaths'), 0):g}")
        print(f"บัส: published {stats['published']} dropped {stats['dropped']} subs {stats['subs']}")
    return rc


def main():
    args = parse_args()
    if args.selftest:
        return run_selftest(args)   # selftest ไม่แตะเกม/อุปกรณ์ — ไม่ต้องใส่ PIN
    from agent_auth import check_pin_cli
    if not check_pin_cli():
        print("รหัสไม่ถูกต้อง — ออก")
        return 1
    return run_system(args, "live" if args.live else "shadow")


if __name__ == "__main__":
    sys.exit(main())
