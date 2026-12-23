# Generates the full picture book: 26 page illustrations (Pillow, flat cute-cartoon
# style, 2x supersampled), interior book.pdf (reportlab, 8.5x8.5 full bleed, text band
# overlaid), and a wraparound cover (front/spine/back).
# Used because Canva's AI image-generation tool is disabled by the team admin this run
# (same persistent block hit on 2026-12-22) -- see metadata.md for details.
import math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "images")
os.makedirs(IMG, exist_ok=True)

S = 2
PX = 2550
W = PX * S

# palette
FUR = (150, 103, 68); FUR_D = (122, 82, 52); CREAM = (250, 240, 216)
VEST = (250, 205, 78); VEST_D = (214, 168, 48); ANCHOR = (90, 110, 150)
PEBBLE = (130, 188, 224); PEBBLE_HI = (190, 226, 246)
SCARF = (233, 122, 78); SCARF_D = (203, 96, 56)
BEAVER = (168, 140, 110); BEAVER_D = (138, 112, 86); COAT = (255, 255, 255)
HEDGE = (176, 134, 94); HEDGE_SPIKE = (140, 102, 66)
BUNNY = (222, 196, 158); BUNNY_D = (196, 168, 130)
SKY1 = (174, 227, 245); SKY2 = (226, 246, 255)
RIVER1 = (120, 198, 224); RIVER2 = (176, 226, 240)
GRASS1 = (152, 206, 118); GRASS2 = (120, 182, 90)
REED = (94, 158, 86); WOOD = (196, 156, 108); WOOD_D = (160, 122, 78)
SUN = (255, 214, 92); SUN_GLOW = (255, 236, 160)
NAVY1 = (32, 44, 88); NAVY2 = (64, 80, 136); MOON = (240, 234, 200)
WHITE = (255, 255, 255); BLACK = (45, 42, 50)
PINK = (245, 170, 164); YELLOW = (250, 205, 78); RED = (222, 74, 62)
WALL = (255, 243, 222); FLOOR = (232, 206, 168); CUSHION = (247, 198, 150)

def circle(d, x, y, r, col):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def sky(d, c_top, c_bot, y0=0, y1=None):
    y1 = y1 or W
    for i in range(y0, y1, 4 * S):
        t = (i - y0) / max(1, (y1 - y0))
        c = tuple(int(a + (b - a) * t) for a, b in zip(c_top, c_bot))
        d.rectangle([0, i, W, i + 4 * S], fill=c)

def hills(d, base, col, bumps=3, amp=0.03):
    pts = [(0, W)]
    for i in range(0, W + 1, W // 60):
        y = base + math.sin(i / W * math.pi * bumps) * W * amp
        pts.append((i, y))
    pts.append((W, W))
    d.polygon(pts, fill=col)

def river(d, base, col, col2):
    d.rectangle([0, base, W, W], fill=col)
    for i in range(0, 8):
        y = base + W * 0.02 + i * W * 0.03
        x0 = (i * 137) % W
        d.arc([x0 - 0.9 * U, y - 0.25 * U, x0 + 0.9 * U, y + 0.25 * U], 200, 340, fill=col2, width=int(0.07 * U))

def cloud(d, x, y, s):
    for dx, dy, r in [(-1.1, 0.15, 0.75), (0, 0, 1), (1.1, 0.2, 0.7)]:
        circle(d, x + dx * s, y + dy * s, r * s, WHITE)

def sun(d, x, y, s):
    circle(d, x, y, s * 1.6, SUN_GLOW)
    circle(d, x, y, s * 1.15, SUN)

def reeds(d, x, y, s, n=3, col=REED):
    for k in range(n):
        xx = x + (k - n / 2) * 0.5 * s
        d.line([xx, y, xx + 0.15 * s, y - 2.6 * s], fill=col, width=int(0.14 * s))
    circle(d, x, y - 2.8 * s, 0.22 * s, (90, 70, 52))

def lily(d, x, y, s):
    d.ellipse([x - s, y - 0.35 * s, x + s, y + 0.35 * s], fill=(96, 162, 92))
    circle(d, x + 0.3 * s, y, 0.3 * s, PINK)

def flower(d, x, y, s, pet=PINK):
    d.line([x, y, x, y + 2.2 * s], fill=GRASS2, width=int(0.3 * s))
    for a in range(6):
        ang = a * math.pi / 3
        circle(d, x + math.cos(ang) * s, y + math.sin(ang) * s, 0.55 * s, pet)
    circle(d, x, y, 0.45 * s, YELLOW)

def grass_tuft(d, x, y, s, col=GRASS2):
    for k in (-1, 0, 1):
        d.line([x, y, x + k * 0.8 * s, y - 1.6 * s], fill=col, width=int(0.28 * s))

def sparkle(d, x, y, s, col=(255, 244, 180)):
    d.polygon([(x, y - s), (x + 0.25 * s, y - 0.25 * s), (x + s, y),
               (x + 0.25 * s, y + 0.25 * s), (x, y + s), (x - 0.25 * s, y + 0.25 * s),
               (x - s, y), (x - 0.25 * s, y - 0.25 * s)], fill=col)

def stars(d, pts, s=0.3):
    for sx, sy in pts:
        sparkle(d, W * sx, W * sy, s * U, (235, 235, 190))

# ---------- characters ----------

def _face(d, cx, cy, s, look=0.0, mouth="smile", eye_col=BLACK):
    for k in (-1, 1):
        ex = cx + 0.42 * s * k + look * 0.1 * s
        circle(d, ex, cy - 0.08 * s, 0.17 * s, eye_col)
        circle(d, ex + 0.05 * s, cy - 0.13 * s, 0.06 * s, WHITE)
    circle(d, cx - 0.55 * s, cy + 0.3 * s, 0.14 * s, PINK)
    circle(d, cx + 0.55 * s, cy + 0.3 * s, 0.14 * s, PINK)
    if mouth == "smile":
        d.arc([cx - 0.38 * s, cy + 0.18 * s, cx + 0.38 * s, cy + 0.62 * s], 15, 165, fill=BLACK, width=int(0.07 * s))
        d.rectangle([cx - 0.07 * s, cy + 0.42 * s, cx + 0.07 * s, cy + 0.52 * s], fill=WHITE)
    elif mouth == "gap":
        d.arc([cx - 0.4 * s, cy + 0.18 * s, cx + 0.4 * s, cy + 0.64 * s], 10, 170, fill=BLACK, width=int(0.07 * s))
        d.rectangle([cx - 0.3 * s, cy + 0.4 * s, cx - 0.06 * s, cy + 0.5 * s], fill=WHITE)
        d.rectangle([cx + 0.1 * s, cy + 0.4 * s, cx + 0.3 * s, cy + 0.5 * s], fill=WHITE)
    elif mouth == "worried":
        d.arc([cx - 0.3 * s, cy + 0.5 * s, cx + 0.3 * s, cy + 0.82 * s], 200, 340, fill=BLACK, width=int(0.07 * s))
    elif mouth == "open":
        d.ellipse([cx - 0.32 * s, cy + 0.2 * s, cx + 0.32 * s, cy + 0.72 * s], fill=(130, 70, 70))
        d.rectangle([cx - 0.28 * s, cy + 0.2 * s, cx + 0.28 * s, cy + 0.32 * s], fill=WHITE)
    elif mouth == "wide_gap":
        d.ellipse([cx - 0.34 * s, cy + 0.2 * s, cx + 0.34 * s, cy + 0.74 * s], fill=(130, 70, 70))
        d.rectangle([cx - 0.3 * s, cy + 0.2 * s, cx - 0.06 * s, cy + 0.3 * s], fill=WHITE)
        d.rectangle([cx + 0.1 * s, cy + 0.2 * s, cx + 0.3 * s, cy + 0.3 * s], fill=WHITE)
    elif mouth == "closed":
        d.line([cx - 0.18 * s, cy + 0.42 * s, cx + 0.18 * s, cy + 0.42 * s], fill=BLACK, width=int(0.06 * s))

def otter(d, x, y, s, vest=True, mouth="gap", look=0.0, pebble=False, lean=0.0,
          arms_up=False, toothbrush=False, sticker=False, holding_tooth=False):
    bx = x + lean * s
    # tail
    d.ellipse([bx - 0.4 * s, y + 1.0 * s, bx + 0.4 * s, y + 2.6 * s], fill=FUR_D)
    # body
    d.rounded_rectangle([bx - 1.3 * s, y - 0.4 * s, bx + 1.3 * s, y + 1.6 * s], 1.0 * s, fill=FUR)
    d.rounded_rectangle([bx - 0.85 * s, y + 0.1 * s, bx + 0.85 * s, y + 1.5 * s], 0.7 * s, fill=CREAM)
    if vest:
        d.rounded_rectangle([bx - 0.95 * s, y - 0.25 * s, bx + 0.95 * s, y + 1.0 * s], 0.5 * s, fill=VEST)
        d.rounded_rectangle([bx - 0.95 * s, y - 0.25 * s, bx - 0.55 * s, y + 1.0 * s], 0.4 * s, fill=VEST_D)
        d.rounded_rectangle([bx + 0.55 * s, y - 0.25 * s, bx + 0.95 * s, y + 1.0 * s], 0.4 * s, fill=VEST_D)
        # anchor patch
        ax, ay = bx, y + 0.25 * s
        d.line([ax, ay - 0.18 * s, ax, ay + 0.18 * s], fill=ANCHOR, width=int(0.06 * s))
        d.arc([ax - 0.15 * s, ay - 0.05 * s, ax + 0.15 * s, ay + 0.3 * s], 0, 180, fill=ANCHOR, width=int(0.06 * s))
        circle(d, ax, ay - 0.2 * s, 0.07 * s, ANCHOR)
        if sticker:
            circle(d, bx + 0.6 * s, y + 0.15 * s, 0.22 * s, YELLOW)
            for a in range(8):
                ang = a * math.pi / 4
                d.line([bx + 0.6 * s + math.cos(ang) * 0.22 * s, y + 0.15 * s + math.sin(ang) * 0.22 * s,
                        bx + 0.6 * s + math.cos(ang) * 0.34 * s, y + 0.15 * s + math.sin(ang) * 0.34 * s],
                       fill=YELLOW, width=int(0.05 * s))
    # arms
    if arms_up:
        for k in (-1, 1):
            d.line([bx + 0.9 * s * k, y + 0.1 * s, bx + 1.5 * s * k, y - 0.9 * s], fill=FUR, width=int(0.32 * s))
            circle(d, bx + 1.5 * s * k, y - 0.9 * s, 0.22 * s, FUR)
    else:
        for k in (-1, 1):
            d.line([bx + 0.95 * s * k, y + 0.3 * s, bx + 1.3 * s * k, y + 0.95 * s], fill=FUR, width=int(0.3 * s))
            circle(d, bx + 1.3 * s * k, y + 0.95 * s, 0.2 * s, FUR)
    if pebble:
        circle(d, bx + 1.3 * s, y + 0.95 * s, 0.22 * s, PEBBLE)
        circle(d, bx + 1.24 * s, y + 0.89 * s, 0.08 * s, PEBBLE_HI)
    if toothbrush:
        d.rectangle([bx - 1.5 * s, y + 0.6 * s, bx - 1.0 * s, y + 0.75 * s], fill=(120, 190, 210))
        d.rectangle([bx - 1.0 * s, y + 0.55 * s, bx - 0.85 * s, y + 0.8 * s], fill=WHITE)
    if holding_tooth:
        circle(d, bx - 1.3 * s, y + 0.5 * s, 0.14 * s, WHITE)
    # head
    hy = y - 1.05 * s
    circle(d, bx, hy, 0.95 * s, FUR)
    d.ellipse([bx - 0.55 * s, hy + 0.05 * s, bx + 0.55 * s, hy + 0.75 * s], fill=CREAM)
    for k in (-1, 1):
        circle(d, bx + 0.75 * s * k, hy - 0.6 * s, 0.22 * s, FUR)
        circle(d, bx + 0.75 * s * k, hy - 0.6 * s, 0.1 * s, (120, 82, 60))
    circle(d, bx, hy + 0.35 * s, 0.1 * s, (90, 62, 46))
    _face(d, bx, hy, s, look=look, mouth=mouth)

def mama_otter(d, x, y, s):
    d.ellipse([x - 0.5 * s, y + 1.1 * s, x + 0.5 * s, y + 2.9 * s], fill=FUR_D)
    d.rounded_rectangle([x - 1.55 * s, y - 0.5 * s, x + 1.55 * s, y + 1.9 * s], 1.15 * s, fill=FUR)
    d.rounded_rectangle([x - 1.0 * s, y + 0.1 * s, x + 1.0 * s, y + 1.8 * s], 0.8 * s, fill=CREAM)
    d.rounded_rectangle([x - 1.2 * s, y - 0.6 * s, x + 1.2 * s, y + 0.0 * s], 0.4 * s, fill=SCARF)
    d.rounded_rectangle([x + 0.5 * s, y - 0.2 * s, x + 1.2 * s, y + 0.7 * s], 0.3 * s, fill=SCARF_D)
    for k in (-1, 1):
        d.line([x + 1.1 * s * k, y + 0.4 * s, x + 1.5 * s * k, y + 1.1 * s], fill=FUR, width=int(0.34 * s))
        circle(d, x + 1.5 * s * k, y + 1.1 * s, 0.23 * s, FUR)
    hy = y - 1.3 * s
    circle(d, x, hy, 1.1 * s, FUR)
    d.ellipse([x - 0.62 * s, hy + 0.05 * s, x + 0.62 * s, hy + 0.85 * s], fill=CREAM)
    for k in (-1, 1):
        circle(d, x + 0.88 * s * k, hy - 0.72 * s, 0.25 * s, FUR)
        circle(d, x + 0.88 * s * k, hy - 0.72 * s, 0.11 * s, (120, 82, 60))
    circle(d, x, hy + 0.4 * s, 0.11 * s, (90, 62, 46))
    _face(d, x, hy, s * 1.1, mouth="smile")

def beaver(d, x, y, s, coat=True):
    d.ellipse([x - 0.55 * s, y + 1.3 * s, x + 0.55 * s, y + 2.0 * s], fill=BEAVER_D)
    d.rounded_rectangle([x - 1.5 * s, y - 0.4 * s, x + 1.5 * s, y + 1.8 * s], 1.1 * s, fill=BEAVER if not coat else COAT)
    if coat:
        d.rounded_rectangle([x - 0.2 * s, y - 0.3 * s, x + 0.2 * s, y + 1.6 * s], 0.1 * s, fill=(210, 212, 220))
        circle(d, x, y + 0.15 * s, 0.09 * s, SUN)
    for k in (-1, 1):
        d.line([x + 1.1 * s * k, y + 0.3 * s, x + 1.4 * s * k, y + 1.0 * s], fill=BEAVER, width=int(0.32 * s))
        circle(d, x + 1.4 * s * k, y + 1.0 * s, 0.2 * s, BEAVER)
    hy = y - 1.2 * s
    circle(d, x, hy, 1.0 * s, BEAVER)
    d.ellipse([x - 0.5 * s, hy + 0.05 * s, x + 0.5 * s, hy + 0.65 * s], fill=(214, 190, 158))
    for k in (-1, 1):
        circle(d, x + 0.75 * s * k, hy - 0.7 * s, 0.26 * s, BEAVER_D)
        circle(d, x + 0.75 * s * k, hy - 0.7 * s, 0.14 * s, (214, 190, 158))
    circle(d, x, hy + 0.3 * s, 0.1 * s, (90, 62, 46))
    for k in (-1, 1):
        circle(d, x + 0.4 * s * k, hy - 0.08 * s, 0.26 * s, (255, 255, 255, 255) if False else WHITE)
        d.ellipse([x + 0.4 * s * k - 0.26 * s, hy - 0.08 * s - 0.26 * s, x + 0.4 * s * k + 0.26 * s, hy - 0.08 * s + 0.26 * s],
                   outline=BLACK, width=int(0.05 * s))
        circle(d, x + 0.4 * s * k, hy - 0.08 * s, 0.1 * s, BLACK)
    d.line([x - 0.14 * s, hy - 0.08 * s, x + 0.14 * s, hy - 0.08 * s], fill=BLACK, width=int(0.05 * s))
    d.rectangle([x - 0.22 * s, hy + 0.5 * s, x - 0.06 * s, hy + 0.72 * s], fill=WHITE)
    d.rectangle([x + 0.06 * s, hy + 0.5 * s, x + 0.22 * s, hy + 0.72 * s], fill=WHITE)
    d.arc([x - 0.3 * s, hy + 0.35 * s, x + 0.3 * s, hy + 0.75 * s], 10, 170, fill=BLACK, width=int(0.05 * s))

def hedgehog(d, x, y, s):
    for a in range(-60, 61, 18):
        ang = math.radians(a - 90)
        d.polygon([(x + math.cos(ang) * 0.3 * s, y - 0.3 * s + math.sin(ang) * 0.3 * s),
                   (x + math.cos(ang) * 1.3 * s, y - 0.3 * s + math.sin(ang) * 1.3 * s - 0.4 * s),
                   (x + math.cos(ang + 0.25) * 0.3 * s, y - 0.3 * s + math.sin(ang + 0.25) * 0.3 * s)],
                  fill=HEDGE_SPIKE)
    circle(d, x, y, 0.95 * s, HEDGE)
    d.ellipse([x - 0.55 * s, y + 0.15 * s, x + 0.65 * s, y + 0.85 * s], fill=(214, 186, 150))
    circle(d, x + 0.45 * s, y + 0.35 * s, 0.14 * s, (90, 62, 46))
    _face(d, x + 0.1 * s, y - 0.1 * s, s * 0.8, mouth="smile")

def bunny(d, x, y, s):
    for k in (-0.35, 0.35):
        d.ellipse([x + k * s - 0.26 * s, y - 2.6 * s, x + k * s + 0.26 * s, y - 1.1 * s], fill=BUNNY)
        d.ellipse([x + k * s - 0.13 * s, y - 2.4 * s, x + k * s + 0.13 * s, y - 1.3 * s], fill=PINK)
    circle(d, x, y + 0.3 * s, 1.0 * s, BUNNY)
    d.ellipse([x - 0.5 * s, y + 0.55 * s, x + 0.5 * s, y + 1.1 * s], fill=CREAM)
    hy = y - 0.6 * s
    circle(d, x, hy, 0.78 * s, BUNNY)
    _face(d, x, hy, s * 0.75, mouth="smile")

# ---------- scenes ----------

def base_outdoor(sunset=False, river_line=False, bank=True):
    im = Image.new("RGB", (W, W))
    d = ImageDraw.Draw(im)
    if sunset:
        sky(d, (250, 170, 110), (255, 220, 150))
    else:
        sky(d, SKY1, SKY2)
    if bank:
        hills(d, W * 0.66, GRASS1, bumps=2, amp=0.02)
        hills(d, W * 0.74, GRASS2, bumps=3, amp=0.018)
    if river_line:
        river(d, W * 0.86, RIVER1, RIVER2)
    return im, d

def base_room(wall=WALL, floor=FLOOR, window=True, night=False):
    im = Image.new("RGB", (W, W))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, W * 0.78], fill=NAVY1 if night else wall)
    d.rectangle([0, W * 0.78, W, W], fill=floor)
    if window:
        circle(d, W * 0.5, W * 0.3, 1.6 * U, MOON if night else (255, 250, 238))
        circle(d, W * 0.5, W * 0.3, 1.3 * U, NAVY2 if night else SKY1)
        if night:
            circle(d, W * 0.56, W * 0.26, 0.4 * U, MOON)
    return im, d

U = W / 24

def save(im, name):
    im = im.resize((PX, PX), Image.LANCZOS)
    im.save(os.path.join(IMG, name), "PNG")
    print("saved", name)

def scene01():
    im, d = base_outdoor(river_line=True)
    sun(d, W * 0.84, W * 0.14, 1.5 * U)
    cloud(d, W * 0.18, W * 0.13, 1.2 * U)
    reeds(d, W * 0.08, W * 0.78, 1.6 * U); reeds(d, W * 0.92, W * 0.76, 1.6 * U)
    lily(d, W * 0.2, W * 0.9, 1.0 * U); lily(d, W * 0.78, W * 0.92, 1.1 * U)
    otter(d, W * 0.5, W * 0.78, 3.4 * U, mouth="gap", pebble=True)
    return im

def scene02():
    im, d = base_outdoor(river_line=True)
    sun(d, W * 0.82, W * 0.15, 1.1 * U)
    for fx in (0.12, 0.88):
        flower(d, W * fx, W * 0.68, 0.8 * U)
    otter(d, W * 0.5, W * 0.82, 2.6 * U, mouth="gap")
    for k, ex in enumerate((0.25, 0.38, 0.5)):
        circle(d, W * ex, W * 0.9, 0.3 * U, (235, 235, 210))
    return im

def scene03():
    im, d = base_room()
    d.rounded_rectangle([W * 0.6, W * 0.26, W * 0.82, W * 0.5], 0.08 * U, fill=(214, 186, 150))
    d.line([W * 0.68, W * 0.3, W * 0.68, W * 0.46], fill=(170, 140, 110), width=int(0.04 * U))
    circle(d, W * 0.72, W * 0.32, 0.06 * U, SCARF)
    mama_otter(d, W * 0.32, W * 0.72, 2.2 * U)
    otter(d, W * 0.54, W * 0.78, 1.9 * U, mouth="gap")
    return im

def scene04():
    im, d = base_room()
    otter(d, W * 0.52, W * 0.76, 2.6 * U, mouth="worried", pebble=True)
    mama_otter(d, W * 0.8, W * 0.74, 2.0 * U)
    return im

def scene05():
    im, d = base_outdoor(bank=True)
    sun(d, W * 0.85, W * 0.14, 1.0 * U)
    otter(d, W * 0.36, W * 0.8, 2.2 * U, mouth="open")
    mama_otter(d, W * 0.68, W * 0.78, 2.3 * U)
    for k, ex in enumerate(range(5)):
        circle(d, W * (0.6 + ex * 0.025), W * 0.5, 0.1 * U, (255, 255, 255))
    return im

def scene06():
    im, d = base_outdoor(river_line=True)
    sun(d, W * 0.8, W * 0.13, 1.0 * U)
    for fx in (0.15, 0.85):
        flower(d, W * fx, W * 0.66, 0.7 * U)
    mama_otter(d, W * 0.62, W * 0.78, 2.1 * U)
    otter(d, W * 0.4, W * 0.82, 1.9 * U, mouth="gap")
    d.rounded_rectangle([W * 0.46, W * 0.84, W * 0.56, W * 0.92], 0.1 * U, fill=WOOD)
    return im

def scene07():
    im, d = base_outdoor(river_line=True)
    sun(d, W * 0.86, W * 0.13, 1.0 * U)
    reeds(d, W * 0.06, W * 0.78, 1.4 * U)
    d.rounded_rectangle([W * 0.3, W * 0.4, W * 0.7, W * 0.78], 0.3 * U, fill=WOOD)
    d.ellipse([W * 0.3, W * 0.28, W * 0.7, W * 0.48], fill=WOOD_D)
    d.rounded_rectangle([W * 0.45, W * 0.55, W * 0.55, W * 0.78], 0.15 * U, fill=WOOD_D)
    circle(d, W * 0.5, W * 0.33, 0.35 * U, CREAM)
    d.ellipse([W * 0.42, W * 0.25, W * 0.58, W * 0.4], outline=WHITE, width=int(0.06 * U))
    otter(d, W * 0.2, W * 0.82, 1.8 * U, mouth="gap")
    mama_otter(d, W * 0.08, W * 0.8, 1.9 * U)
    return im

def scene08():
    im, d = base_outdoor(river_line=True)
    d.rounded_rectangle([W * 0.55, W * 0.3, W * 0.95, W * 0.78], 0.3 * U, fill=WOOD)
    otter(d, W * 0.38, W * 0.78, 2.6 * U, mouth="worried", pebble=True)
    mama_otter(d, W * 0.18, W * 0.76, 2.0 * U)
    return im

def scene09():
    im, d = base_room(wall=CUSHION, window=True)
    d.rounded_rectangle([W * 0.1, W * 0.6, W * 0.9, W * 0.78], 0.1 * U, fill=(240, 220, 190))
    bunny(d, W * 0.3, W * 0.74, 1.6 * U)
    hedgehog(d, W * 0.55, W * 0.76, 1.3 * U)
    otter(d, W * 0.82, W * 0.78, 1.7 * U, mouth="gap")
    return im

def scene10():
    im, d = base_room(wall=CUSHION)
    d.rounded_rectangle([W * 0.1, W * 0.62, W * 0.9, W * 0.8], 0.1 * U, fill=(240, 220, 190))
    hedgehog(d, W * 0.32, W * 0.76, 1.7 * U)
    otter(d, W * 0.62, W * 0.78, 1.9 * U, mouth="gap")
    mama_otter(d, W * 0.85, W * 0.75, 1.6 * U)
    return im

def scene11():
    im, d = base_room(wall=(245, 232, 210))
    d.rounded_rectangle([W * 0.35, W * 0.2, W * 0.75, W * 0.8], 0.15 * U, fill=WOOD_D)
    beaver(d, W * 0.55, W * 0.74, 2.3 * U)
    otter(d, W * 0.2, W * 0.8, 1.9 * U, mouth="gap", pebble=True)
    return im

def scene12():
    im, d = base_room(wall=(245, 232, 210))
    d.rounded_rectangle([W * 0.25, W * 0.5, W * 0.75, W * 0.9], 0.5 * U, fill=(214, 198, 220))
    d.rounded_rectangle([W * 0.3, W * 0.42, W * 0.7, W * 0.62], 0.4 * U, fill=(230, 218, 236))
    otter(d, W * 0.5, W * 0.6, 2.4 * U, mouth="gap", pebble=True)
    beaver(d, W * 0.84, W * 0.8, 1.7 * U)
    return im

def scene13():
    im, d = base_room(wall=(245, 232, 210))
    d.rounded_rectangle([W * 0.2, W * 0.52, W * 0.68, W * 0.9], 0.5 * U, fill=(214, 198, 220))
    beaver(d, W * 0.78, W * 0.72, 2.0 * U)
    circle(d, W * 0.55, W * 0.4, 0.3 * U, (220, 230, 240))
    d.ellipse([W * 0.5, W * 0.36, W * 0.6, W * 0.44], outline=BEAVER_D, width=int(0.04 * U))
    circle(d, W * 0.3, W * 0.38, 0.14 * U, YELLOW)
    otter(d, W * 0.42, W * 0.62, 2.2 * U, mouth="gap")
    return im

def scene14():
    im, d = base_room(wall=(245, 232, 210))
    d.rounded_rectangle([W * 0.2, W * 0.5, W * 0.72, W * 0.9], 0.5 * U, fill=(214, 198, 220))
    otter(d, W * 0.42, W * 0.58, 2.4 * U, mouth="open", lean=-0.1)
    mama_otter(d, W * 0.85, W * 0.78, 1.7 * U)
    beaver(d, W * 0.12, W * 0.78, 1.6 * U)
    return im

def scene15():
    im, d = base_room(wall=(245, 232, 210))
    d.rounded_rectangle([W * 0.2, W * 0.5, W * 0.72, W * 0.9], 0.5 * U, fill=(214, 198, 220))
    otter(d, W * 0.42, W * 0.58, 2.4 * U, mouth="gap")
    mama_otter(d, W * 0.85, W * 0.78, 1.6 * U)
    beaver(d, W * 0.12, W * 0.78, 1.5 * U)
    for sx, sy in [(0.28, 0.42), (0.55, 0.38)]:
        sparkle(d, W * sx, W * sy, 0.4 * U)
    return im

def scene16():
    im, d = base_room(wall=(245, 232, 210))
    d.rounded_rectangle([W * 0.2, W * 0.5, W * 0.72, W * 0.9], 0.5 * U, fill=(214, 198, 220))
    beaver(d, W * 0.12, W * 0.78, 1.5 * U)
    otter(d, W * 0.48, W * 0.6, 2.5 * U, mouth="gap", look=0.3)
    d.ellipse([W * 0.72, W * 0.42, W * 0.86, W * 0.56], fill=(230, 230, 236))
    d.ellipse([W * 0.75, W * 0.45, W * 0.83, W * 0.53], fill=(250, 240, 220))
    return im

def scene17():
    im, d = base_outdoor(bank=False)
    d.rectangle([0, 0, W, W], fill=(255, 238, 206))
    d.rounded_rectangle([W * 0.18, W * 0.48, W * 0.82, W * 0.92], 0.5 * U, fill=(214, 198, 220))
    otter(d, W * 0.5, W * 0.6, 3.0 * U, mouth="gap", pebble=True)
    return im

def scene18():
    im, d = base_room(wall=(245, 232, 210))
    beaver(d, W * 0.32, W * 0.74, 2.1 * U)
    otter(d, W * 0.66, W * 0.78, 2.2 * U, mouth="gap", toothbrush=True)
    mama_otter(d, W * 0.86, W * 0.74, 1.6 * U)
    return im

def scene19():
    im, d = base_room(wall=(245, 232, 210))
    beaver(d, W * 0.76, W * 0.76, 1.9 * U)
    otter(d, W * 0.4, W * 0.78, 2.6 * U, mouth="gap", sticker=True)
    return im

def scene20():
    im, d = base_room(wall=(245, 232, 210))
    otter(d, W * 0.5, W * 0.74, 2.8 * U, mouth="gap", sticker=True, arms_up=True)
    mama_otter(d, W * 0.84, W * 0.78, 1.6 * U)
    return im

def scene21():
    im, d = base_outdoor(river_line=True)
    sun(d, W * 0.84, W * 0.14, 1.0 * U)
    otter(d, W * 0.3, W * 0.8, 2.1 * U, mouth="gap", sticker=True)
    bunny(d, W * 0.55, W * 0.78, 1.7 * U)
    hedgehog(d, W * 0.72, W * 0.82, 1.4 * U)
    return im

def scene22():
    im, d = base_room(night=True, window=True)
    d.rounded_rectangle([W * 0.3, W * 0.68, W * 0.46, W * 0.9], 0.1 * U, fill=(70, 80, 96))
    d.ellipse([W * 0.5, W * 0.5, W * 0.72, W * 0.7], fill=(224, 226, 232))
    otter(d, W * 0.56, W * 0.76, 1.9 * U, mouth="gap", toothbrush=True)
    mama_otter(d, W * 0.84, W * 0.74, 1.6 * U)
    return im

def scene23():
    im, d = base_room(night=True, window=True)
    d.rounded_rectangle([W * 0.14, W * 0.62, W * 0.86, W * 0.92], 0.6 * U, fill=(90, 92, 150))
    stars(d, [(0.1, 0.15), (0.25, 0.08), (0.75, 0.1), (0.9, 0.18)])
    otter(d, W * 0.5, W * 0.72, 2.0 * U, mouth="closed", pebble=True)
    return im

def scene24():
    im, d = base_room(night=True, window=True)
    d.rounded_rectangle([W * 0.14, W * 0.62, W * 0.86, W * 0.92], 0.6 * U, fill=(90, 92, 150))
    stars(d, [(0.12, 0.14), (0.3, 0.08), (0.72, 0.1), (0.9, 0.2)])
    otter(d, W * 0.5, W * 0.68, 2.2 * U, mouth="open", holding_tooth=True, look=0.2)
    return im

def scene25():
    im, d = base_outdoor(sunset=True, river_line=True)
    sun(d, W * 0.5, W * 0.2, 1.8 * U)
    mama_otter(d, W * 0.22, W * 0.8, 1.9 * U)
    beaver(d, W * 0.4, W * 0.82, 1.6 * U)
    otter(d, W * 0.58, W * 0.78, 2.2 * U, mouth="gap", arms_up=True, holding_tooth=True)
    hedgehog(d, W * 0.76, W * 0.84, 1.4 * U)
    bunny(d, W * 0.88, W * 0.8, 1.5 * U)
    return im

def scene26():
    im, d = base_outdoor(sunset=True, river_line=True)
    sun(d, W * 0.3, W * 0.22, 2.0 * U)
    reeds(d, W * 0.08, W * 0.78, 1.5 * U)
    otter(d, W * 0.55, W * 0.78, 3.2 * U, mouth="gap", pebble=True, toothbrush=True)
    return im

SCENES = [scene01, scene02, scene03, scene04, scene05, scene06, scene07, scene08,
          scene09, scene10, scene11, scene12, scene13, scene14, scene15, scene16,
          scene17, scene18, scene19, scene20, scene21, scene22, scene23, scene24,
          scene25, scene26]

PAGE_TEXT = [
    None,
    "Ollie the otter loved to smile. He smiled at breakfast. He smiled at bath time. He smiled at everyone he met on the river.",
    "One morning, Mama Otter said, \u201cToday is a special day, Ollie. It's Tooth Check-Up Day!\u201d",
    "Ollie's big smile wobbled. \u201cA check-up? What's that? Will it be scary?\u201d",
    "Mama Otter smiled. \u201cIt's just a friendly visit to check your teeth. And we have our special trick \u2014 ready? Open wide, count to five!\u201d",
    "They packed Ollie's little basket with his blue pebble and his favorite striped towel, and set off down the sunny riverbank path.",
    "Past the lily pads, over the little wooden bridge, and around the bend \u2014 there it was: Dr. Beaver's Tooth Hut.",
    "Ollie's tummy felt a little wobbly. He squeezed his smooth blue pebble and took a deep breath.",
    "Inside, the waiting room was cozy and bright. A little hedgehog and a floppy-eared rabbit were waiting too, swinging their feet.",
    "\u201cI was nervous too,\u201d whispered the little hedgehog. \u201cBut it wasn't so bad!\u201d Ollie felt a tiny bit braver already.",
    "\u201cOllie?\u201d called a cheerful voice. \u201cCome on in \u2014 I'm Dr. Beaver!\u201d",
    "The big chair looked funny \u2014 it leaned back all by itself! Ollie climbed up and held his pebble tight.",
    "Dr. Beaver showed Ollie her tools. \u201cThis is my tickly mirror, and this is my counting light. Want to see them wiggle?\u201d",
    "\u201cReady for our trick?\u201d said Mama Otter. Ollie grinned. \u201cOpen wide, count to five!\u201d",
    "Dr. Beaver counted his teeth one by one. It tickled! Ollie giggled right in the big chair.",
    "\u201cYour teeth are doing a wonderful job,\u201d said Dr. Beaver. \u201cAnd look \u2014 this little wiggly one is almost ready to say goodbye!\u201d",
    "Ollie relaxed into the chair. It wasn't scary at all \u2014 it was actually kind of cozy.",
    "\u201cGreat job, Ollie!\u201d said Dr. Beaver, handing him a shiny new toothbrush. \u201cKeep brushing those smiles clean!\u201d",
    "Then Dr. Beaver gave him something extra special \u2014 a shiny \u201cBrave Smile\u201d sticker, shaped like a sunshine.",
    "Ollie hopped down from the chair. His tummy didn't feel wobbly anymore \u2014 it felt proud!",
    "On the walk home, Ollie waved his sticker at the little hedgehog and the floppy-eared rabbit. \u201cSee? It wasn't scary after all!\u201d",
    "That night, Ollie brushed his teeth with his shiny new toothbrush, all by himself, extra carefully.",
    "Snuggled in bed, Ollie thought about his Big Smile Day. New things weren't so scary once you tried them.",
    "In the middle of the night \u2014 wiggle, wiggle, POP! His loose tooth finally came out, right there on his pillow.",
    "In the morning, Ollie showed everyone his gap-toothed grin and his very first lost tooth. Mama Otter said it was the biggest, brightest smile she'd ever seen.",
    "The End. Remember: open wide, count to five \u2014 and smile big, every single day!",
]

def gen_images():
    for i, fn in enumerate(SCENES, 1):
        save(fn(), f"page-{i:02d}.png")

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def gen_pdf():
    from reportlab.pdfgen import canvas as pdfcanvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.lib.utils import simpleSplit
    pdfmetrics.registerFont(TTFont("Kid", FONT_REG))
    pdfmetrics.registerFont(TTFont("KidBold", FONT_BOLD))
    PT = 612
    c = pdfcanvas.Canvas(os.path.join(HERE, "book.pdf"), pagesize=(PT, PT))
    for i in range(1, 27):
        c.drawImage(os.path.join(IMG, f"page-{i:02d}.png"), 0, 0, PT, PT)
        if i == 1:
            c.setFont("KidBold", 40)
            for line, y in [("Ollie the Otter's", PT - 90), ("Big Smile Day", PT - 138)]:
                c.setFillColorRGB(0.2, 0.16, 0.12)
                c.drawCentredString(PT / 2 + 2, y - 2, line)
                c.setFillColorRGB(1, 1, 1)
                c.drawCentredString(PT / 2, y, line)
        else:
            text = PAGE_TEXT[i - 1]
            lines = simpleSplit(text, "Kid", 20, PT - 110)
            band_h = 34 + 26 * len(lines)
            c.setFillColorRGB(0.995, 0.975, 0.9)
            c.roundRect(36, 30, PT - 72, band_h, 14, stroke=0, fill=1)
            c.setFillColorRGB(0.2, 0.18, 0.22)
            c.setFont("Kid", 20)
            y = 30 + band_h - 38
            for ln in lines:
                c.drawCentredString(PT / 2, y, ln)
                y -= 26
        c.showPage()
    c.save()
    print("saved book.pdf")

def gen_cover():
    dpi = 300
    spine_in = 26 * 0.002252
    w_in = 0.125 * 2 + 8.5 * 2 + spine_in
    h_in = 8.5 + 0.25
    CW, CH = int(w_in * dpi * S), int(h_in * dpi * S)
    im = Image.new("RGB", (CW, CH))
    d = ImageDraw.Draw(im)
    sky(d, SKY1, SKY2, 0, CH)
    front = scene01().resize((int(8.75 * dpi * S), int(8.75 * dpi * S)), Image.LANCZOS)
    fx = int((0.125 + 8.5 + spine_in - 0.125) * dpi * S)
    im.paste(front, (fx, 0))
    bw = int((0.125 + 8.5) * dpi * S)
    d.rectangle([0, 0, bw, CH], fill=GRASS1)
    d.rounded_rectangle([int(bw * 0.12), int(CH * 0.2), int(bw * 0.88), int(CH * 0.7)],
                        int(0.2 * dpi * S), fill=CREAM)
    fb = ImageFont.truetype(FONT_REG, int(0.13 * dpi * S))
    blurb = ["It's Ollie the otter's first visit",
             "to the dentist, and his tummy",
             "feels jumpy!",
             "",
             "With a special trick \u2014 open wide,",
             "count to five \u2014 and some new",
             "friends, Ollie discovers his",
             "Big Smile Day isn't scary at all.",
             "",
             "A warm, read-aloud story about",
             "first-time jitters, for readers",
             "aged 3\u20138."]
    ty = int(CH * 0.24)
    for ln in blurb:
        d.text((bw // 2, ty), ln, font=fb, fill=(60, 54, 60), anchor="ma")
        ty += int(0.185 * dpi * S)
    otter(d, bw * 0.5, CH * 0.85, 0.5 * dpi * S, mouth="gap", pebble=True)
    sx = int((0.125 + 8.5) * dpi * S)
    d.rectangle([sx, 0, sx + int(spine_in * dpi * S), CH], fill=VEST_D)
    ft = ImageFont.truetype(FONT_BOLD, int(0.4 * dpi * S))
    cx = fx + int(4.375 * dpi * S)
    for line, ly in [("Ollie the Otter's", 0.1), ("Big Smile Day", 0.2)]:
        d.text((cx + 6, int(CH * ly) + 6), line, font=ft, fill=(70, 56, 44), anchor="ma")
        d.text((cx, int(CH * ly)), line, font=ft, fill=WHITE, anchor="ma")
    im = im.resize((CW // S, CH // S), Image.LANCZOS)
    im.save(os.path.join(HERE, "cover.png"), "PNG")
    from reportlab.pdfgen import canvas as pdfcanvas
    c = pdfcanvas.Canvas(os.path.join(HERE, "cover.pdf"), pagesize=(w_in * 72, h_in * 72))
    c.drawImage(os.path.join(HERE, "cover.png"), 0, 0, w_in * 72, h_in * 72)
    c.showPage(); c.save()
    print("saved cover.png / cover.pdf  (%.3f x %.3f in, spine %.4f in)" % (w_in, h_in, spine_in))

if __name__ == "__main__":
    gen_images()
    gen_pdf()
    gen_cover()
