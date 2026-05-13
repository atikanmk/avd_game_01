"""สร้าง gameplay demo video — หนุ่มแว่นหนีคนป่า Multiplayer"""
import math, random, numpy as np, imageio
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
FPS  = 30
WORLD_W = 4200
EXIT_X  = 4040

# ── สี ────────────────────────────────────────────────────────────────────────
BG      = (26, 58, 10)
GRASS   = (45, 90, 20)
ROAD    = (100, 80, 30)
TREE_T  = (92, 51, 23)
TREE_D  = (26, 92, 8)
TREE_L  = (38, 122, 16)
TREE_H  = (50, 160, 22)
YELLOW  = (255, 221, 0)
RED     = (192, 57, 43)
BLUE    = (26, 82, 118)
ORANGE  = (230, 126, 34)
WHITE   = (255, 255, 255)
BLACK   = (0,   0,   0)
SKIN    = (255, 221, 176)
SKIND   = (200, 164, 110)
SHIRT_W = (240, 240, 255)
PANTS_N = (40, 60, 140)
VEST    = (107, 90, 42)
HAT     = (74, 48, 16)
WILD_SK = (198, 134, 66)
WILD_H  = (44, 20, 0)
LGREEN  = (85, 170, 34)
NERD_BG = (60, 10, 10, 200)
HUNTER_BG=(10,30,60,200)
LABEL_BG= (0,0,0,180)

random.seed(99)
TREES  = [(random.randint(0,WORLD_W), random.choice([40,55,H-90,H-65]), .7+random.random()*.7) for _ in range(110)]
BUSHES = [(random.randint(0,WORLD_W), 80+random.randint(0,H-160), 8+random.randint(0,14)) for _ in range(80)]

# ── font (system fallback) ───────────────────────────────────────────────────
def get_font(size, bold=False):
    for path in [
        "/System/Library/Fonts/Supplemental/Tahoma.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Arial.ttf",
    ]:
        try: return ImageFont.truetype(path, size)
        except: pass
    return ImageFont.load_default()

F_BIG   = get_font(56, bold=True)
F_MED   = get_font(28, bold=True)
F_SM    = get_font(20)
F_TINY  = get_font(15)
F_HUGE  = get_font(90, bold=True)

# ── draw helpers ─────────────────────────────────────────────────────────────
def rr(draw, xy, r, fill, outline=None):
    """rounded rect via pieslice trick (simple bbox rect fallback)"""
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline)

def circle(draw, cx, cy, r, fill):
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=fill)

def rect(draw, x, y, w, h, fill, outline=None):
    draw.rectangle([x, y, x+w, y+h], fill=fill, outline=outline)

def txt(draw, text, x, y, font, color=WHITE, anchor="lt", shadow=True):
    if shadow:
        draw.text((x+2, y+2), text, font=font, fill=(0,0,0,180), anchor=anchor)
    draw.text((x, y), text, font=font, fill=color, anchor=anchor)

# ── scene elements ────────────────────────────────────────────────────────────
def draw_bg(draw, cam):
    draw.rectangle([0,0,W,H], fill=BG)
    draw.rectangle([0,H//2-70,W,H//2+70], fill=ROAD)
    px = int((-cam % 70 + 70) % 70)
    while px < W:
        draw.rectangle([px, H//2-6, px+46, H//2+6], fill=(80,55,10))
        px += 70
    for bx,by,br in BUSHES:
        sx = bx - cam
        if -40 < sx < W+40:
            circle(draw, sx, by, br, (42,96,16))
            circle(draw, sx-int(br*.3), by-int(br*.3), int(br*.7), (58,128,32))

def draw_tree(draw, sx, sy, s):
    tw, th = int(10*s), int(38*s)
    draw.rectangle([sx-int(tw/2), sy, sx+int(tw/2), sy+th], fill=TREE_T)
    r = int(27*s)
    circle(draw, sx, sy, r, TREE_D)
    circle(draw, sx-int(7*s), sy+int(3*s), int(19*s), TREE_L)
    circle(draw, sx+int(5*s), sy-int(5*s), int(15*s), TREE_H)

def draw_exit(draw, ex, ey):
    # glow
    for r in [100,80,60]:
        a = int(18*(100-r)/100+3)
        circle(draw, ex+30, ey, r, (60,60,10))
    # posts
    rect(draw, ex-6, ey-86, 13, 86, (139,105,20))
    rect(draw, ex+57, ey-86, 13, 86, (139,105,20))
    # sign bg
    rr(draw, [ex-10, ey-91, ex+70, ey-76], 4, (160,120,32))
    rr(draw, [ex+2, ey-82, ex+58, ey-50], 6, (255,224,0))
    txt(draw, "EXIT", ex+10, ey-80, F_TINY, (180,0,0), shadow=False)

# ── character drawers ─────────────────────────────────────────────────────────
def draw_nerd(img, draw, cx, cy, frame=0, inv=False, flipped=False):
    if inv and (frame//2) % 2 == 1: return
    lb = int(math.sin(frame * math.pi/2) * 6)
    ox = cx; oy = cy
    if flipped:
        # mirror via paste
        tmp = Image.new("RGBA", img.size, (0,0,0,0))
        td  = ImageDraw.Draw(tmp)
        _nerd_body(td, cx, cy, frame, lb)
        tmp = tmp.crop([cx-40,cy-60,cx+40,cy+40])
        tmp = tmp.transpose(Image.FLIP_LEFT_RIGHT)
        img.paste(tmp, [cx-40,cy-60], tmp)
        return
    _nerd_body(draw, cx, cy, frame, lb)

def _nerd_body(draw, cx, cy, frame, lb):
    # shadow
    draw.ellipse([cx-16,cy+20,cx+16,cy+28], fill=(0,0,0,60))
    # legs
    rect(draw, cx-10, cy+10, 9, 18+lb, PANTS_N)
    rect(draw, cx+2,  cy+10, 9, 18-lb, PANTS_N)
    # shoes
    draw.ellipse([cx-14,cy+27+lb,cx+4, cy+35+lb], fill=(20,20,20))
    draw.ellipse([cx+3, cy+27-lb,cx+17,cy+35-lb], fill=(20,20,20))
    # shirt
    rr(draw, [cx-12,cy-8,cx+12,cy+12], 4, SHIRT_W)
    draw.line([cx,cy-8,cx,cy+10], fill=(200,200,210), width=1)
    # arms
    as_ = int(math.sin(frame*math.pi/2)*10)
    rect(draw, cx-20, cy-4, 8, 16, SHIRT_W)
    rect(draw, cx+12, cy-4, 8, 16, SHIRT_W)
    circle(draw, cx-16, cy+14, 5, SKIN)
    circle(draw, cx+16, cy+14, 5, SKIN)
    # head
    circle(draw, cx, cy-18, 13, SKIN)
    # hair
    draw.arc([cx-13,cy-31,cx+13,cy-11], 180, 0, fill=(30,30,30), width=12)
    # glasses
    rr(draw, [cx-12,cy-24,cx-2,cy-16], 3, (0,0,0,0), outline=(30,30,30))
    rr(draw, [cx+1, cy-24,cx+12,cy-16],3, (0,0,0,0), outline=(30,30,30))
    draw.line([cx-2,cy-20,cx+1,cy-20], fill=(30,30,30), width=2)
    circle(draw, cx-7, cy-20, 2, (40,40,40))
    circle(draw, cx+6, cy-20, 2, (40,40,40))
    # glasses shine
    circle(draw, cx-9, cy-23, 2, (200,230,255,180))
    # sweat
    circle(draw, cx+14, cy-24, 4, (100,200,255,200))
    circle(draw, cx+16, cy-18, 3, (100,200,255,180))

def draw_hunter(draw, cx, cy, frame=0, shooting=False, flipped=False):
    lb = int(math.sin(frame*math.pi/2)*5)
    # shadow
    draw.ellipse([cx-15,cy+20,cx+15,cy+28], fill=(0,0,0,60))
    # legs
    rect(draw, cx-10, cy+10, 9, 18+lb, (74,46,16))
    rect(draw, cx+2,  cy+10, 9, 18-lb, (74,46,16))
    draw.ellipse([cx-13,cy+27+lb,cx+5, cy+35+lb], fill=(30,30,30))
    draw.ellipse([cx+2, cy+27-lb,cx+16,cy+35-lb], fill=(30,30,30))
    # vest
    rr(draw, [cx-12,cy-8,cx+12,cy+12], 4, VEST)
    rect(draw, cx-2,cy-8,4,20, (58,44,14))
    # arm holding gun
    rect(draw, cx+11, cy-4, 8, 18, (200,160,112))
    if flipped:
        rect(draw, cx-19, cy-4, 8, 18, (200,160,112))
        rect(draw, cx-22, cy+4, 4, 26, (50,50,50))  # gun
        if shooting:
            circle(draw, cx-22, cy+4, 9, (255,200,0,200))
    else:
        rect(draw, cx-19, cy-4, 8, 18, (200,160,112))
        rect(draw, cx+15, cy+4, 4, 26, (50,50,50))
        if shooting:
            circle(draw, cx+20, cy+4, 9, (255,200,0,200))
    # head + hat
    circle(draw, cx, cy-18, 13, (200,160,112))
    rr(draw, [cx-12,cy-37,cx+12,cy-25], 3, HAT)
    draw.ellipse([cx-15,cy-30,cx+15,cy-24], fill=(90,56,20))
    rect(draw, cx-11,cy-36,22,4, (139,96,0))
    # eyes/moustache
    circle(draw, cx-5, cy-20, 2, (30,30,30))
    circle(draw, cx+5, cy-20, 2, (30,30,30))
    draw.arc([cx-6,cy-13,cx+6,cy-10], 0, 180, fill=(100,60,20), width=3)

def draw_wildman(draw, cx, cy, frame=0, hp=3, dead=False, dT=0):
    if dead:
        alpha = max(0, 1.0 - dT/2.0)
        # draw lying on side (rotated position)
        _wild_body(draw, cx+20, cy-10, frame, stun=False, dead=True)
        return
    lb = int(math.sin(frame*math.pi/2)*5)
    _wild_body(draw, cx, cy, frame)
    # HP bar
    if hp < 3:
        bw = 36
        rect(draw, cx-bw//2, cy-58, bw, 7, (0,0,0,180))
        col = (255,200,0) if hp==2 else (220,0,0)
        rect(draw, cx-bw//2, cy-58, int(bw*hp/3), 7, col)

def _wild_body(draw, cx, cy, frame, stun=False, dead=False):
    lb = int(math.sin(frame*math.pi/2)*5) if not dead else 0
    # legs
    rect(draw, cx-10, cy+2, 11, 18+lb, WILD_SK)
    rect(draw, cx+2,  cy+2, 11, 18-lb, WILD_SK)
    draw.ellipse([cx-14,cy+18+lb,cx+6, cy+26+lb], fill=(139,82,45))
    draw.ellipse([cx+2, cy+18-lb,cx+18,cy+26-lb], fill=(139,82,45))
    # loincloth
    draw.polygon([(cx-14,cy),(cx+14,cy),(cx+11,cy+14),(cx-11,cy+14)], fill=(139,69,19))
    # torso
    rr(draw, [cx-12,cy-18,cx+12,cy+2], 4, WILD_SK)
    draw.line([cx-8,cy-6,cx-2,cy-3], fill=(160,100,40), width=2)
    draw.line([cx+8,cy-6,cx+2,cy-3], fill=(160,100,40), width=2)
    # arms + club
    as_ = int(math.sin(frame*math.pi/2)*8)
    rect(draw, cx-20, cy-14, 9, 22, WILD_SK)
    rect(draw, cx+12, cy-14, 9, 22, WILD_SK)
    rect(draw, cx+16, cy+4, 6, 28, (80,50,20))  # club handle
    rect(draw, cx+12, cy+2, 12, 12, (100,65,25))  # club head
    # head
    circle(draw, cx, cy-28, 14, WILD_SK)
    # wild hair
    draw.arc([cx-14,cy-43,cx+14,cy-22], 180, 0, fill=WILD_H, width=14)
    draw.ellipse([cx-18,cy-32,cx-8, cy-18], fill=WILD_H)
    draw.ellipse([cx+8, cy-32,cx+18,cy-18], fill=WILD_H)
    # eyes
    if dead:
        draw.line([cx-9,cy-33,cx-5,cy-29], fill=(40,40,40), width=2)
        draw.line([cx-5,cy-33,cx-9,cy-29], fill=(40,40,40), width=2)
        draw.line([cx+5,cy-33,cx+9,cy-29], fill=(40,40,40), width=2)
        draw.line([cx+9,cy-33,cx+5,cy-29], fill=(40,40,40), width=2)
    else:
        circle(draw, cx-7, cy-30, 3, WHITE)
        circle(draw, cx+7, cy-30, 3, WHITE)
        circle(draw, cx-7, cy-30, 2, (20,20,20))
        circle(draw, cx+7, cy-30, 2, (20,20,20))
        draw.line([cx-10,cy-36,cx-5,cy-33], fill=WILD_H, width=2)
        draw.line([cx+10,cy-36,cx+5,cy-33], fill=WILD_H, width=2)
    # mouth (angry)
    draw.arc([cx-6,cy-23,cx+6,cy-17], 0, 180, fill=(80,0,0), width=2)
    if stun:
        txt(draw, "😵", cx-12, cy-55, F_SM)

def draw_bullet(draw, bx, by):
    draw.ellipse([bx-5, by-5, bx+5, by+5], fill=(255,238,0))
    draw.ellipse([bx-3, by-3, bx+3, by+3], fill=WHITE)

def draw_hud(draw, lives, kills, time_s, progress, role):
    # top bar
    draw.rectangle([0,0,W,50], fill=(0,0,0,180))
    # role badge
    role_col = RED if role=="nerd" else BLUE
    rr(draw, [8,6,180,44], 8, role_col)
    label = "🤓 หนุ่มแว่น" if role=="nerd" else "🪖 นายพราน"
    txt(draw, label, 18, 12, F_MED, WHITE, shadow=True)
    # lives
    txt(draw, f"❤  {lives}", 200, 12, F_MED, (255,100,100))
    txt(draw, f"💀  {kills}", 340, 12, F_MED, (255,200,80))
    txt(draw, f"⏱ {time_s:.0f}s", 480, 12, F_MED, (180,255,180))
    # progress bar
    bx,by,bw,bh = W-340, 12, 320, 26
    draw.rectangle([bx,by,bx+bw,by+bh], fill=(40,40,40,200), outline=(100,100,100))
    prog_w = int(bw * progress)
    if prog_w > 0:
        draw.rectangle([bx,by,bx+prog_w,by+bh],
                       fill=(int(255*(1-progress)),int(255*progress),0))
    txt(draw, "EXIT", bx+bw//2-18, by+3, F_TINY, WHITE, shadow=False)
    # progress dot
    if prog_w > 0:
        circle(draw, bx+prog_w, by+bh//2, 7, YELLOW)

def draw_crosshair(draw, ax, ay):
    c = (255,80,0,230)
    draw.line([ax-18,ay,ax+18,ay], fill=c, width=2)
    draw.line([ax,ay-18,ax,ay+18], fill=c, width=2)
    draw.ellipse([ax-10,ay-10,ax+10,ay+10], outline=c, width=2)

def draw_lobby_overlay(draw, players):
    rr(draw, [W//2-220, H//2-180, W//2+220, H//2+180], 18, (0,0,0,200))
    txt(draw, "🎮  LOBBY", W//2, H//2-160, F_MED, YELLOW, "mt")
    for i, (name, role) in enumerate(players):
        col = RED if role=="nerd" else BLUE if role=="hunter" else (80,80,80)
        rr(draw, [W//2-200, H//2-120+i*56, W//2+200, H//2-68+i*56], 8, col)
        badge = "🤓 หนุ่มแว่น" if role=="nerd" else "🪖 นายพราน" if role=="hunter" else "⏳ รอ..."
        txt(draw, f"{name}  —  {badge}", W//2, H//2-112+i*56, F_SM, WHITE, "lt")

def draw_title_overlay(draw, alpha_f):
    a = int(255*alpha_f)
    # dark overlay
    overlay = Image.new("RGBA",(W,H),(0,0,0,a))
    return overlay

def draw_result(draw, win, nerd_name, hunters, time_s):
    rr(draw, [W//2-300,H//2-220,W//2+300,H//2+220], 18, (0,0,0,220))
    title = "🎉  รอดแล้ว!" if win else "💀  โดนเกเร!"
    col = YELLOW if win else RED
    txt(draw, title, W//2, H//2-200, F_BIG, col, "mt")
    txt(draw, f"{nerd_name} {'วิ่งรอดใน' if win else 'โดนเกเรใน'} {time_s:.0f}s", W//2, H//2-140, F_MED, WHITE, "mt")
    txt(draw, "🏆 Leaderboard นายพราน", W//2-260, H//2-88, F_MED, YELLOW)
    for i,(name,kills) in enumerate(hunters):
        medal = ["🥇","🥈","🥉"][i] if i<3 else "▫"
        txt(draw, f"{medal} {name}  —  {kills} kills", W//2-240, H//2-48+i*46, F_MED, WHITE)

def float_text(draw, text, fx, fy, alpha_f):
    col = (255,255,255,int(255*alpha_f))
    txt(draw, text, fx, fy, F_MED, WHITE, "mt", shadow=True)

# ═══════════════════════════════════════════════════════════════════════════════
# GAME SIMULATION
# ═══════════════════════════════════════════════════════════════════════════════
class GameSim:
    def __init__(self):
        self.t       = 0.0
        self.cam     = 0.0
        # nerd
        self.nx      = 200.0
        self.ny      = float(H//2)
        self.nframe  = 0
        self.nfT     = 0.0
        self.nlives  = 3
        self.ninv    = 0.0
        # hunters (stationary cover positions)
        self.hunters = [
            dict(x=180, y=H//2-100, frame=0, fT=0, kills=0, name="กุ๊งกิ๊ง", shooting=False, sT=0),
            dict(x=180, y=H//2+100, frame=0, fT=0, kills=0, name="นาย A",     shooting=False, sT=0),
        ]
        # wildmen
        self.wilds   = []
        self.wid     = 0
        self.wTimer  = 2.5
        self.wIntvl  = 2.5
        # bullets
        self.bullets = []
        self.bid     = 0
        # floats
        self.floats  = []
        self.progress= 0.0
        self.phase   = "play"  # play / win / lose
        self.end_T   = 0.0
        self.rnd     = random.Random(42)

    def update(self, dt):
        if self.phase != "play": 
            self.end_T += dt; return
        self.t += dt
        self.wIntvl = max(1.2, 2.5 - self.t/25)
        # move nerd (scripted path)
        spd = 200
        # weave up/down
        target_y = H//2 + math.sin(self.t*1.1)*90
        dy = target_y - self.ny
        if abs(dy) > 4: self.ny += (dy/abs(dy))*min(abs(dy), spd*dt*0.5)
        self.nx += spd * dt * 0.75
        self.nx = min(self.nx, EXIT_X)
        # nerd animation
        self.nfT += dt
        if self.nfT > .11: self.nfT=0; self.nframe=(self.nframe+1)%4
        if self.ninv > 0: self.ninv -= dt
        self.cam = max(0, min(WORLD_W-W, self.nx - W*0.33))
        self.progress = min(1.0, (self.nx-200)/(EXIT_X-200))
        # hunters: animate + shoot nearby wild
        for hi, h in enumerate(self.hunters):
            h["fT"] += dt
            if h["fT"] > .15: h["fT"]=0; h["frame"]=(h["frame"]+1)%4
            if h["sT"] > 0: h["sT"] -= dt; h["shooting"] = h["sT"] > 0.12
            # find closest wild to nerd
            targets = [w for w in self.wilds if not w["dead"] and abs(w["x"]-self.nx)<500]
            if targets and h["sT"]<=0:
                tgt = min(targets, key=lambda w: abs(w["x"]-self.nx))
                wx,wy = tgt["x"], tgt["y"]
                hx,hy = h["x"]+self.cam, h["y"]
                dx,dy_ = wx-hx, wy-hy
                d = math.sqrt(dx*dx+dy_*dy_) or 1
                self.bullets.append(dict(id=self.bid,x=hx,y=hy,vx=dx/d*460,vy=dy_/d*460,life=1.4,owner=hi))
                self.bid+=1; h["sT"]=0.55
        # spawn wild
        self.wTimer -= dt
        if self.wTimer <= 0:
            self.wilds.append(dict(id=self.wid,
                x=self.nx+W*.42+80+self.rnd.random()*300,
                y=60+self.rnd.random()*(H-120),
                dir=-1,frame=0,fT=0,hf=0,st=0,hp=3,dead=False,dT=0,
                spd=80+self.rnd.random()*50))
            self.wid+=1; self.wTimer=self.wIntvl
        # update wilds
        for w in self.wilds:
            if w["dead"]: w["dT"]+=dt; continue
            if w["hf"]>0: w["hf"]-=dt
            if w["st"]>0: w["st"]-=dt; continue
            dx=self.nx-w["x"]; dy=self.ny-w["y"]
            d=math.sqrt(dx*dx+dy*dy) or 1
            w["x"]+=dx/d*w["spd"]*dt; w["y"]+=dy/d*w["spd"]*dt
            w["y"]=max(40,min(H-40,w["y"]))
            w["dir"]=-1 if dx<0 else 1
            w["fT"]+=dt
            if w["fT"]>.13: w["fT"]=0; w["frame"]=(w["frame"]+1)%4
            if d<28 and self.ninv<=0:
                self.nlives-=1; self.ninv=2.5; w["st"]=1.4
                self.floats.append(dict(x=self.nx,y=self.ny-60,text="💀 โดนเกเร!!",life=2.0))
                if self.nlives<=0: self.phase="lose"
        # clean dead wilds
        self.wilds=[w for w in self.wilds if not(w["dead"] and w["dT"]>2.0)]
        # update bullets
        for b in list(self.bullets):
            b["x"]+=b["vx"]*dt; b["y"]+=b["vy"]*dt; b["life"]-=dt
            if b["life"]<=0: self.bullets.remove(b); continue
            for w in self.wilds:
                if w["dead"]: continue
                if abs(b["x"]-w["x"])<24 and abs(b["y"]-w["y"])<24:
                    w["hp"]-=1; w["hf"]=.15
                    if w["hp"]<=0:
                        w["dead"]=True
                        ow=b.get("owner",0)
                        if 0<=ow<len(self.hunters): self.hunters[ow]["kills"]+=1
                        self.floats.append(dict(x=w["x"],y=w["y"]-36,text="+1 💀",life=1.2))
                    if b in self.bullets: self.bullets.remove(b)
                    break
        # floats
        for f in self.floats: f["y"]-=32*dt; f["life"]-=dt
        self.floats=[f for f in self.floats if f["life"]>0]
        # win
        if self.nx >= EXIT_X - 30: self.phase="win"

# ═══════════════════════════════════════════════════════════════════════════════
# RENDER A FRAME
# ═══════════════════════════════════════════════════════════════════════════════
def render_frame(sim, scene="game", extra=None):
    img  = Image.new("RGBA", (W,H), BG)
    base = Image.new("RGBA", (W,H), (0,0,0,0))
    draw = ImageDraw.Draw(img)

    if scene == "intro":
        # title screen
        draw.rectangle([0,0,W,H], fill=BG)
        # animated stars
        rng = random.Random(int(sim.t*8))
        for _ in range(80):
            sx,sy = rng.randint(0,W), rng.randint(0,H)
            r = rng.randint(1,3)
            circle(draw, sx, sy, r, (200,240,160))
        # big title
        txt(draw, "หนุ่มแว่นหนีคนป่า", W//2, 150, F_HUGE, YELLOW, "mt")
        txt(draw, "MULTIPLAYER", W//2, 280, F_BIG, LGREEN, "mt")
        txt(draw, "2–6 ผู้เล่น  |  PC & iPad", W//2, 360, F_MED, WHITE, "mt")
        # link box
        rr(draw,[W//2-260,420,W//2+260,465],12,C_GREEN if True else LGREEN)
        txt(draw,"hunwaen-multiplayer.surge.sh",W//2,425,F_SM,YELLOW,"mt",shadow=False)
        # characters
        _nerd_body(draw, W//2-160, 530, int(sim.t*8)%4, int(math.sin(sim.t*8)*6))
        draw_hunter(draw, W//2+160, 530, int(sim.t*6)%4, False)
        _wild_body(draw, W//2+0, 530, int(sim.t*7)%4)
        txt(draw, "🤓 หนุ่มแว่น", W//2-170, 580, F_TINY, RED, "mt", shadow=False)
        txt(draw, "🪖 นายพราน",   W//2+150, 580, F_TINY, BLUE, "mt", shadow=False)
        txt(draw, "👹 คนป่า",      W//2-10, 580,  F_TINY, ORANGE, "mt", shadow=False)
        return np.array(img.convert("RGB"))

    if scene == "lobby":
        draw.rectangle([0,0,W,H], fill=BG)
        _nerd_body(draw, W//2-200, H//2+80, int(sim.t*4)%4, 3)
        draw_hunter(draw, W//2+200, H//2+80, int(sim.t*4)%4)
        draw_lobby_overlay(draw, extra or [
            ("กุ๊งกิ๊ง","nerd"),("นาย A","hunter"),("Beam",""),
        ])
        return np.array(img.convert("RGB"))

    if scene == "role_reveal":
        draw.rectangle([0,0,W,H], fill=BG)
        role, name = extra
        col = RED if role=="nerd" else BLUE
        rr(draw,[W//2-280,H//2-160,W//2+280,H//2+160],18,col)
        icon = "🤓" if role=="nerd" else "🪖"
        txt(draw, f"{icon}  คุณคือ", W//2, H//2-140, F_BIG, WHITE, "mt")
        role_th = "หนุ่มแว่น!" if role=="nerd" else "นายพราน!"
        txt(draw, role_th, W//2, H//2-60, F_HUGE, YELLOW, "mt")
        txt(draw, name, W//2, H//2+60, F_BIG, WHITE, "mt")
        return np.array(img.convert("RGB"))

    # === GAME scene ===
    cam = int(sim.cam)
    draw_bg(draw, cam)
    # trees
    for tx,ty,ts in TREES:
        sx=tx-cam
        if -60<sx<W+60: draw_tree(draw, sx, ty, ts)
    # exit
    ex = EXIT_X-cam
    if -120<ex<W+120: draw_exit(draw, ex, H//2)
    # wildmen
    for w in sim.wilds:
        sx=int(w["x"]-cam)
        if -60<sx<W+60:
            draw_wildman(draw, sx, int(w["y"]), w["frame"], w["hp"], w["dead"], w["dT"])
    # nerd
    nsf = int(sim.ninv)
    nsx = int(sim.nx-cam)
    if not (sim.ninv>0 and int(sim.t*8)%2==1):
        _nerd_body(draw, nsx, int(sim.ny), sim.nframe, int(math.sin(sim.nframe*math.pi/2)*6))
    # hunters (draw at world pos relative to cam, they stay near left)
    for h in sim.hunters:
        hsx = h["x"]  # hunters' screen x (fixed relative, they don't move)
        draw_hunter(draw, hsx, h["y"], h["frame"], h["shooting"])
    # bullets
    for b in sim.bullets:
        bsx = int(b["x"]-cam)
        if 0<bsx<W: draw_bullet(draw, bsx, int(b["y"]))
    # floats
    for f in sim.floats:
        fsx = int(f["x"]-cam)
        if 0<fsx<W: float_text(draw, f["text"], fsx, int(f["y"]), min(1,f["life"]))
    # crosshair (hunter aims at nearest wild)
    targets=[w for w in sim.wilds if not w["dead"]]
    if targets:
        tgt=min(targets,key=lambda w:abs(w["x"]-sim.nx))
        draw_crosshair(draw, int(tgt["x"]-cam), int(tgt["y"]))
    # HUD
    draw_hud(draw, sim.nlives, sum(h["kills"] for h in sim.hunters),
             sim.t, sim.progress, "nerd")
    # player labels
    txt(draw, "กุ๊งกิ๊ง", nsx-24, int(sim.ny)-72, F_TINY, YELLOW)
    for h in sim.hunters:
        txt(draw, h["name"], h["x"]-24, h["y"]-62, F_TINY, (100,200,255))
    # result overlay
    if sim.phase in ("win","lose") and sim.end_T > 0.2:
        draw_result(draw, sim.phase=="win", "กุ๊งกิ๊ง",
                    [(h["name"],h["kills"]) for h in sorted(sim.hunters,key=lambda h:-h["kills"])],
                    sim.t)

    return np.array(img.convert("RGB"))

C_GREEN=(45,130,20)

# ═══════════════════════════════════════════════════════════════════════════════
# BUILD VIDEO
# ═══════════════════════════════════════════════════════════════════════════════
print("🎬 กำลังสร้างวิดีโอ...")
frames = []
sim = GameSim()
dt = 1/FPS

SECTIONS = [
    ("intro",        4.0),   # 4s title
    ("lobby",        3.0),   # 3s lobby
    ("role_nerd",    2.5),   # 2.5s role reveal nerd
    ("role_hunter",  2.5),   # 2.5s role reveal hunter
    ("game",        28.0),   # 28s gameplay
    ("result",       4.0),   # 4s result screen (forced)
]

total_frames = int(sum(d for _,d in SECTIONS)*FPS)
print(f"  รวม {total_frames} frames (~{sum(d for _,d in SECTIONS):.0f}s)")

current_t = 0
current_sec = 0
for sec_name, sec_dur in SECTIONS:
    n = int(sec_dur * FPS)
    for i in range(n):
        sim.t = current_t
        if sec_name == "intro":
            f = render_frame(sim, "intro")
        elif sec_name == "lobby":
            f = render_frame(sim, "lobby", [
                ("กุ๊งกิ๊ง","nerd"),("นาย A","hunter"),("Beam","hunter"),
            ])
        elif sec_name == "role_nerd":
            f = render_frame(sim, "role_reveal", ("nerd","กุ๊งกิ๊ง"))
        elif sec_name == "role_hunter":
            f = render_frame(sim, "role_reveal", ("hunter","นาย A"))
        elif sec_name == "game":
            if sim.phase == "play":
                sim.update(dt)
            f = render_frame(sim, "game")
        elif sec_name == "result":
            if sim.phase == "play": sim.phase = "win"
            sim.end_T = i/FPS + 0.3
            f = render_frame(sim, "game")
        frames.append(f)
        current_t += dt
        if i % (FPS*2) == 0:
            pct = (current_sec*int(sec_dur*FPS)+i) / total_frames * 100
            print(f"  [{pct:.0f}%] {sec_name} frame {i}/{n}", end="\r")
    current_sec += 1

out = "/Users/atk/Desktop/Prj_game_kungling/gameplay_demo.mp4"
print(f"\n💾 กำลังบันทึก {out} ...")
imageio.mimwrite(out, frames, fps=FPS, codec="libx264",
                 output_params=["-crf","20","-pix_fmt","yuv420p"])
print(f"✅ เสร็จแล้ว! {len(frames)} frames → {out}")
