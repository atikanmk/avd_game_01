from openpyxl import Workbook
from openpyxl.styles import (PatternFill, Font, Alignment, Border, Side,
                              GradientFill)
from openpyxl.utils import get_column_letter

wb = Workbook()

# ─── สี ───────────────────────────────────────────────────────────────────────
GREEN_DARK  = "1a3a0a"
GREEN_MID   = "2d6b14"
GREEN_LIGHT = "c8e6c9"
YELLOW      = "ffdd00"
RED         = "c0392b"
BLUE        = "1a5276"
ORANGE      = "e67e22"
WHITE       = "FFFFFF"
DARK_TEXT   = "1a1a1a"
GRAY_BG     = "f5f5f5"
HUNTER_BG   = "d6eaf8"
NERD_BG     = "fde8e8"
WILD_BG     = "fef9e7"
STEP_BG     = "eafaf1"

def fill(hex_color):
    return PatternFill("solid", fgColor=hex_color)

def border_all(thin=True):
    s = Side(style="thin" if thin else "medium", color="cccccc")
    return Border(left=s, right=s, top=s, bottom=s)

def font(bold=False, color=DARK_TEXT, size=11, name="Cordia New"):
    return Font(bold=bold, color=color, size=size, name=name)

def center(wrap=True):
    return Alignment(horizontal="center", vertical="center", wrap_text=wrap)

def left(wrap=True):
    return Alignment(horizontal="left", vertical="center", wrap_text=wrap)

# ──────────────────────────────────────────────────────────────────────────────
# Sheet 1 : ภาพรวม
# ──────────────────────────────────────────────────────────────────────────────
ws1 = wb.active
ws1.title = "📋 ภาพรวมเกม"
ws1.sheet_view.showGridLines = False
ws1.column_dimensions["A"].width = 3
ws1.column_dimensions["B"].width = 26
ws1.column_dimensions["C"].width = 55
ws1.column_dimensions["D"].width = 3

for r in range(1, 60):
    ws1.row_dimensions[r].height = 22

# ── หัวเรื่อง ──
ws1.merge_cells("B1:C1")
c = ws1["B1"]
c.value = "🏃 หนุ่มแว่นหนีคนป่า — คู่มือเกม Multiplayer"
c.font = Font(bold=True, size=20, color=WHITE, name="Cordia New")
c.fill = fill(GREEN_DARK)
c.alignment = center()
ws1.row_dimensions[1].height = 46

ws1.merge_cells("B2:C2")
c = ws1["B2"]
c.value = "hunwaen-multiplayer.surge.sh"
c.font = Font(bold=False, size=12, color=YELLOW, name="Cordia New")
c.fill = fill(GREEN_MID)
c.alignment = center()

# ── เส้นคั่น ──
for col in "BC":
    ws1[f"{col}3"].fill = fill(YELLOW)
    ws1.row_dimensions[3].height = 4

# ── หัวหมวด helper ──
def section(ws, row, icon, title, bg=GREEN_MID):
    ws.merge_cells(f"B{row}:C{row}")
    c = ws[f"B{row}"]
    c.value = f"  {icon}  {title}"
    c.font = Font(bold=True, size=13, color=WHITE, name="Cordia New")
    c.fill = fill(bg)
    c.alignment = left(wrap=False)
    ws.row_dimensions[row].height = 28

def row_kv(ws, row, key, val, key_bg=GREEN_LIGHT, val_bg=WHITE):
    c = ws[f"B{row}"]
    c.value = key
    c.font = font(bold=True, size=12)
    c.fill = fill(key_bg)
    c.alignment = left()
    c.border = border_all()

    c2 = ws[f"C{row}"]
    c2.value = val
    c2.font = font(size=12)
    c2.fill = fill(val_bg)
    c2.alignment = left()
    c2.border = border_all()

section(ws1, 4, "🎮", "ข้อมูลทั่วไป")
row_kv(ws1, 5,  "ชื่อเกม",       "หนุ่มแว่นหนีคนป่า Multiplayer")
row_kv(ws1, 6,  "แพลตฟอร์ม",    "เว็บเบราว์เซอร์ (PC / iPad / มือถือ)")
row_kv(ws1, 7,  "จำนวนผู้เล่น", "2–6 คน (ออนไลน์ P2P)")
row_kv(ws1, 8,  "เทคโนโลยี",    "HTML5 Canvas + PeerJS WebRTC")
row_kv(ws1, 9,  "ลิงก์",        "https://hunwaen-multiplayer.surge.sh")

section(ws1, 11, "👥", "บทบาทผู้เล่น", bg=RED)
row_kv(ws1, 12, "🤓 หนุ่มแว่น (1 คน)",  "ถูกสุ่มอัตโนมัติ — วิ่งหนีไปถึงทางออก 🚪", val_bg=NERD_BG)
row_kv(ws1, 13, "🪖 นายพราน (ที่เหลือ)", "คลิก/แตะ canvas เพื่อยิงคนป่าช่วยหนุ่มแว่น", val_bg=HUNTER_BG)
row_kv(ws1, 14, "👹 คนป่า (AI)",          "spawn เพิ่มตลอด — วิ่งไล่หนุ่มแว่น HP 3 แต้ม", val_bg=WILD_BG)

section(ws1, 16, "🏆", "เงื่อนไขชนะ/แพ้", bg=ORANGE)
row_kv(ws1, 17, "✅ ชนะ",   "หนุ่มแว่นวิ่งถึงประตู EXIT ได้สำเร็จ")
row_kv(ws1, 18, "❌ แพ้",   "หนุ่มแว่นโดนเกเร 3 ครั้ง (หมด HP)")

section(ws1, 20, "📊", "ระบบ HUD", bg=BLUE)
row_kv(ws1, 21, "❤️ Lives",    "HP ของหนุ่มแว่น (เริ่มต้น 3)")
row_kv(ws1, 22, "💀 Kills",    "จำนวนคนป่าที่นายพรานยิงได้ (ของตัวเอง)")
row_kv(ws1, 23, "⏱ Time",     "เวลาที่ใช้ในการเล่น (วินาที)")
row_kv(ws1, 24, "📍 Progress", "แถบความคืบหน้าการวิ่งของหนุ่มแว่น (0–100%)")

# ──────────────────────────────────────────────────────────────────────────────
# Sheet 2 : ขั้นตอนการเล่น
# ──────────────────────────────────────────────────────────────────────────────
ws2 = wb.create_sheet("🕹️ ขั้นตอนการเล่น")
ws2.sheet_view.showGridLines = False
ws2.column_dimensions["A"].width = 3
ws2.column_dimensions["B"].width = 8    # เลขขั้นตอน
ws2.column_dimensions["C"].width = 30   # หัวข้อ
ws2.column_dimensions["D"].width = 52   # รายละเอียด
ws2.column_dimensions["E"].width = 3

# หัว
ws2.merge_cells("B1:D1")
c = ws2["B1"]
c.value = "🕹️ ขั้นตอนการเล่นเกม — หนุ่มแว่นหนีคนป่า"
c.font = Font(bold=True, size=18, color=WHITE, name="Cordia New")
c.fill = fill(GREEN_DARK)
c.alignment = center()
ws2.row_dimensions[1].height = 44

# หัวคอลัมน์
headers = ["ขั้นที่", "หัวข้อ", "รายละเอียด"]
cols = ["B", "C", "D"]
for col, h in zip(cols, headers):
    c = ws2[f"{col}2"]
    c.value = h
    c.font = Font(bold=True, size=13, color=WHITE, name="Cordia New")
    c.fill = fill(GREEN_MID)
    c.alignment = center()
    c.border = border_all()
ws2.row_dimensions[2].height = 28

steps = [
    # (step, phase_color, title, detail)
    ("1", GREEN_MID,  "เปิดเว็บไซต์",
     "เปิด https://hunwaen-multiplayer.surge.sh\nบน Chrome / Safari ทุกอุปกรณ์"),
    ("2", GREEN_MID,  "ใส่ชื่อผู้เล่น",
     "พิมพ์ชื่อของคุณในช่อง 'ชื่อของคุณ' (ระบบสุ่มชื่อให้แล้ว)"),
    ("3", GREEN_MID,  "สร้างหรือเข้าห้อง",
     "🏠 สร้างห้อง → ได้รหัส 6 ตัวอักษร → แชร์ให้เพื่อน\n🚪 เข้าห้อง → ใส่รหัสที่ได้รับ → กดเข้าร่วม"),
    ("4", GREEN_MID,  "ห้องรอ (Lobby)",
     "รอเพื่อนเข้ามาครบ\nเจ้าของห้อง (Host) จะเห็นปุ่ม ▶ เริ่มเกม"),
    ("5", ORANGE,     "Host กดเริ่มเกม",
     "ระบบสุ่มบทบาทให้ทุกคนอัตโนมัติ\n1 คน → หนุ่มแว่น | ที่เหลือ → นายพราน"),
    ("6", RED,        "หนุ่มแว่น: วิ่งหนี!",
     "💻 PC: กด W A S D หรือ ↑ ← ↓ →\n📱 iPad/มือถือ: ใช้ Virtual Joystick ซ้ายมือ\nเป้าหมาย: วิ่งไปถึงประตู EXIT ทางขวาสุด"),
    ("7", BLUE,       "นายพราน: ยิงช่วย!",
     "💻 PC: ขยับเมาส์เล็ง → คลิกซ้ายเพื่อยิง\n📱 iPad/มือถือ: แตะ canvas เพื่อยิง หรือกดปุ่ม 🎯\nยิงคนป่าให้ตายก่อนถึงหนุ่มแว่น (HP 3 แต้ม)"),
    ("8", "7a5c10",   "คนป่า (AI) โจมตี",
     "คนป่า spawn ต่อเนื่อง วิ่งตรงหาหนุ่มแว่น\nหากเกเรหนุ่มแว่น → เสีย 1 HP + ช่วง invincible 2.5 วิ\nยิ่งเวลาผ่านไป คนป่า spawn เร็วขึ้นเรื่อยๆ"),
    ("9", GREEN_MID,  "ชนะ / แพ้",
     "✅ ชนะ: หนุ่มแว่นถึง EXIT → แสดงผลลัพธ์\n❌ แพ้: HP หมด → เกมจบ\nเห็น Leaderboard นายพราน (จัดอันดับยิงได้)"),
    ("10", GREEN_DARK, "กลับห้องรอ",
     "กดปุ่ม 🔄 กลับห้องรอ → เล่นรอบใหม่\nหรือกด 🏠 กลับเมนูหลัก"),
]

for i, (step, bg, title, detail) in enumerate(steps):
    r = i + 3
    ws2.row_dimensions[r].height = 52

    c1 = ws2[f"B{r}"]
    c1.value = step
    c1.font = Font(bold=True, size=16, color=WHITE, name="Cordia New")
    c1.fill = fill(bg)
    c1.alignment = center(wrap=False)
    c1.border = border_all()

    c2 = ws2[f"C{r}"]
    c2.value = title
    c2.font = Font(bold=True, size=13, color=DARK_TEXT, name="Cordia New")
    c2.fill = fill(STEP_BG if i % 2 == 0 else GRAY_BG)
    c2.alignment = left()
    c2.border = border_all()

    c3 = ws2[f"D{r}"]
    c3.value = detail
    c3.font = Font(size=12, color=DARK_TEXT, name="Cordia New")
    c3.fill = fill(STEP_BG if i % 2 == 0 else GRAY_BG)
    c3.alignment = left()
    c3.border = border_all()

# ──────────────────────────────────────────────────────────────────────────────
# Sheet 3 : ปุ่มควบคุม
# ──────────────────────────────────────────────────────────────────────────────
ws3 = wb.create_sheet("🎮 ปุ่มควบคุม")
ws3.sheet_view.showGridLines = False
ws3.column_dimensions["A"].width = 3
ws3.column_dimensions["B"].width = 18
ws3.column_dimensions["C"].width = 22
ws3.column_dimensions["D"].width = 36
ws3.column_dimensions["E"].width = 3

ws3.merge_cells("B1:D1")
c = ws3["B1"]
c.value = "🎮 ปุ่มควบคุม & อุปกรณ์"
c.font = Font(bold=True, size=18, color=WHITE, name="Cordia New")
c.fill = fill(BLUE)
c.alignment = center()
ws3.row_dimensions[1].height = 44

controls = [
    ("อุปกรณ์", "ปุ่ม/การสัมผัส", "ผล", GREEN_MID, True),
    # หนุ่มแว่น
    ("💻 PC (หนุ่มแว่น)", "W / ↑", "วิ่งขึ้น", NERD_BG, False),
    ("💻 PC (หนุ่มแว่น)", "S / ↓", "วิ่งลง", NERD_BG, False),
    ("💻 PC (หนุ่มแว่น)", "A / ←", "วิ่งซ้าย", NERD_BG, False),
    ("💻 PC (หนุ่มแว่น)", "D / →", "วิ่งขวา", NERD_BG, False),
    ("📱 Touch (หนุ่มแว่น)", "Virtual Joystick ซ้าย", "เคลื่อนที่ทุกทิศทาง", NERD_BG, False),
    # นายพราน
    ("💻 PC (นายพราน)", "เลื่อนเมาส์", "เล็งเป้าหมาย (crosshair)", HUNTER_BG, False),
    ("💻 PC (นายพราน)", "คลิกซ้าย / Space", "ยิงกระสุน", HUNTER_BG, False),
    ("📱 Touch (นายพราน)", "แตะ Canvas", "เล็ง + ยิง", HUNTER_BG, False),
    ("📱 Touch (นายพราน)", "ปุ่ม 🎯 ขวาล่าง", "ยิงกระสุน", HUNTER_BG, False),
]

for i, row_data in enumerate(controls):
    r = i + 2
    ws3.row_dimensions[r].height = 30
    dev, btn, result, bg, is_header = row_data

    for col, val in zip(["B", "C", "D"], [dev, btn, result]):
        c = ws3[f"{col}{r}"]
        c.value = val
        c.font = Font(bold=is_header, size=13 if is_header else 12,
                      color=WHITE if is_header else DARK_TEXT, name="Cordia New")
        c.fill = fill(GREEN_MID if is_header else bg)
        c.alignment = center() if is_header else left()
        c.border = border_all()

# ──────────────────────────────────────────────────────────────────────────────
# Sheet 4 : Tips
# ──────────────────────────────────────────────────────────────────────────────
ws4 = wb.create_sheet("💡 เคล็ดลับ")
ws4.sheet_view.showGridLines = False
ws4.column_dimensions["A"].width = 3
ws4.column_dimensions["B"].width = 6
ws4.column_dimensions["C"].width = 68
ws4.column_dimensions["D"].width = 3

ws4.merge_cells("B1:C1")
c = ws4["B1"]
c.value = "💡 เคล็ดลับการเล่น"
c.font = Font(bold=True, size=18, color=WHITE, name="Cordia New")
c.fill = fill(ORANGE)
c.alignment = center()
ws4.row_dimensions[1].height = 44

tips = [
    ("🤓", "หนุ่มแว่น", "อย่าวิ่งตรงๆ! หลบซิกแซ็กเพื่อให้คนป่าตามยาก"),
    ("🤓", "หนุ่มแว่น", "ใช้ช่วง invincible (กระพริบ) วิ่งผ่านกลุ่มคนป่า"),
    ("🤓", "หนุ่มแว่น", "วิ่งขึ้น-ลงเพื่อกวนทิศทางคนป่าขณะวิ่งไปข้างหน้า"),
    ("🪖", "นายพราน", "เน้นยิงคนป่าที่อยู่ใกล้หนุ่มแว่นที่สุดก่อน"),
    ("🪖", "นายพราน", "กระสุนบินตรง — เล็งล่วงหน้า (lead the target)"),
    ("🪖", "นายพราน", "คนป่า HP 3 แต้ม ยิง 3 นัดตาย — อย่าเสียกระสุน"),
    ("👥", "ทีม",       "สื่อสารกัน! นายพรานคุมซีกขวา หนุ่มแว่นเลือกเส้นทาง"),
    ("⏱️", "ทั่วไป",   "ยิ่งเวลานานขึ้น คนป่า spawn เร็วขึ้นมาก — รีบวิ่ง!"),
    ("🌐", "เน็ต",     "ใช้ PeerJS WebRTC — ต้องการอินเทอร์เน็ตทั้งสองฝั่ง"),
    ("📱", "iPad",     "ใช้ Safari / Chrome เวอร์ชันล่าสุด เพื่อประสิทธิภาพดีที่สุด"),
]

for i, (icon, role, tip) in enumerate(tips):
    r = i + 2
    ws4.row_dimensions[r].height = 34
    bg = NERD_BG if role == "หนุ่มแว่น" else HUNTER_BG if role == "นายพราน" else STEP_BG if i % 2 == 0 else GRAY_BG

    c1 = ws4[f"B{r}"]
    c1.value = icon
    c1.font = Font(size=18)
    c1.fill = fill(bg)
    c1.alignment = center()
    c1.border = border_all()

    c2 = ws4[f"C{r}"]
    c2.value = f"[{role}]  {tip}"
    c2.font = Font(size=13, name="Cordia New", color=DARK_TEXT)
    c2.fill = fill(bg)
    c2.alignment = left()
    c2.border = border_all()

# ── บันทึก ──
out = "/Users/atk/Desktop/Prj_game_kungling/คู่มือเกม_หนุ่มแว่นหนีคนป่า.xlsx"
wb.save(out)
print("✅ บันทึกแล้ว:", out)
