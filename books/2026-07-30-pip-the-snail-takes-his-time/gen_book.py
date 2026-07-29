# Generates the full picture book: 24 page illustrations (Pillow, flat cartoon
# style, 2x supersampled), interior book.pdf (reportlab, 8.5x8.5 full bleed,
# text band overlaid), and a wraparound cover (front/spine/back).
import math, os, json
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "images")
os.makedirs(IMG, exist_ok=True)

S = 2                 # supersample factor
PX = 2550             # 8.5in * 300dpi
W = PX * S

# palette
BROWN = (173, 124, 82); BROWN_D = (142, 98, 62)
CORAL = (233, 122, 78); CORAL_D = (203, 96, 56); CREAM = (250, 240, 216)
GRASS1 = (143, 203, 107); GRASS2 = (114, 178, 84); GRASS3 = (95, 158, 70)
PATH = (232, 213, 168); PATH_D = (214, 192, 141)
SKY1 = (174, 227, 245); SKY2 = (226, 246, 255)
NAVY1 = (36, 48, 94); NAVY2 = (74, 90, 148)
SUN = (255, 214, 92); SUN_GLOW = (255, 236, 160)
WHITE = (255, 255, 255); BLACK = (45, 42, 50)
PINK = (245, 164, 158); RED = (222, 74, 62); YELLOW = (250, 205, 78)
LEAF_G = (110, 180, 90); FERN = (86, 156, 74); WOOD = (196, 156, 108)
STONE = (168, 168, 172); STONE_D = (140, 140, 146)
BLUE_W = (140, 198, 232); BLUE_W2 = (180, 222, 246)

def sky(d, c_top, c_bot, y0=0, y1=None):
    y1 = y1 or W
    for i in range(y0, y1, 4*S):
        t = (i - y0) / max(1, (y1 - y0))
        c = tuple(int(a + (b - a) * t) for a, b in zip(c_top, c_bot))
        d.rectangle([0, i, W, i + 4*S], fill=c)

def hills(d, base, col, bumps=3, amp=0.06):
    pts = [(0, W)]
    for i in range(0, W + 1, W // 60):
        y = base + math.sin(i / W * math.pi * bumps) * W * amp
        pts.append((i, y))
    pts.append((W, W))
    d.polygon(pts, fill=col)

def circle(d, x, y, r, col):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col)

def cloud(d, x, y, s):
    for dx, dy, r in [(-1.1, 0.15, 0.75), (0, 0, 1), (1.1, 0.2, 0.7)]:
        circle(d, x + dx * s, y + dy * s, r * s, WHITE)

def flower(d, x, y, s, pet=PINK, mid=YELLOW):
    d.line([x, y, x, y + 2.6 * s], fill=GRASS3, width=int(0.35 * s))
    for a in range(6):
        ang = a * math.pi / 3
        circle(d, x + math.cos(ang) * s, y + math.sin(ang) * s, 0.62 * s, pet)
    circle(d, x, y, 0.55 * s, mid)

def grass_tuft(d, x, y, s, col=GRASS3):
    for k in (-1, 0, 1):
        d.line([x, y, x + k * 0.8 * s, y - 1.8 * s], fill=col, width=int(0.3 * s))

def tree(d, x, y, s):
    d.rounded_rectangle([x - 0.4 * s, y - 2.2 * s, x + 0.4 * s, y], 0.2 * s, fill=BROWN_D)
    for dx, dy, r in [(-0.9, -2.6, 1.0), (0.9, -2.6, 1.0), (0, -3.4, 1.15)]:
        circle(d, x + dx * s, y + dy * s, r * s, LEAF_G)

def stone(d, x, y, s):
    d.ellipse([x - 1.4 * s, y - s, x + 1.4 * s, y + 0.7 * s], fill=STONE)
    d.ellipse([x - 1.1 * s, y - 0.85 * s, x + 0.5 * s, y - 0.1 * s], fill=STONE_D)

def snail(d, x, y, s, mood="happy", look=0.0):
    # body
    d.rounded_rectangle([x - 2.2 * s, y - 0.9 * s, x + 1.6 * s, y], 0.5 * s, fill=BROWN)
    circle(d, x + 1.3 * s, y - 0.9 * s, 0.62 * s, BROWN)        # head
    d.ellipse([x - 2.35 * s, y - 0.5 * s, x - 1.5 * s, y], fill=BROWN)  # tail
    # shell (concentric swirl)
    circle(d, x - 0.5 * s, y - 1.35 * s, 1.25 * s, CORAL)
    circle(d, x - 0.5 * s, y - 1.35 * s, 0.85 * s, CREAM)
    circle(d, x - 0.5 * s, y - 1.35 * s, 0.5 * s, CORAL_D)
    circle(d, x - 0.5 * s, y - 1.35 * s, 0.2 * s, CREAM)
    # eyestalks
    for k in (-1, 1):
        ex = x + (1.15 + 0.28 * k) * s + look * s
        d.line([x + 1.2 * s + 0.2 * k * s, y - 1.3 * s, ex, y - 2.15 * s],
               fill=BROWN, width=int(0.24 * s))
        circle(d, ex, y - 2.25 * s, 0.3 * s, BROWN)
        circle(d, ex + look * 0.12 * s, y - 2.25 * s, 0.14 * s, BLACK)
        circle(d, ex + (look * 0.12 + 0.05) * s, y - 2.31 * s, 0.045 * s, WHITE)
    # face
    circle(d, x + 1.05 * s, y - 0.78 * s, 0.16 * s, PINK)  # cheek
    if mood == "happy":
        d.arc([x + 1.15 * s, y - 0.85 * s, x + 1.62 * s, y - 0.5 * s],
              20, 160, fill=BLACK, width=int(0.09 * s))
    elif mood == "asleep":
        d.line([x + 1.2 * s, y - 0.72 * s, x + 1.5 * s, y - 0.72 * s],
               fill=BLACK, width=int(0.08 * s))

def ant(d, x, y, s, wobble=0):
    for i, r in enumerate([0.5, 0.42, 0.55]):
        circle(d, x + i * 0.85 * s, y + (wobble if i == 1 else 0) * s, r * s, BLACK)
    for i in range(3):
        lx = x + 0.2 * s + i * 0.6 * s
        d.line([lx, y + 0.3 * s, lx - 0.25 * s, y + 1.0 * s], fill=BLACK, width=int(0.12 * s))
    circle(d, x + 1.85 * s, y - 0.25 * s, 0.09 * s, WHITE)  # eye
    d.line([x + 1.6 * s, y - 0.5 * s, x + 1.85 * s, y - 0.9 * s], fill=BLACK, width=int(0.08 * s))

def bee(d, x, y, s):
    for k in (-1, 1):
        d.ellipse([x - 0.3 * s + k * 0.25 * s, y - 1.5 * s, x + 0.5 * s + k * 0.25 * s, y - 0.55 * s], fill=(224, 240, 252))
    d.ellipse([x - s, y - 0.7 * s, x + s, y + 0.7 * s], fill=YELLOW)
    for k in (-0.45, 0.15):
        d.rectangle([x + k * s, y - 0.68 * s, x + (k + 0.28) * s, y + 0.68 * s], fill=BLACK)
    circle(d, x + 0.95 * s, y - 0.1 * s, 0.34 * s, BLACK)   # head
    circle(d, x + 1.02 * s, y - 0.18 * s, 0.08 * s, WHITE)

def rabbit(d, x, y, s, sitting=True):
    for k in (-0.35, 0.35):
        d.ellipse([x + k * s - 0.28 * s, y - 3.4 * s, x + k * s + 0.28 * s, y - 1.7 * s], fill=(214, 188, 150))
        d.ellipse([x + k * s - 0.14 * s, y - 3.15 * s, x + k * s + 0.14 * s, y - 1.95 * s], fill=PINK)
    d.ellipse([x - 1.05 * s, y - 1.3 * s, x + 1.05 * s, y + 0.75 * s], fill=(214, 188, 150))  # body
    d.ellipse([x - 0.55 * s, y - 0.55 * s, x + 0.55 * s, y + 0.65 * s], fill=WHITE)           # tummy
    circle(d, x, y - 1.85 * s, 0.78 * s, (214, 188, 150))                                     # head
    circle(d, x + 0.25 * s, y - 1.95 * s, 0.11 * s, BLACK)
    circle(d, x + 0.29 * s, y - 1.99 * s, 0.04 * s, WHITE)
    circle(d, x + 0.62 * s, y - 1.62 * s, 0.13 * s, PINK)   # nose-ish cheek
    circle(d, x - 0.95 * s, y + 0.25 * s, 0.3 * s, WHITE)   # tail

def ladybug(d, x, y, s, sad=False):
    d.pieslice([x - s, y - s, x + s, y + s], 180, 360, fill=RED)
    d.line([x, y - s, x, y], fill=BLACK, width=int(0.1 * s))
    circle(d, x - 0.45 * s, y - 0.5 * s, 0.14 * s, BLACK)
    circle(d, x + 0.45 * s, y - 0.55 * s, 0.14 * s, BLACK)
    circle(d, x + 0.15 * s, y - 0.25 * s, 0.1 * s, BLACK)
    circle(d, x - 0.9 * s, y - 0.15 * s, 0.34 * s, BLACK)   # head (left)
    circle(d, x - 0.98 * s, y - 0.25 * s, 0.075 * s, WHITE)
    if sad:
        circle(d, x - 1.05 * s, y + 0.05 * s, 0.09 * s, BLUE_W)  # tear

def button(d, x, y, s):
    circle(d, x, y, s, (245, 196, 84)); circle(d, x, y, 0.72 * s, (255, 220, 130))
    for dx, dy in [(-0.22, 0), (0.22, 0)]:
        circle(d, x + dx * s, y + dy * s, 0.09 * s, (188, 142, 44))

def sparkle(d, x, y, s, col=(255, 244, 180)):
    d.polygon([(x, y - s), (x + 0.25 * s, y - 0.25 * s), (x + s, y),
               (x + 0.25 * s, y + 0.25 * s), (x, y + s), (x - 0.25 * s, y + 0.25 * s),
               (x - s, y), (x - 0.25 * s, y - 0.25 * s)], fill=col)

def whoosh(d, x, y, s, n=3):
    for i in range(n):
        d.line([x, y + i * 0.5 * s, x + 2.4 * s, y + i * 0.5 * s],
               fill=(255, 255, 255), width=int(0.16 * s))

def note(d, x, y, s):
    circle(d, x, y, 0.3 * s, BLACK)
    d.line([x + 0.28 * s, y, x + 0.28 * s, y - 1.1 * s], fill=BLACK, width=int(0.1 * s))

def fern_frond(d, x, y, s, ang=-30):
    a = math.radians(ang)
    tipx, tipy = x + math.cos(a) * 3.2 * s, y + math.sin(a) * 3.2 * s
    d.line([x, y, tipx, tipy], fill=FERN, width=int(0.22 * s))
    for t in range(1, 7):
        px, py = x + (tipx - x) * t / 7, y + (tipy - y) * t / 7
        r = (1 - t / 8) * 0.85 * s
        d.ellipse([px - r, py - r * 0.55, px + r, py + r * 0.55], fill=FERN)

def fence(d, y, s):
    for rail_dy in (1.1, 2.3):
        d.rectangle([0, y + rail_dy * s - 0.28 * s, W, y + rail_dy * s + 0.28 * s], fill=(182, 142, 96))
    for px in range(int(0.6 * s), W, int(2.4 * s)):
        d.rounded_rectangle([px, y, px + 0.9 * s, y + 3.2 * s], 0.3 * s, fill=WOOD)

def base_day(night=False, sunset=False, sky_only=False, path_line=False):
    im = Image.new("RGB", (W, W))
    d = ImageDraw.Draw(im)
    if night:
        sky(d, NAVY1, NAVY2)
    elif sunset:
        sky(d, (250, 160, 96), (255, 214, 140))
    else:
        sky(d, SKY1, SKY2)
    if not sky_only:
        gcol = (60, 96, 74) if night else ((214, 150, 96) if sunset else GRASS1)
        g2 = (48, 80, 62) if night else ((190, 128, 80) if sunset else GRASS2)
        hills(d, W * 0.62, gcol, bumps=2, amp=0.03)
        hills(d, W * 0.72, g2, bumps=3, amp=0.025)
        if path_line:
            d.polygon([(W * 0.25, W), (W * 0.45, W * 0.68), (W * 0.6, W * 0.68), (W * 0.95, W)], fill=PATH)
    return im, d

U = W / 24  # unit for scene layout

def save(im, name):
    im = im.resize((PX, PX), Image.LANCZOS)
    im.save(os.path.join(IMG, name), "PNG")
    print("saved", name)

def scene01():  # title
    im, d = base_day(path_line=True)
    circle(d, W * 0.82, W * 0.16, 1.6 * U, SUN_GLOW); circle(d, W * 0.82, W * 0.16, 1.15 * U, SUN)
    cloud(d, W * 0.2, W * 0.14, 1.4 * U)
    for fx, fc in [(0.12, PINK), (0.9, (196, 160, 232)), (0.2, RED)]:
        flower(d, W * fx, W * 0.76, 0.8 * U, pet=fc)
    tree(d, W * 0.1, W * 0.7, 2.2 * U)
    snail(d, W * 0.52, W * 0.87, 2.6 * U)
    grass_tuft(d, W * 0.78, W * 0.9, 1.2 * U)
    return im

def scene02():
    im, d = base_day(path_line=True)
    circle(d, W * 0.85, W * 0.14, 1.0 * U, SUN)
    cloud(d, W * 0.3, W * 0.12, 1.2 * U)
    for fx, fc in [(0.15, PINK), (0.85, RED), (0.75, (196, 160, 232))]:
        flower(d, W * fx, W * 0.72, 0.75 * U)
    snail(d, W * 0.5, W * 0.82, 2.4 * U)
    return im

def scene03():
    im, d = base_day()
    cloud(d, W * 0.75, W * 0.15, 1.2 * U)
    for i in range(3):
        ant(d, W * (0.25 + i * 0.16), W * 0.66, 1.1 * U)
        circle(d, W * (0.22 + i * 0.16), W * 0.7, 0.35 * U, (222, 222, 222))
    snail(d, W * 0.72, W * 0.85, 2.0 * U, look=-0.3)
    grass_tuft(d, W * 0.15, W * 0.86, 1.2 * U)
    return im

def scene04():
    im, d = base_day()
    for fx, fc in [(0.2, PINK), (0.42, RED), (0.64, (196, 160, 232)), (0.85, YELLOW)]:
        flower(d, W * fx, W * 0.72, 1.0 * U, pet=fc)
    for t in range(14):  # loopy dashed flight path
        a = t / 14 * math.pi * 2
        circle(d, W * 0.5 + math.cos(a * 1.5) * 4.5 * U, W * 0.32 + math.sin(a) * 1.6 * U, 0.12 * U, (255, 255, 255))
    bee(d, W * 0.62, W * 0.3, 1.3 * U)
    snail(d, W * 0.3, W * 0.87, 2.0 * U, look=0.4)
    return im

def scene05():
    im, d = base_day(path_line=True)
    rabbit(d, W * 0.55, W * 0.55, 2.2 * U)
    whoosh(d, W * 0.18, W * 0.48, 1.6 * U)
    snail(d, W * 0.35, W * 0.87, 2.0 * U, look=0.4)
    cloud(d, W * 0.8, W * 0.12, 1.1 * U)
    return im

def scene06():
    im, d = base_day()
    for fx in (0.12, 0.88):
        flower(d, W * fx, W * 0.7, 0.9 * U)
    snail(d, W * 0.5, W * 0.78, 4.2 * U)
    return im

def scene07():
    im, d = base_day()
    d.ellipse([W * 0.12, W * 0.2, W * 0.88, W * 0.62], fill=LEAF_G)   # big leaf
    d.line([W * 0.5, W * 0.24, W * 0.5, W * 0.6], fill=FERN, width=int(0.3 * U))
    circle(d, W * 0.62, W * 0.36, 1.3 * U, BLUE_W2)                   # dewdrop
    circle(d, W * 0.59, W * 0.33, 0.4 * U, WHITE)
    sparkle(d, W * 0.68, W * 0.28, 0.6 * U)
    snail(d, W * 0.4, W * 0.87, 2.2 * U, look=0.5)
    return im

def scene08():
    im, d = base_day()
    tree(d, W * 0.82, W * 0.6, 2.6 * U)
    for t in range(6):  # dotted fall path
        circle(d, W * (0.72 - t * 0.06), W * (0.2 + t * 0.1), 0.1 * U, WHITE)
    lf = (0.4, 0.72)
    d.ellipse([W * lf[0] - 1.1 * U, W * lf[1] - 0.55 * U, W * lf[0] + 1.1 * U, W * lf[1] + 0.55 * U], fill=(232, 148, 70))
    snail(d, W * 0.28, W * 0.88, 2.0 * U, look=0.4)
    return im

def scene09():
    im, d = base_day()
    d.ellipse([W * 0.25, W * 0.55, W * 0.85, W * 0.85], fill=BLUE_W)
    d.ellipse([W * 0.3, W * 0.59, W * 0.8, W * 0.82], fill=BLUE_W2)
    cloud(d, W * 0.58, W * 0.68, 0.7 * U)   # reflected
    circle(d, W * 0.44, W * 0.66, 0.55 * U, SUN)
    cloud(d, W * 0.25, W * 0.12, 1.2 * U)
    snail(d, W * 0.15, W * 0.86, 2.0 * U, look=0.6)
    return im

def scene10():
    im, d = base_day()
    stone(d, W * 0.62, W * 0.7, 2.4 * U)
    ladybug(d, W * 0.62, W * 0.6, 1.4 * U, sad=True)
    snail(d, W * 0.25, W * 0.85, 2.2 * U, look=0.6)
    return im

def scene11():
    im, d = base_day()
    ant(d, W * 0.2, W * 0.72, 1.1 * U)
    bee(d, W * 0.5, W * 0.55, 1.2 * U)
    rabbit(d, W * 0.78, W * 0.68, 1.8 * U)
    f = ImageFont.truetype("C:/Windows/Fonts/comicbd.ttf", int(1.6 * U))
    for qx, qy in [(0.24, 0.58), (0.52, 0.4), (0.82, 0.46)]:
        d.text((W * qx, W * qy), "?", font=f, fill=(255, 255, 255))
    return im

def scene12():
    im, d = base_day()
    snail(d, W * 0.42, W * 0.8, 2.8 * U, look=0.3)
    ant(d, W * 0.12, W * 0.85, 0.9 * U)
    ladybug(d, W * 0.75, W * 0.82, 1.1 * U)
    bee(d, W * 0.8, W * 0.3, 1.0 * U)
    return im

def scene13():
    im, d = base_day()
    for ang, fx in [(-140, 0.7), (-90, 0.55), (-40, 0.4)]:
        fern_frond(d, W * fx, W * 0.72, 2.4 * U, ang)
    snail(d, W * 0.5, W * 0.87, 2.2 * U, look=-0.4)
    cloud(d, W * 0.2, W * 0.14, 1.2 * U)
    return im

def scene14():
    im, d = base_day()
    fence(d, W * 0.42, 3.0 * U)
    flower(d, W * 0.15, W * 0.78, 0.9 * U); flower(d, W * 0.85, W * 0.78, 0.9 * U, pet=RED)
    snail(d, W * 0.45, W * 0.87, 2.2 * U)
    return im

def scene15():
    im, d = base_day()
    stone(d, W * 0.45, W * 0.62, 3.2 * U)
    sparkle(d, W * 0.72, W * 0.76, 1.1 * U)
    button(d, W * 0.72, W * 0.78, 0.55 * U)
    snail(d, W * 0.22, W * 0.85, 2.2 * U, look=0.7)
    return im

def scene16():
    im, d = base_day()
    ladybug(d, W * 0.6, W * 0.6, 1.6 * U)
    button(d, W * 0.6, W * 0.45, 0.8 * U)
    sparkle(d, W * 0.72, W * 0.4, 0.8 * U); sparkle(d, W * 0.48, W * 0.36, 0.6 * U)
    snail(d, W * 0.28, W * 0.84, 2.4 * U, look=0.5)
    return im

def scene17():
    im, d = base_day()
    snail(d, W * 0.5, W * 0.76, 3.0 * U)
    ant(d, W * 0.13, W * 0.84, 0.9 * U)
    ladybug(d, W * 0.8, W * 0.82, 1.1 * U)
    rabbit(d, W * 0.85, W * 0.6, 1.5 * U)
    bee(d, W * 0.2, W * 0.34, 1.0 * U)
    return im

def scene18():
    im, d = base_day()
    for i in range(3):
        ant(d, W * (0.25 + i * 0.2), W * 0.7, 1.3 * U, wobble=(0.15 if i == 1 else -0.1))
    note(d, W * 0.3, W * 0.5, 1.0 * U)
    snail(d, W * 0.75, W * 0.87, 1.8 * U, look=-0.4)
    return im

def scene19():
    im, d = base_day()
    for fx, fc in [(0.2, PINK), (0.5, (196, 160, 232)), (0.8, RED)]:
        flower(d, W * fx, W * 0.72, 1.0 * U, pet=fc)
    bee(d, W * 0.5, W * 0.35, 1.5 * U)
    note(d, W * 0.65, W * 0.25, 1.0 * U); note(d, W * 0.38, W * 0.2, 0.8 * U)
    snail(d, W * 0.2, W * 0.87, 1.8 * U, look=0.5)
    return im

def scene20():
    im, d = base_day()
    rabbit(d, W * 0.5, W * 0.62, 2.6 * U)
    for t in range(4):
        lx, ly = W * (0.15 + t * 0.18), W * (0.3 + (t % 2) * 0.06)
        d.ellipse([lx - 0.7 * U, ly - 0.35 * U, lx + 0.7 * U, ly + 0.35 * U], fill=(180, 220, 150))
    snail(d, W * 0.15, W * 0.88, 1.6 * U)
    return im

def scene21():
    im, d = base_day(path_line=True)
    circle(d, W * 0.85, W * 0.13, 1.0 * U, SUN)
    snail(d, W * 0.45, W * 0.84, 2.2 * U)
    rabbit(d, W * 0.72, W * 0.72, 1.8 * U)
    ladybug(d, W * 0.6, W * 0.85, 1.0 * U)
    bee(d, W * 0.25, W * 0.4, 1.1 * U)
    for i in range(2):
        ant(d, W * (0.15 + i * 0.08), W * 0.78, 0.8 * U)
    flower(d, W * 0.9, W * 0.72, 0.9 * U)
    return im

def scene22():
    im, d = base_day(sunset=True)
    circle(d, W * 0.5, W * 0.52, 2.8 * U, (255, 228, 150))
    circle(d, W * 0.5, W * 0.52, 2.1 * U, (255, 196, 92))
    hills(d, W * 0.66, (120, 82, 96), bumps=2, amp=0.03)
    # silhouettes on the hill
    sil = (74, 52, 66)
    d.rounded_rectangle([W * 0.3, W * 0.63, W * 0.38, W * 0.66], 0.4 * U, fill=sil)  # pip blob
    circle(d, W * 0.33, W * 0.615, 0.9 * U, sil)
    circle(d, W * 0.48, W * 0.62, 0.8 * U, sil)   # ladybug blob
    d.ellipse([W * 0.58, W * 0.6, W * 0.66, W * 0.66], fill=sil)  # rabbit blob
    for k in (-0.012, 0.012):
        d.ellipse([W * (0.61 + k) - 0.2 * U, W * 0.55, W * (0.61 + k) + 0.2 * U, W * 0.6], fill=sil)
    return im

def scene23():
    im, d = base_day(night=True)
    for sx, sy in [(0.15, 0.12), (0.35, 0.08), (0.6, 0.15), (0.8, 0.1), (0.9, 0.22), (0.25, 0.25)]:
        sparkle(d, W * sx, W * sy, 0.35 * U, (240, 240, 200))
    circle(d, W * 0.8, W * 0.16, 1.1 * U, (240, 234, 200))
    for fx, fy in [(0.3, 0.55), (0.6, 0.48), (0.72, 0.6)]:
        circle(d, W * fx, W * fy, 0.22 * U, (255, 238, 130))   # fireflies
        circle(d, W * fx, W * fy, 0.5 * U, (255, 238, 130, 0) if False else (108, 112, 92))
        circle(d, W * fx, W * fy, 0.2 * U, (255, 238, 130))
    snail(d, W * 0.45, W * 0.8, 2.6 * U)
    return im

def scene24():
    im, d = base_day(night=True)
    circle(d, W * 0.78, W * 0.16, 1.3 * U, (240, 234, 200))
    circle(d, W * 0.73, W * 0.13, 1.0 * U, NAVY1)   # crescent cut
    for sx, sy in [(0.2, 0.1), (0.4, 0.16), (0.55, 0.08), (0.9, 0.3), (0.12, 0.3)]:
        sparkle(d, W * sx, W * sy, 0.3 * U, (240, 240, 200))
    # pip asleep tucked into shell
    circle(d, W * 0.5, W * 0.74, 2.6 * U, CORAL)
    circle(d, W * 0.5, W * 0.74, 1.8 * U, CREAM)
    circle(d, W * 0.5, W * 0.74, 1.05 * U, CORAL_D)
    d.rounded_rectangle([W * 0.42, W * 0.82, W * 0.62, W * 0.86], 0.5 * U, fill=BROWN)
    circle(d, W * 0.62, W * 0.83, 0.7 * U, BROWN)
    d.line([W * 0.6, W * 0.83, W * 0.635, W * 0.83], fill=BLACK, width=int(0.09 * U))  # closed eye
    f = ImageFont.truetype("C:/Windows/Fonts/comicbd.ttf", int(1.2 * U))
    d.text((W * 0.66, W * 0.68), "z z z", font=f, fill=(220, 224, 240))
    grass_tuft(d, W * 0.2, W * 0.9, 1.4 * U, (70, 110, 88))
    return im

SCENES = [scene01, scene02, scene03, scene04, scene05, scene06, scene07, scene08,
          scene09, scene10, scene11, scene12, scene13, scene14, scene15, scene16,
          scene17, scene18, scene19, scene20, scene21, scene22, scene23, scene24]

PAGE_TEXT = [
    None,  # title page handled specially
    "This is Pip. Pip is a snail. Pip is not fast — and Pip does not mind one bit.",
    "\u201cHurry, hurry!\u201d march the ants, all in a line.",
    "\u201cBusy, busy!\u201d buzzes the bee, zipping flower to flower.",
    "\u201cQuick, quick!\u201d says the rabbit, hopping by in a blur.",
    "\u201cSlow, slow,\u201d says Pip. \u201cThere is so much to see.\u201d",
    "Pip sees a drop of dew shining like a tiny moon.",
    "Pip watches a leaf twirl all\u2026 the way\u2026 down.",
    "Pip finds a puddle that holds the whole sky.",
    "One day, Ladybug was crying. \u201cI lost my lucky button! Everyone looked, fast as fast can be — and nobody found it!\u201d",
    "The ants had looked fast. The bee had looked fast. The rabbit had looked fastest of all. No button.",
    "\u201cMay I look slowly?\u201d asked Pip.",
    "Pip looked under the fern\u2026 slow as a cloud.",
    "Pip looked along the fence\u2026 slow as honey.",
    "Pip looked around the big gray stone\u2026 and there — something shiny!",
    "\u201cMy button!\u201d cheered Ladybug. \u201cYou found it! How?\u201d",
    "\u201cI went slowly,\u201d said Pip. \u201cSlow eyes see small things.\u201d",
    "The ants tried walking slowly. It tickled their feet!",
    "The bee tried humming slowly. It sounded like a lullaby.",
    "The rabbit sat very still — and heard the wind for the very first time.",
    "Now, some days, the whole garden slows down together.",
    "They watch the sun melt into the hills like warm butter.",
    "\u201cBeing slow isn\u2019t being last,\u201d says Pip. \u201cIt\u2019s seeing everything on the way.\u201d",
    "The End. Goodnight, garden. Goodnight, Pip.",
]

def gen_images():
    for i, fn in enumerate(SCENES, 1):
        save(fn(), f"page-{i:02d}.png")

def gen_pdf():
    from reportlab.pdfgen import canvas as pdfcanvas
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.lib.utils import simpleSplit
    pdfmetrics.registerFont(TTFont("Kid", "C:/Windows/Fonts/comic.ttf"))
    pdfmetrics.registerFont(TTFont("KidBold", "C:/Windows/Fonts/comicbd.ttf"))
    PT = 612  # 8.5in
    c = pdfcanvas.Canvas(os.path.join(HERE, "book.pdf"), pagesize=(PT, PT))
    for i in range(1, 25):
        c.drawImage(os.path.join(IMG, f"page-{i:02d}.png"), 0, 0, PT, PT)
        if i == 1:
            c.setFont("KidBold", 44)
            c.setFillColorRGB(0.99, 0.98, 0.94)
            c.setStrokeColorRGB(0.2, 0.32, 0.2)
            for line, y in [("Pip the Snail", PT - 100), ("Takes His Time", PT - 152)]:
                c.setFillColorRGB(0.25, 0.2, 0.16)
                c.drawCentredString(PT / 2 + 2, y - 2, line)
                c.setFillColorRGB(1, 1, 1)
                c.drawCentredString(PT / 2, y, line)
        else:
            text = PAGE_TEXT[i - 1]
            lines = simpleSplit(text, "Kid", 21, PT - 110)
            band_h = 34 + 27 * len(lines)
            c.setFillColorRGB(0.995, 0.975, 0.9)
            c.roundRect(36, 30, PT - 72, band_h, 14, stroke=0, fill=1)
            c.setFillColorRGB(0.2, 0.18, 0.22)
            c.setFont("Kid", 21)
            y = 30 + band_h - 40
            for ln in lines:
                c.drawCentredString(PT / 2, y, ln)
                y -= 27
        c.showPage()
    c.save()
    print("saved book.pdf")

def gen_cover():
    # wraparound: bleed .125 | back 8.5 | spine .054 | front 8.5 | bleed .125
    dpi = 300
    spine_in = 24 * 0.002252
    w_in = 0.125 * 2 + 8.5 * 2 + spine_in
    h_in = 8.5 + 0.25
    CW, CH = int(w_in * dpi * S), int(h_in * dpi * S)
    im = Image.new("RGB", (CW, CH))
    d = ImageDraw.Draw(im)
    sky(d, SKY1, SKY2, 0, CH)
    # reuse front art: paste scaled title scene on front-cover area (right side)
    front = scene01().resize((int(8.75 * dpi * S), int(8.75 * dpi * S)), Image.LANCZOS)
    fx = int((0.125 + 8.5 + spine_in - 0.125) * dpi * S)
    im.paste(front, (fx, 0))
    # back cover: soft green with blurb
    bw = int((0.125 + 8.5) * dpi * S)
    d.rectangle([0, 0, bw, CH], fill=(143, 203, 107))
    d.rounded_rectangle([int(bw * 0.12), int(CH * 0.2), int(bw * 0.88), int(CH * 0.66)],
                        int(0.2 * dpi * S), fill=CREAM)
    fb = ImageFont.truetype("C:/Windows/Fonts/comic.ttf", int(0.14 * dpi * S))
    blurb = ["Everyone in the garden is in a hurry \u2014",
             "everyone except Pip.",
             "", "But when Ladybug loses her lucky button,",
             "the garden discovers what slow eyes can see.",
             "", "A gentle story about going at your own pace,",
             "for readers aged 3\u20138."]
    ty = int(CH * 0.24)
    for ln in blurb:
        d.text((bw // 2, ty), ln, font=fb, fill=(60, 54, 60), anchor="ma")
        ty += int(0.19 * dpi * S)
    snail(d, bw * 0.5, CH * 0.82, 0.55 * dpi * S)
    # spine
    sx = int((0.125 + 8.5) * dpi * S)
    d.rectangle([sx, 0, sx + int(spine_in * dpi * S), CH], fill=CORAL)
    # front title text
    ft = ImageFont.truetype("C:/Windows/Fonts/comicbd.ttf", int(0.42 * dpi * S))
    cx = fx + int(4.375 * dpi * S)
    for line, ly in [("Pip the Snail", 0.1), ("Takes His Time", 0.21)]:
        d.text((cx + 6, int(CH * ly) + 6, ), line, font=ft, fill=(70, 56, 44), anchor="ma")
        d.text((cx, int(CH * ly)), line, font=ft, fill=WHITE, anchor="ma")
    im = im.resize((CW // S, CH // S), Image.LANCZOS)
    im.save(os.path.join(HERE, "cover.png"), "PNG")
    # cover pdf
    from reportlab.pdfgen import canvas as pdfcanvas
    c = pdfcanvas.Canvas(os.path.join(HERE, "cover.pdf"), pagesize=(w_in * 72, h_in * 72))
    c.drawImage(os.path.join(HERE, "cover.png"), 0, 0, w_in * 72, h_in * 72)
    c.showPage(); c.save()
    print("saved cover.png / cover.pdf  (%.3f x %.3f in, spine %.4f in)" % (w_in, h_in, spine_in))

if __name__ == "__main__":
    gen_images()
    gen_pdf()
    gen_cover()
