"""ด่านรหัส PIN ก่อนใช้บอทตัวใหม่ (Agent Edition)

เก็บเป็น sha256 ไม่ใช่เลขโต้งๆ — ปลดล็อกครั้งเดียวจำไว้ทั้งเซสชัน
ใช้: check_pin_gui(parent=None) -> bool  หรือ  check_pin_cli() -> bool
"""
import hashlib

# sha256 ของ PIN — เปลี่ยน PIN = แทนที่ค่านี้ด้วย sha256 ของรหัสใหม่
_PIN_HASH = "4a8b3ceff5823a558752cba599d464682f45c63ab19df1e501b4003d23578a27"
MAX_TRIES = 3


def verify(pin):
    """เทียบรหัสที่กรอกกับ hash ที่เก็บไว้"""
    return hashlib.sha256(str(pin).strip().encode("utf-8")).hexdigest() == _PIN_HASH


def check_pin_cli():
    """ถามรหัสในเทอร์มินัล — คืน True เมื่อถูก, False เมื่อครบจำนวนครั้ง"""
    import getpass
    for i in range(MAX_TRIES):
        try:
            pin = getpass.getpass("ใส่รหัส PIN เพื่อใช้บอท: ")
        except Exception:
            pin = input("ใส่รหัส PIN เพื่อใช้บอท: ")
        if verify(pin):
            return True
        print(f"  รหัสไม่ถูกต้อง (เหลืออีก {MAX_TRIES - i - 1} ครั้ง)")
    return False


def check_pin_gui(parent=None):
    """หน้าต่างถามรหัส (customtkinter) — คืน True เมื่อถูก, False เมื่อยกเลิก/ครบครั้ง

    เป็น modal เล็กๆ กรอกรหัสแล้ว Enter — เกินจำนวนครั้ง/ปิดหน้าต่าง = ไม่ผ่าน
    """
    import customtkinter as ctk

    state = {"ok": False, "tries": 0}
    own = parent is None
    win = ctk.CTkToplevel(parent) if parent is not None else ctk.CTk()
    win.title("ใส่รหัส PIN")
    win.geometry("320x210")
    win.resizable(False, False)
    try:
        win.attributes("-topmost", True)
    except Exception:
        pass

    ctk.CTkLabel(win, text="🔒 ใส่รหัส PIN เพื่อใช้บอท",
                 font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(24, 6))
    msg = ctk.CTkLabel(win, text="กรอกรหัสแล้วกด Enter", text_color="#8a8a8a")
    msg.pack()
    entry = ctk.CTkEntry(win, show="•", width=180, justify="center",
                         font=ctk.CTkFont(size=20))
    entry.pack(pady=12)
    entry.focus()

    def submit(_=None):
        if verify(entry.get()):
            state["ok"] = True
            win.destroy()
            return
        state["tries"] += 1
        left = MAX_TRIES - state["tries"]
        entry.delete(0, "end")
        if left <= 0:
            msg.configure(text="รหัสไม่ถูกต้อง — ปิดโปรแกรม", text_color="#e05555")
            win.after(900, win.destroy)
        else:
            msg.configure(text=f"รหัสไม่ถูกต้อง (เหลืออีก {left} ครั้ง)",
                          text_color="#e05555")

    entry.bind("<Return>", submit)
    ctk.CTkButton(win, text="ยืนยัน", command=submit, height=36).pack(fill="x", padx=24)
    win.protocol("WM_DELETE_WINDOW", win.destroy)

    if own:
        win.mainloop()
    else:
        parent.wait_window(win)
    return state["ok"]
