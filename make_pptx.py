from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import copy

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

W = prs.slide_width
H = prs.slide_height

# ── สี ────────────────────────────────────────────────────────────────────────
C_BG       = RGBColor(0x1a, 0x3a, 0x0a)
C_GREEN    = RGBColor(0x2d, 0x6b, 0x14)
C_LGREEN   = RGBColor(0x55, 0xaa, 0x22)
C_YELLOW   = RGBColor(0xff, 0xdd, 0x00)
C_RED      = RGBColor(0xc0, 0x39, 0x2b)
C_BLUE     = RGBColor(0x1a, 0x52, 0x76)
C_ORANGE   = RGBColor(0xe6, 0x7e, 0x22)
C_WHITE    = RGBColor(0xff, 0xff, 0xff)
C_NERD     = RGBColor(0xfd, 0xe8, 0xe8)
C_HUNTER   = RGBColor(0xd6, 0xea, 0xf8)
C_WILD     = RGBColor(0xfe, 0xf9, 0xe7)
C_DARK     = RGBColor(0x1a, 0x1a, 0x1a)
C_CARD     = RGBColor(0x0a, 0x22, 0x05)

blank_layout = prs.slide_layouts[6]  # blank

# ── helpers ───────────────────────────────────────────────────────────────────
def add_rect(slide, left, top, width, height, fill_rgb, alpha_line=False):
    shape = slide.shapes.add_shape(1, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    shape.line.fill.background()
    return shape

def add_text(slide, text, left, top, width, height,
             font_size=20, bold=False, color=C_WHITE,
             align=PP_ALIGN.LEFT, font_name="Cordia New", wrap=True):
    txb = slide.shapes.add_textbox(left, top, width, height)
    tf  = txb.text_frame
    tf.word_wrap = wrap
    p   = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font_name
    return txb

def bg(slide):
    add_rect(slide, 0, 0, W, H, C_BG)

def title_bar(slide, title, subtitle=""):
    add_rect(slide, 0, 0, W, Inches(1.35), C_CARD)
    add_rect(slide, 0, Inches(1.25), W, Inches(0.12), C_YELLOW)
    add_text(slide, title,
             Inches(.35), Inches(.07), W - Inches(.7), Inches(.95),
             font_size=40, bold=True, color=C_YELLOW, align=PP_ALIGN.LEFT)
    if subtitle:
        add_text(slide, subtitle,
                 Inches(.38), Inches(.88), W - Inches(.7), Inches(.42),
                 font_size=17, color=RGBColor(0xcc,0xff,0xaa), align=PP_ALIGN.LEFT)

def step_card(slide, x, y, w, h, num, icon, head, body, fill_c, num_c):
    add_rect(slide, x, y, w, h, fill_c)
    # number badge
    add_rect(slide, x, y, Inches(.55), h, num_c)
    add_text(slide, str(num), x+Inches(.04), y, Inches(.48), h,
             font_size=26, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
    # icon
    add_text(slide, icon, x+Inches(.6), y+Inches(.06), Inches(.55), h,
             font_size=28, align=PP_ALIGN.CENTER)
    # head
    add_text(slide, head, x+Inches(1.18), y+Inches(.08), w-Inches(1.28), Inches(.38),
             font_size=18, bold=True, color=C_DARK, align=PP_ALIGN.LEFT)
    # body
    add_text(slide, body, x+Inches(1.18), y+Inches(.42), w-Inches(1.28), h-Inches(.48),
             font_size=14, color=C_DARK, align=PP_ALIGN.LEFT)

# ══════════════════════════════════════════════════════════════════════════════
# Slide 1 : ปก
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(blank_layout)
bg(s)
# gradient bar top
add_rect(s, 0, 0, W, Inches(.18), C_YELLOW)
add_rect(s, 0, H-Inches(.18), W, Inches(.18), C_YELLOW)

add_text(s, "🏃", Inches(5.6), Inches(.4), Inches(2), Inches(2),
         font_size=90, align=PP_ALIGN.CENTER)

add_text(s, "หนุ่มแว่นหนีคนป่า",
         Inches(.5), Inches(2.4), W-Inches(1), Inches(1.3),
         font_size=64, bold=True, color=C_YELLOW, align=PP_ALIGN.CENTER)

add_text(s, "MULTIPLAYER",
         Inches(.5), Inches(3.55), W-Inches(1), Inches(.7),
         font_size=34, bold=True, color=C_LGREEN, align=PP_ALIGN.CENTER)

add_text(s, "คู่มือขั้นตอนการเล่น  |  2–6 ผู้เล่น  |  PC & iPad",
         Inches(.5), Inches(4.3), W-Inches(1), Inches(.55),
         font_size=20, color=C_WHITE, align=PP_ALIGN.CENTER)

add_rect(s, Inches(3.5), Inches(5.05), Inches(6.33), Inches(.72), C_GREEN)
add_text(s, "🌐  hunwaen-multiplayer.surge.sh",
         Inches(3.5), Inches(5.05), Inches(6.33), Inches(.72),
         font_size=22, bold=True, color=C_YELLOW, align=PP_ALIGN.CENTER)

add_text(s, "🤓 หนุ่มแว่น   🪖 นายพราน   👹 คนป่า",
         Inches(.5), Inches(5.95), W-Inches(1), Inches(.55),
         font_size=22, color=RGBColor(0xaa,0xff,0x88), align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════════════════
# Slide 2 : บทบาทผู้เล่น
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(blank_layout)
bg(s)
title_bar(s, "👥  บทบาทผู้เล่น", "ระบบสุ่มบทบาทอัตโนมัติทุกรอบ")

roles = [
    ("🤓", "หนุ่มแว่น", "1 คน (สุ่ม)", C_RED,
     "• วิ่งหนีจากซ้ายไปขวาสุด\n• เป้าหมาย: ถึงประตู EXIT 🚪\n• มี HP 3 แต้ม\n• โดนเกเร → เสีย 1 HP",
     RGBColor(0xfd,0xe8,0xe8)),
    ("🪖", "นายพราน", "คนที่เหลือ", C_BLUE,
     "• ยิงคนป่าเพื่อปกป้องหนุ่มแว่น\n• คลิก/แตะ Canvas เพื่อยิง\n• นับคะแนน kills ของตัวเอง\n• ไม่มี HP — ไม่โดนโจมตี",
     RGBColor(0xd6,0xea,0xf8)),
    ("👹", "คนป่า (AI)", "Spawn อัตโนมัติ", C_ORANGE,
     "• วิ่งตรงหาหนุ่มแว่นตลอดเวลา\n• HP = 3 แต้ม (ยิง 3 นัดตาย)\n• spawn เร็วขึ้นตามเวลา\n• ตายแล้วแสดงอนิเมชัน",
     RGBColor(0xfe,0xf9,0xe7)),
]

cw = Inches(3.8)
for i,(icon,name,count,nc,desc,fc) in enumerate(roles):
    x = Inches(.4) + i*(cw+Inches(.25))
    y = Inches(1.55)
    ch = Inches(5.6)
    add_rect(s, x, y, cw, ch, fc)
    add_rect(s, x, y, cw, Inches(.5), nc)
    add_text(s, count, x, y+Inches(.06), cw, Inches(.4),
             font_size=16, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
    add_text(s, icon, x, y+Inches(.55), cw, Inches(1.1),
             font_size=72, align=PP_ALIGN.CENTER)
    add_text(s, name, x, y+Inches(1.65), cw, Inches(.7),
             font_size=26, bold=True, color=C_DARK, align=PP_ALIGN.CENTER)
    add_rect(s, x+Inches(.15), y+Inches(2.35), cw-Inches(.3), Inches(.04), nc)
    add_text(s, desc, x+Inches(.18), y+Inches(2.48), cw-Inches(.3), Inches(2.9),
             font_size=16, color=C_DARK, align=PP_ALIGN.LEFT)

# ══════════════════════════════════════════════════════════════════════════════
# Slide 3 : ขั้นตอน 1–5
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(blank_layout)
bg(s)
title_bar(s, "🕹️  ขั้นตอนการเล่น  (1–5)", "ตั้งแต่เปิดเว็บ → เริ่มเกม")

steps_a = [
    (1, "🌐", "เปิดเว็บไซต์",    "ไปที่ hunwaen-multiplayer.surge.sh\nบน Chrome / Safari ทุกอุปกรณ์",       C_GREEN,  C_LGREEN),
    (2, "✏️", "ใส่ชื่อผู้เล่น",  "พิมพ์ชื่อในช่อง 'ชื่อของคุณ'\n(ระบบสุ่มชื่อให้อัตโนมัติแล้ว)",        C_GREEN,  C_LGREEN),
    (3, "🏠", "สร้างหรือเข้าห้อง","สร้างห้อง → ได้รหัส 6 ตัว → แชร์เพื่อน\nเข้าห้อง → ใส่รหัสที่ได้รับ",  C_BLUE,   RGBColor(0x21,0x8b,0xc0)),
    (4, "⏳", "ห้องรอ (Lobby)",   "รอเพื่อนเข้ามาครบ\nHost เห็นปุ่ม ▶ เริ่มเกม",                          C_BLUE,   RGBColor(0x21,0x8b,0xc0)),
    (5, "🎲", "Host กดเริ่มเกม", "ระบบสุ่มบทบาทอัตโนมัติ\n1 คน → หนุ่มแว่น  |  ที่เหลือ → นายพราน",    C_ORANGE, RGBColor(0xf3,0x9c,0x12)),
]

cw = Inches(2.3)
cy = Inches(1.48)
ch = Inches(5.7)
for i,(num,icon,head,body,fc,nc) in enumerate(steps_a):
    x = Inches(.28) + i*(cw+Inches(.14))
    step_card(s, x, cy, cw, ch, num, icon, head, body,
              RGBColor(0xea,0xfa,0xf1) if i%2==0 else RGBColor(0xf5,0xf5,0xf5), nc)

# ══════════════════════════════════════════════════════════════════════════════
# Slide 4 : ขั้นตอน 6–10
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(blank_layout)
bg(s)
title_bar(s, "🕹️  ขั้นตอนการเล่น  (6–10)", "ระหว่างเกม → จบเกม")

steps_b = [
    (6,  "🤓", "หนุ่มแว่น: วิ่ง!", "PC: WASD / ลูกศร\niPad: Virtual Joystick ซ้ายมือ\nเป้าหมาย: EXIT ทางขวาสุด", C_RED,   RGBColor(0xc0,0x39,0x2b)),
    (7,  "🪖", "นายพราน: ยิงช่วย!","PC: เมาส์เล็ง + คลิกซ้ายยิง\niPad: แตะ Canvas หรือปุ่ม 🎯\nยิง 3 นัด = คนป่าตาย",        C_BLUE,  RGBColor(0x21,0x8b,0xc0)),
    (8,  "👹", "คนป่าโจมตี",       "spawn ต่อเนื่องทั้งเกม\nชนหนุ่มแว่น → เสีย 1 HP\nยิ่งนาน ยิ่ง spawn เร็ว",             C_ORANGE,RGBColor(0xf3,0x9c,0x12)),
    (9,  "🏆", "ชนะ / แพ้",        "✅ ชนะ: หนุ่มแว่นถึง EXIT\n❌ แพ้: โดนเกเร HP หมด\nดู Leaderboard นายพราน",                   C_GREEN, C_LGREEN),
    (10, "🔄", "เล่นรอบใหม่",      "กด 🔄 กลับห้องรอ\nหรือ 🏠 กลับเมนูหลัก\nบทบาทถูกสุ่มใหม่ทุกรอบ",                   C_GREEN, C_LGREEN),
]

for i,(num,icon,head,body,fc,nc) in enumerate(steps_b):
    x = Inches(.28) + i*(cw+Inches(.14))
    step_card(s, x, cy, cw, ch, num, icon, head, body,
              RGBColor(0xea,0xfa,0xf1) if i%2==0 else RGBColor(0xf5,0xf5,0xf5), nc)

# ══════════════════════════════════════════════════════════════════════════════
# Slide 5 : ปุ่มควบคุม
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(blank_layout)
bg(s)
title_bar(s, "🎮  ปุ่มควบคุม", "รองรับ PC, iPad และมือถือ")

def ctrl_section(slide, x, y, w, h, title, color, items):
    add_rect(slide, x, y, w, Inches(.48), color)
    add_text(slide, title, x, y+Inches(.04), w, Inches(.42),
             font_size=20, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
    iy = y + Inches(.52)
    ih = (h - Inches(.56)) / len(items)
    for j,(btn,result) in enumerate(items):
        bg_c = RGBColor(0xea,0xfa,0xf1) if j%2==0 else RGBColor(0xf5,0xf5,0xf5)
        add_rect(slide, x, iy, w, ih, bg_c)
        add_text(slide, btn,    x+Inches(.08), iy, Inches(1.6), ih,
                 font_size=15, bold=True, color=C_DARK, align=PP_ALIGN.LEFT)
        add_text(slide, result, x+Inches(1.7),  iy, w-Inches(1.78), ih,
                 font_size=15, color=C_DARK, align=PP_ALIGN.LEFT)
        iy += ih

nerd_pc = [("W / ↑","วิ่งขึ้น"),("S / ↓","วิ่งลง"),("A / ←","วิ่งซ้าย"),("D / →","วิ่งขวา")]
nerd_touch = [("Joystick ซ้าย","เคลื่อนที่ทุกทิศ")]
hunter_pc = [("เลื่อนเมาส์","เล็งเป้าหมาย"),("คลิกซ้าย","ยิงกระสุน"),("Space","ยิงกระสุน")]
hunter_touch = [("แตะ Canvas","เล็ง + ยิง"),("ปุ่ม 🎯 ขวาล่าง","ยิงกระสุน")]

ctrl_section(s, Inches(.3),  Inches(1.45), Inches(3.0), Inches(4.4),
             "🤓 หนุ่มแว่น — PC", C_RED, nerd_pc)
ctrl_section(s, Inches(3.45), Inches(1.45), Inches(3.0), Inches(2.0),
             "🤓 หนุ่มแว่น — iPad", C_RED, nerd_touch)
ctrl_section(s, Inches(6.6),  Inches(1.45), Inches(3.0), Inches(4.4),
             "🪖 นายพราน — PC", C_BLUE, hunter_pc)
ctrl_section(s, Inches(9.75), Inches(1.45), Inches(3.28), Inches(2.8),
             "🪖 นายพราน — iPad", C_BLUE, hunter_touch)

# note
add_rect(s, Inches(.3), Inches(6.05), W-Inches(.6), Inches(.9), C_CARD)
add_text(s, "📌  กด F11 เพื่อ Fullscreen บน PC | เกมปรับขนาดอัตโนมัติตามหน้าจอ (Scale to Fit)",
         Inches(.35), Inches(6.08), W-Inches(.7), Inches(.82),
         font_size=17, color=C_YELLOW, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════════════════
# Slide 6 : เคล็ดลับ
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(blank_layout)
bg(s)
title_bar(s, "💡  เคล็ดลับการเล่น", "ชนะได้ง่ายขึ้นด้วย tips เหล่านี้")

tips = [
    ("🤓", C_RED,    "อย่าวิ่งตรงๆ! หลบซิกแซ็กเพื่อให้คนป่าตามยาก"),
    ("🤓", C_RED,    "ใช้ช่วง invincible (กระพริบ) วิ่งฝ่ากลุ่มคนป่า"),
    ("🪖", C_BLUE,   "เน้นยิงคนป่าที่ใกล้หนุ่มแว่นที่สุดก่อน"),
    ("🪖", C_BLUE,   "กระสุนบินตรง — เล็งล่วงหน้า (lead the target)"),
    ("🪖", C_BLUE,   "คนป่า HP 3 แต้ม ยิง 3 นัดตาย — ไม่ต้องยิงซ้ำ"),
    ("👥", C_GREEN,  "สื่อสารกัน! ให้นายพรานคุมซีกขวา หนุ่มแว่นเลือกเส้นทาง"),
    ("⏱️", C_ORANGE, "ยิ่งเวลานาน คนป่า spawn เร็วมาก — รีบวิ่งอย่าช้า!"),
    ("🎯", C_ORANGE, "นายพรานยิงได้ทุกทิศ ไม่ต้องวิ่งตาม — ยืนนิ่งเล็งดีกว่า"),
]

cols = 2
cw2 = Inches(5.9)
ch2 = Inches(.82)
for i, (icon, nc, tip) in enumerate(tips):
    col = i % cols
    row = i // cols
    x = Inches(.3) + col*(cw2+Inches(.3))
    y = Inches(1.5) + row*(ch2+Inches(.1))
    bg_c = RGBColor(0xea,0xfa,0xf1) if i%2==0 else RGBColor(0xf5,0xf5,0xf5)
    add_rect(s, x, y, cw2, ch2, bg_c)
    add_rect(s, x, y, Inches(.62), ch2, nc)
    add_text(s, icon, x, y, Inches(.62), ch2,
             font_size=26, align=PP_ALIGN.CENTER, color=C_WHITE)
    add_text(s, tip, x+Inches(.68), y+Inches(.1), cw2-Inches(.74), ch2-Inches(.2),
             font_size=16, color=C_DARK, align=PP_ALIGN.LEFT)

# ══════════════════════════════════════════════════════════════════════════════
# Slide 7 : Flow Chart ขั้นตอน
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(blank_layout)
bg(s)
title_bar(s, "🔄  Flow การเล่นแบบย่อ", "ภาพรวมลำดับการเล่นทั้งหมด")

flow = [
    ("🌐 เปิดเว็บ", C_GREEN),
    ("✏️ ใส่ชื่อ", C_GREEN),
    ("🏠 สร้าง/เข้าห้อง", C_BLUE),
    ("⏳ รอใน Lobby", C_BLUE),
    ("🎲 Host เริ่มเกม\n(สุ่มบทบาท)", C_ORANGE),
    ("🎮 เล่นเกม\nหนุ่มแว่น+นายพราน", RGBColor(0x1a,0x52,0x76)),
    ("🏆 จบเกม\n(ชนะ/แพ้)", C_RED),
    ("🔄 เล่นรอบใหม่", C_GREEN),
]

bw = Inches(1.35)
bh = Inches(.88)
sx = Inches(.45)
sy = Inches(1.6)
gap = Inches(.22)

for i, (lbl, fc) in enumerate(flow):
    x = sx + i*(bw+gap)
    add_rect(s, x, sy, bw, bh, fc)
    add_text(s, lbl, x, sy, bw, bh,
             font_size=14, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER)
    if i < len(flow)-1:
        ax = x+bw+Inches(.03)
        ay = sy+bh/2 - Inches(.06)
        add_text(s, "▶", ax, ay, gap, Inches(.3),
                 font_size=18, bold=True, color=C_YELLOW, align=PP_ALIGN.CENTER)

# WIN / LOSE branches
add_rect(s, Inches(.45), Inches(2.8), Inches(5.8), Inches(.06), C_YELLOW)

# win box
add_rect(s, Inches(.4), Inches(3.0), Inches(5.7), Inches(1.8), RGBColor(0x0a,0x3a,0x0a))
add_text(s, "✅  หนุ่มแว่นถึง EXIT",
         Inches(.45), Inches(3.08), Inches(5.6), Inches(.5),
         font_size=22, bold=True, color=C_YELLOW)
add_text(s, "• แสดงหน้า Result + Leaderboard นายพราน\n• ดูอันดับ Kills ของแต่ละ นายพราน",
         Inches(.5), Inches(3.6), Inches(5.5), Inches(1.1),
         font_size=16, color=C_WHITE)

# lose box
add_rect(s, Inches(6.8), Inches(3.0), Inches(6.22), Inches(1.8), RGBColor(0x3a,0x0a,0x0a))
add_text(s, "❌  หนุ่มแว่นโดนเกเร HP หมด",
         Inches(6.85), Inches(3.08), Inches(6.1), Inches(.5),
         font_size=22, bold=True, color=RGBColor(0xff,0x88,0x88))
add_text(s, "• แสดงหน้า Result\n• ดูเวลาที่อยู่รอด + Kills ของแต่ละ นายพราน",
         Inches(6.9), Inches(3.6), Inches(6.0), Inches(1.1),
         font_size=16, color=C_WHITE)

# replay
add_rect(s, Inches(3.5), Inches(5.05), Inches(6.33), Inches(.72), C_GREEN)
add_text(s, "🔄  กด 'กลับห้องรอ' เพื่อเล่นรอบใหม่ — บทบาทสุ่มใหม่ทุกรอบ!",
         Inches(3.5), Inches(5.05), Inches(6.33), Inches(.72),
         font_size=18, bold=True, color=C_YELLOW, align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════════════════════════════════════
# Slide 8 : ปิดท้าย
# ══════════════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(blank_layout)
bg(s)
add_rect(s, 0, 0, W, Inches(.18), C_YELLOW)
add_rect(s, 0, H-Inches(.18), W, Inches(.18), C_YELLOW)

add_text(s, "🎉", Inches(5.7), Inches(.5), Inches(2), Inches(1.5),
         font_size=88, align=PP_ALIGN.CENTER)
add_text(s, "พร้อมเล่นแล้ว!",
         Inches(.5), Inches(2.0), W-Inches(1), Inches(1.2),
         font_size=58, bold=True, color=C_YELLOW, align=PP_ALIGN.CENTER)
add_text(s, "ชวนเพื่อนมาเล่นด้วยกัน — 2 ถึง 6 คน",
         Inches(.5), Inches(3.15), W-Inches(1), Inches(.7),
         font_size=26, color=C_WHITE, align=PP_ALIGN.CENTER)
add_rect(s, Inches(3.3), Inches(4.1), Inches(6.73), Inches(.9), C_GREEN)
add_text(s, "🌐  hunwaen-multiplayer.surge.sh",
         Inches(3.3), Inches(4.1), Inches(6.73), Inches(.9),
         font_size=28, bold=True, color=C_YELLOW, align=PP_ALIGN.CENTER)
add_text(s, "🤓 หนุ่มแว่น  —  🪖 นายพราน  —  👹 คนป่า",
         Inches(.5), Inches(5.3), W-Inches(1), Inches(.6),
         font_size=22, color=RGBColor(0xaa,0xff,0x88), align=PP_ALIGN.CENTER)
add_text(s, "สร้างด้วย HTML5 Canvas + PeerJS WebRTC",
         Inches(.5), Inches(6.1), W-Inches(1), Inches(.5),
         font_size=16, color=RGBColor(0x88,0x88,0x88), align=PP_ALIGN.CENTER)

# ── บันทึก ────────────────────────────────────────────────────────────────────
out = "/Users/atk/Desktop/Prj_game_kungling/ขั้นตอนการเล่น_หนุ่มแว่นหนีคนป่า.pptx"
prs.save(out)
print("✅ บันทึกแล้ว:", out)
