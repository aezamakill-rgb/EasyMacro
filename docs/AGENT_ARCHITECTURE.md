# EasyMacro Agent Edition — สถาปัตยกรรม Multi-Agent + Event Bus (v0)

> สถานะ: **ทดลองภายใน ยังไม่ปล่อยให้ผู้ใช้** — แอปหลัก main.py ไม่ถูกแตะต้อง ทำงานคู่ขนานกันได้
> เอกสารนี้คือ "สัญญากลาง" — ทุก agent ต้อง implement ให้ตรงตามนี้เป๊ะ

## 1. ภาพรวม

บอทถูกแยกเป็น agent อิสระ 10 ตัว สื่อสารกันผ่าน **Event Bus** (pub/sub ในโปรเซส, thread ต่อ agent)
ไม่มีใครเรียก method ของใครตรงๆ — ทุกอย่างไหลผ่าน topic บนบัส จึงถอด/เปลี่ยน/เทสแยกตัวได้

```
Perception ──► WorldModel ──► Planning ──► Task ──► Combat ─────┐
 (ตา)            (โลกจำลอง)      (เป้าหมาย)   (แจกงาน)  Navigation ──┤──► Execution ──► เกม
                                                        Economy ────┘      (มือ)
        Safety (ยามเฝ้าระวัง — ฟังทุกอย่าง สั่งหยุดฉุกเฉินได้)
        Learning (นักวิเคราะห์ — เก็บ log ทุกอย่าง สรุปสถิติ+ข้อเสนอแนะ)
```

- **ธงกลาง 2 ตัว** ใน `Context`: `halt` (หยุดฉุกเฉิน — Safety ตั้ง, Execution เช็คก่อนทำทุกคำสั่ง)
  และ `session_on` (บอทกำลังทำงาน — เคลียร์ = ทุกตัวอยู่เฉยๆ)
- **Execution เป็นตัวเดียว** ที่แตะเม้าส์/คีย์บอร์ด — ทุก agent อื่นส่ง "คำสั่ง" (`exec.command`) มาให้
- โหมด `dry_run` = Execution ไม่แตะอุปกรณ์จริง แค่ประกาศ `exec.applied` (ใช้เทส/ดูการตัดสินใจ)

## 2. โครงไฟล์

```
agents/
  bus.py  messages.py  base.py  config.py     ← โครงสร้างพื้นฐาน (ห้ามแก้)
  perception.py   PerceptionAgent
  world_model.py  WorldModelAgent
  planning.py     PlanningAgent
  tasking.py      TaskAgent
  combat.py       CombatAgent
  navigation.py   NavigationAgent
  economy.py      EconomyAgent
  safety.py       SafetyAgent
  execution.py    ExecutionAgent
  learning.py     LearningAgent
  orchestrator.py AgentSystem (ประกอบร่าง+start/stop)
  testing.py      FakePerceptionAgent + สถานการณ์จำลอง + wait_for()
run_agents.py     CLI (โหมด selftest / shadow / live)
tests/test_agents.py  ยูนิตเทสต์ (headless ไม่ต้องมีเกม)
```

ทุก agent: `class XxxAgent(BaseAgent)` constructor รับ `(self, ctx)` เท่านั้น (BaseAgent จัดการ thread ให้)

## 3. world.state (snapshot กลาง — WorldModel ผลิต ทุกตัวบริโภค)

```python
{
  "ts": float,                  # เวลาของ snapshot
  "perception_ts": float,       # เวลาข้อมูล perception ล่าสุด (Safety ใช้เช็คความสด)
  "screen": "in_game"|"dead"|"unknown",
  "hp": float|None, "mp": float|None,        # 0..1
  "pos": [x, y],                # ตำแหน่งสะสมจาก minimap shift (px) เริ่ม [0,0] ตอน session start
                                # นิยาม: pos = ผลรวมของ shift ที่ perception รายงาน
                                # (ทิศที่พื้นหลังเลื่อน = ทิศที่ต้องเดินย้อนกลับบ้านพอดี — ตรรกะ anchor เดิม)
  "home": [x, y],               # จุดปักหลัก (ค่า pos ณ ตอนเริ่ม session ปกติ [0,0])
  "dist_home": float,
  "moving": bool,               # |shift| ล่าสุดมีนัย (>1px)
  "stuck": bool,                # มีการสั่งเดิน (เห็น exec.applied hold_move) แต่ pos ไม่ขยับ > stuck_secs
  "minimap_center": [cx, cy],   # กึ่งกลางภาพมินิแมพ (= ตำแหน่งตัวเราในภาพ ในมุม top-down)
  "monsters": [[x,y], ...],     # จุดมอนในพิกัดภาพมินิแมพ
  "monster_count": int,
  "cluster": [x,y]|None,        # จุดศูนย์กลางกลุ่มมอนหนาแน่นสุด (พิกัดภาพมินิแมพ)
  "cluster_size": int,
  "cluster_dir": [dx,dy]|None,  # cluster - minimap_center (เวกเตอร์จากตัวเราไปกลุ่มมอน)
  "boss": [x,y]|None,
  "respawn_xy": [x,y]|None,     # พิกัดจอจริงของปุ่มเกิดใหม่ (เมื่อ screen=="dead")
  "deaths": int,
  "session_sec": float,
}
```

## 4. ตาราง agent (SUBSCRIPTIONS / publish / หน้าที่)

| Agent | ฟัง (SUBSCRIPTIONS) | ประกาศ | หน้าที่ v0 |
|---|---|---|---|
| **Perception** | — (ผู้ผลิต) | perception.minimap / .vitals / .screen | จับภาพจอจริง: มินิแมพ (player/dots/boss/shift), HP/MP, ตาย(ปุ่มเกิดใหม่) — reuse ฟังก์ชันจาก main.py (lazy import) TICK=1/fps |
| **WorldModel** | perception.*, exec.applied | world.state (~ทุก tick 0.2s), world.event | รวม perception เป็น state เดียว, สะสม pos จาก shift, ตรวจ death/revive/stuck/boss transitions |
| **Planning** | world.state, session.control, safety.stop | plan.goal | กติกา v0: halt/ไม่ session→IDLE · dead→REVIVE · hp*100<flee_hp_pct→FLEE · in_game→FARM · unknown→IDLE  ประกาศเมื่อเปลี่ยน + ยืนยันซ้ำทุก 3s |
| **Task** | plan.goal, task.status, safety.stop | task.assign | แปลง goal→งานราย agent (ตารางข้อ 5), task_id เพิ่มทีละ 1, preempt เมื่อ goal เปลี่ยน |
| **Combat** | task.assign, world.state | exec.command(TAP), task.status, learn.metric | โหมด engage: กดสกิลวน attack_keys คั่น attack_gap เมื่อมีมอนใกล้กว่า engage_range; cluster_size>=aoe_min_cluster → รวม aoe_keys; โหมด hold/idle: เงียบ |
| **Navigation** | task.assign, world.state | exec.command(HOLD_MOVE/STOP_MOVE/CLICK/PLAY_MACRO), task.status | seek_cluster: เดินเข้าหา cluster (leash: dist_home>leash_r → กลับ home ก่อน), ติด(stuck)→สไลด์ข้างสลับซ้ายขวา · retreat: เดินสวนทาง cluster 1.2s · revive: คลิก respawn_xy ทุก 2s จน in_game → เล่น warp macro (ถ้ามีไฟล์) → done · idle: STOP_MOVE |
| **Economy** | task.assign, world.state | exec.command(TAP), learn.metric | กติกายา (config heal): bar hp/mp ต่ำกว่า pct → กด key (คูลดาวน์ cd ต่อกติกา) เมื่อโหมด monitor; โหมด pause: เงียบ; TODO อนาคต: ร้านค้า/ซ่อม/คลัง |
| **Safety** | * | safety.alert, safety.stop | กติกา: perception เก่ากว่า stale_sec → stop · ตาย≥deaths_stop ใน deaths_window_sec → stop · exec.applied ถี่เกิน rate_limit ต่อเนื่อง → stop · heartbeat หาย>10s → alert · panic key (pynput lazy, ปิดได้ด้วย no_panic_listener) → stop  ทุก stop: ctx.halt.set() ก่อน แล้วประกาศ + notify Discord (ถ้ามี url) |
| **Execution** | exec.command, safety.stop, session.control | exec.applied, exec.released_all | ตัวเดียวที่แตะอุปกรณ์ dry_run=จำลอง; จัดการชุดปุ่มค้าง (hold set) — halt/session หลุด → ปล่อยทุกปุ่ม+ทิ้งคิว; humanize: หน่วงสุ่ม 30–80ms ก่อนทำ; play_macro: อ่านรูปแบบไฟล์จาก main.py (_play_events บรรทัด ~3810, บันทึกที่ ~3932) จำกัด 120s เช็ค halt ระหว่างเล่น |
| **Learning** | * | learn.metric/.report/.suggestion | เขียน JSONL ลง agents_logs/ (สุ่มเก็บ perception.* 1ใน5), นับสถิติ (ตาย/แจ้งเตือน/คำสั่ง/uptime), รายงานทุก report_every_sec, จบ session เขียนสรุป .txt + ข้อเสนอแนะพื้นฐาน (เช่น stuck บ่อย→แนะนำปรับ leash) |

## 5. ตารางแปลง Goal → Task (TaskAgent)

| Goal | navigation | combat | economy |
|---|---|---|---|
| FARM  | seek_cluster | engage | monitor |
| FLEE  | retreat      | hold   | monitor |
| REVIVE| revive       | hold   | pause   |
| IDLE / STOP | idle   | hold   | pause   |

`task.assign` ล่าสุดของแต่ละ agent คือคำสั่งปัจจุบัน (ตัวใหม่ทับตัวเก่าเสมอ — ไม่มีคิวงานซ้อน)

## 6. ฟังก์ชัน main.py ที่ reuse ได้ (module-level ทั้งหมด — `import main`)

```
grab_bgr(bbox)                                  # จับภาพจอ region -> BGR ndarray
find_red_dots(minimap_bgr, ...)                 # จุดมอนสีแดง -> [(x,y),...]
find_player_dot(minimap_bgr)                    # ตำแหน่งตัวเรา (ธงขาว/ฟ้า) -> (x,y)
find_boss(minimap_bgr, center, ...)             # กระโหลกบอส -> (x,y)|None
find_monster_cluster(dots, cx, cy, group_r=45)  # กลุ่มหนาแน่นสุด -> (x,y,count)  (อ่านโค้ดยืนยันรูปแบบคืนค่า)
find_respawn_button(screen_bgr, min_area=10000) # ปุ่มเกิดใหม่ -> (x,y)|None  (อ่านโค้ดยืนยัน)
_minimap_shift(ref_gray, cur_gray)              # phase correlation -> (dx,dy)
find_hp_bar(origin) / hp_green_width(bar_bgr)   # หลอดเลือด (อ่านการใช้งานจริงแถว _read_heal_pcts ~2909)
find_mp_bar(origin) / mp_blue_width(bar_bgr)    # หลอดมานา
minimap_visible(minimap_bgr) / mask_ui_icons(..)# เช็คว่ามินิแมพใช้ได้/ลบไอคอน UI
farm_direction(ox, oy, th)                      # เวกเตอร์ -> ชุดทิศ 8 ทาง
dirs_to_keys(dirs, swap_lr, swap_ud)            # ชุดทิศ -> ปุ่ม WASD
find_game_windows(title_part) / window_origin(hwnd)
```

**สำคัญ:** import `main` แบบ lazy (ใน on_start / ในเมธอด) เท่านั้น — โหมดเทส/dry ที่ไม่มีจอเกม
ต้องไม่บังคับ import (perception ตัวจริงไม่ถูกสร้างในโหมด selftest)

## 7. โหมดการรัน (run_agents.py)

| โหมด | Perception | Execution | ใช้ทำอะไร |
|---|---|---|---|
| `--selftest` | FakePerception (สถานการณ์จำลอง) | dry | เช็ค pipeline ครบวงจร ไม่ต้องมีเกม — exit 0/1 |
| `--shadow` (ค่าเริ่มต้น) | จอจริง | dry | เปิดเกมดูบอท "คิด" จริงแต่ไม่แตะเม้าส์/คีย์ — ปลอดภัย |
| `--live` | จอจริง | จริง | บอทเล่นจริง (ไอดีเทสเท่านั้น) |

selftest ต้อง assert: (1) world.state ไหล (2) เห็น goal FARM (3) เห็น exec.applied hold_move+tap
(4) ฉาก death → goal REVIVE + คำสั่ง click (5) สั่ง safety stop → exec.released_all + halt ติด

## 8. FakePerceptionAgent (agents/testing.py) — สัญญาสำหรับเทส

```python
FakePerceptionAgent(ctx, scenario="farm")   # name บนบัสต้องเป็น "PerceptionAgent"
# scenario: str ชื่อสถานการณ์ หรือ callable(t_sec) -> list[(topic, data_dict)]
```

สถานการณ์มาตรฐาน (ภาพมินิแมพสมมุติ 320x320 center [160,160]):
- `"farm"`: in_game, hp .85 mp .7, player [160,160], มอนกอง 4 จุดแถว [200,130]
- `"farm_then_death"`: farm 4 วิ → screen dead + respawn_xy [1260,700] 3 วิ → in_game ต่อ
- `"low_hp"`: เหมือน farm แต่ hp .15
- `"empty"`: in_game ไม่มีมอน
และ helper `wait_for(sub, predicate, timeout)` สำหรับเทส

## 9. กติกาเหล็ก

1. แก้/เขียนเฉพาะไฟล์ของตัวเอง — ห้ามแตะ main.py และ foundation (bus/messages/base/config)
2. ห้าม import โมดูล agent ตัวอื่น (ยกเว้น orchestrator ที่ประกอบร่างทุกตัว และ testing ใน selftest)
3. import หนัก (main, pydirectinput, pynput, PIL, cv2) ต้อง lazy — dry/test รันได้บนเครื่องเปล่า
4. ทุกอย่างต้องหยุดได้เสมอ: เช็ค `ctx.halt` / `_stop_ev` — โดยเฉพาะลูปยาว (macro, retreat)
5. Execution เท่านั้นที่แตะอุปกรณ์ — และต้องปล่อยปุ่มค้างทุกตัวเมื่อหยุด ไม่ว่ากรณีใด
6. คอมเมนต์ภาษาไทยกระชับ สไตล์เดียวกับ main.py — Python 3.13 / Windows

## 10. ขอบเขต v0 กับอนาคต

v0 (ตอนนี้): ฟาร์ม-ฮีล-หนี-เกิดใหม่ ครบวงจรด้วยสถาปัตยกรรมใหม่ + เทส headless ได้ทั้งระบบ
อนาคต: OCR เลเวล + โรดแมป band (ดู AUTOPLAY_FLOW.md), เมนูเกม (login/เลือกตัว), Economy เต็มรูป
(ร้านค้า/คลัง), Learning ปรับกลยุทธ์จากสถิติจริง, ย้ายบัสไป MQ ข้ามโปรเซส
