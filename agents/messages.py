"""หัวข้อ (topic) และค่าคงที่กลางของระบบ Agent — สัญญากลางที่ทุกตัวต้องยึดตรงกัน

รูปแบบ topic ใช้จุดคั่น "<โดเมน>.<เรื่อง>"  สมัครฟังแบบ wildcard ได้: "perception.*" หรือ "*"
payload (dict) ของแต่ละ topic ระบุไว้ใต้ค่าคงที่ — ผู้ผลิตและผู้บริโภคต้องตรงกันเป๊ะ
"""

# ---------------- Perception (ตาของบอท) ----------------
T_PERC_MINIMAP = "perception.minimap"
# {"player": [x,y]|None, "dots": [[x,y],...], "boss": [x,y]|None,
#  "shift": [dx,dy]|None, "size": [w,h]}
# พิกัดทั้งหมดเป็น px "ภายในภาพมินิแมพ" ([0,0] = มุมซ้ายบนของ region ไม่ใช่พิกัดจอ)
# shift = ผลเทียบเฟรมก่อนหน้า (บวก = พื้นหลังเลื่อนขวา/ลง) — None ถ้าเทียบไม่ได้

T_PERC_VITALS = "perception.vitals"
# {"hp": 0..1|None, "mp": 0..1|None}

T_PERC_SCREEN = "perception.screen"
# {"screen": "in_game"|"dead"|"unknown", "respawn_xy": [x,y]|None}   respawn_xy = พิกัดจอจริง

# ---------------- World Model (สมองส่วนรับรู้โลก) ----------------
T_WORLD_STATE = "world.state"
# snapshot ทั้งก้อน — โครงตาม docs/AGENT_ARCHITECTURE.md หัวข้อ world.state
T_WORLD_EVENT = "world.event"
# {"kind": "death"|"revived"|"boss_seen"|"boss_gone"|"stuck"|"unstuck", ...}

# ---------------- Planning / Task ----------------
T_PLAN_GOAL = "plan.goal"      # {"goal": GOAL_*, "reason": str, "params": dict}
T_TASK_ASSIGN = "task.assign"  # {"agent": "navigation"|"combat"|"economy", "task": str,
#                                 "task_id": int, "params": dict}
T_TASK_STATUS = "task.status"  # {"task_id": int, "agent": str,
#                                 "status": "started"|"done"|"failed"|"preempted", "detail": str}

GOAL_IDLE = "IDLE"
GOAL_FARM = "FARM"
GOAL_FLEE = "FLEE"
GOAL_REVIVE = "REVIVE"
GOAL_STOP = "STOP"

# ---------------- Execution (มือของบอท — ตัวเดียวที่แตะเม้าส์/คีย์บอร์ด) ----------------
T_EXEC_CMD = "exec.command"
# {"cmd": CMD_*, ...ฟิลด์ตามชนิด}
#   CMD_HOLD_MOVE   {"keys": ["w","d"]}   กดค้าง "ชุดปุ่มเดิน" นี้ (แทนที่ชุดเดิมทั้งหมด)
#   CMD_STOP_MOVE   {}                    ปล่อยปุ่มเดินทั้งหมด
#   CMD_TAP         {"key": "1", "hold": 0.05}
#   CMD_CLICK       {"x": int, "y": int, "button": "left"}   พิกัดจอจริง
#   CMD_MOVE_MOUSE  {"x": int, "y": int}
#   CMD_PLAY_MACRO  {"file": "warp_macro.json"}   เล่นมาโครที่อัดจากแอปหลัก
#   CMD_RELEASE_ALL {}
T_EXEC_APPLIED = "exec.applied"    # {"cmd": CMD_*, "dry": bool, ...ก้อนเดิม} ยิงหลังทำ (จริง/จำลอง)
T_EXEC_RELEASED = "exec.released_all"  # {}

CMD_HOLD_MOVE = "hold_move"
CMD_STOP_MOVE = "stop_move"
CMD_TAP = "tap"
CMD_CLICK = "click"
CMD_MOVE_MOUSE = "move_mouse"
CMD_PLAY_MACRO = "play_macro"
CMD_RELEASE_ALL = "release_all"

# ---------------- Safety / Session ----------------
T_SAFETY_ALERT = "safety.alert"  # {"rule": str, "severity": "warn"|"critical", "detail": str}
T_SAFETY_STOP = "safety.stop"    # {"reason": str}   (Safety ตั้ง ctx.halt ก่อนเสมอ แล้วค่อยประกาศ)
T_SESSION = "session.control"    # {"action": "start"|"stop"}

# ---------------- Progression (ปั้นตัวละคร: อ่านเลเวล -> ไล่ band -> เดินทาง) ----------------
T_PERC_LEVEL = "perception.level"    # {"level": int|None, "conf": float}  conf 0..1
T_PROG_STATE = "progression.state"
# {"level": int|None, "band_index": int, "band": {...}|None, "need_travel": bool,
#  "traveling": bool, "capped": bool, "target_map": str}
T_PROG_EVENT = "progression.event"
# {"kind": "levelup"|"band_change"|"capped"|"traveled", "level": int, "band_index": int, ...}

GOAL_TRAVEL = "TRAVEL"   # เดินทางไปแมพของ band ปัจจุบัน (เล่น warp macro ของ band)

# ---------------- Maintenance (ดูแลตัวละคร: อัพสกิล/สเตต/จัดของ) ----------------
T_MAINT_REQUEST = "maintenance.request"  # {"task": "skill"|"stat"|"inventory", "reason": str}
T_MAINT_DONE = "maintenance.done"        # {"task": str, "ok": bool, "detail": str}

# ---------------- Learning / ระบบ ----------------
T_LEARN_METRIC = "learn.metric"       # {"name": str, "value": float, ...}
T_LEARN_REPORT = "learn.report"       # {"uptime_sec":.., "deaths":.., "taps":.., ...}
T_LEARN_SUGGEST = "learn.suggestion"  # {"code": str, "text": str}
T_AGENT_HEARTBEAT = "agent.heartbeat" # {"agent": str}
T_AGENT_ERROR = "agent.error"         # {"agent": str, "error": str, "trace": str}
T_AGENT_LOG = "agent.log"             # {"agent": str, "msg": str}
