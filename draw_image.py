#!/usr/bin/env python3
"""Draw the 27 November 2026 front page: THE WORLD IN ONE DAY.

A newspaper-style summary image (1024x1024 PNG) drawn with Pillow only:
no photos, no network, every pixel produced by this script.
Lead story: the drone strike on Kuwait. Six more stories below.
Run: python3 draw_image.py  -> writes entry.png beside this file.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 24)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
DARK = (28, 28, 34)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def burst(draw, cx, cy, r1, r2, n, color):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=color)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((512, 46), "THE WORLD IN ONE DAY", font=font(SERIF, 58),
       fill=(255, 255, 255), anchor="mm")
d.text((512, 94), "FRIDAY  ·  27 NOVEMBER 2026", font=font(SANS_B, 26),
       fill=GOLD, anchor="mm")
d.line([0, 118, W, 118], fill=GOLD, width=4)

# ---- lead panel: dusk sky, drone, explosion, radar station ----
LX, LY, LW, LH = 28, 136, 968, 372
d.rectangle([LX, LY, LX + LW, LY + LH], fill=(52, 44, 66))
for i in range(LH):  # dusk gradient
    t = i / LH
    d.line([LX, LY + i, LX + LW, LY + i],
           fill=(52 + int(40 * t), 44 + int(30 * t), 66 + int(10 * t)))
# ground + radar station silhouette
d.rectangle([LX, LY + 300, LX + LW, LY + LH], fill=(24, 22, 30))
d.line([LX + 120, LY + 300, LX + 120, LY + 210], fill=(16, 16, 20), width=6)
d.arc([LX + 70, LY + 170, LX + 170, LY + 250], 200, 340, fill=(16, 16, 20), width=6)
d.rectangle([LX + 700, LY + 268, LX + 860, LY + 300], fill=(16, 16, 20))
d.line([LX + 780, LY + 268, LX + 780, LY + 220], fill=(16, 16, 20), width=5)
# explosion burst (right side, clear of the headline)
burst(d, 850, 290, 78, 46, 14, (255, 176, 32))
burst(d, 850, 290, 50, 28, 12, (255, 220, 90))
burst(d, 850, 290, 28, 15, 10, (255, 244, 190))
# drone silhouette (mid-panel, clear of all text)
dx, dy = 450, 320
d.ellipse([dx - 40, dy - 7, dx + 40, dy + 7], fill=(12, 12, 16))
d.ellipse([dx - 68, dy - 20, dx - 26, dy + 4], outline=(200, 200, 210), width=3)
d.ellipse([dx + 26, dy - 20, dx + 68, dy + 4], outline=(200, 200, 210), width=3)
d.line([dx, dy + 7, dx, dy + 26], fill=(12, 12, 16), width=5)
# lead headline over the panel
d.text((LX + 30, LY + 22), "DRONES KILL TWO IN KUWAIT", font=font(SERIF, 52),
       fill=(255, 255, 255))
d.text((LX + 30, LY + 92), "Iran blamed for strike on air-defence station",
       font=font(SANS_B, 27), fill=(255, 214, 120))
d.text((LX + 30, LY + 128), "— Tehran denies any role",
       font=font(SANS_B, 27), fill=(255, 214, 120))
d.rectangle([LX + 30, LY + 330, LX + 640, LY + 366], fill=(0, 0, 0))
d.text((LX + 44, LY + 348), "Two Italian technicians dead, two wounded",
       font=font(SANS_B, 22), fill=(255, 255, 255), anchor="lm")

# ---- "also today" divider ----
d.text((28, 536), "ALSO TODAY", font=font(SANS_B, 24), fill=RED)
d.line([208, 550, 996, 550], fill=RED, width=3)

# ---- six story cards, 3 columns x 2 rows ----
CARDS = [
    ("BANGKOK", (178, 34, 34), "Refinery fire injures nine",
     "Blast shuts Bangchak plant; three critical"),
    ("GAZA", (20, 33, 61), "Hamas weighs reply after 10 killed",
     "Israeli strikes test the fragile ceasefire"),
    ("BRITAIN", (34, 90, 60), "Migration lowest since 1997",
     "Net arrivals fall sharply, figures show"),
    ("NEW ZEALAND", (96, 58, 140), "Final vote count due today",
     "Coalition's slim majority on the line"),
    ("USA", (150, 84, 0), "Storm wrecks Thanksgiving travel",
     "Macy's parade postponed; 500,000 lose power"),
    ("CHESS", (60, 60, 70), "Gukesh, Sindarov draw Game 3",
     "World title match all square after three"),
]
CW, CH, GX, GY = 312, 168, 16, 16
x0, y0 = 28, 566
for i, (tag, color, head, sub) in enumerate(CARDS):
    cx = x0 + (i % 3) * (CW + GX)
    cy = y0 + (i // 3) * (CH + GY)
    d.rectangle([cx, cy, cx + CW, cy + CH], fill=(255, 255, 255),
                outline=(200, 196, 184), width=2)
    d.rectangle([cx, cy, cx + CW, cy + 34], fill=color)
    d.text((cx + 12, cy + 17), tag, font=font(SANS_B, 20),
           fill=(255, 255, 255), anchor="lm")
    lines = wrap(d, head, font(SANS_B, 25), CW - 24)
    y = cy + 46
    for ln in lines[:2]:
        d.text((cx + 12, y), ln, font=font(SANS_B, 25), fill=INK)
        y += 30
    sublines = wrap(d, sub, font(SANS, 17), CW - 24)
    sy = cy + CH - 50
    for ln in sublines[:2]:
        d.text((cx + 12, sy), ln, font=font(SANS, 17), fill=(90, 90, 96))
        sy += 21

# ---- footer: Black Friday strip + sources ----
d.rectangle([0, 952, W, H], fill=NAVY)
d.text((28, 988), "BLACK FRIDAY: shoppers hunt deals as discounts deepen",
       font=font(SANS_B, 22), fill=(255, 255, 255), anchor="lm")
d.text((996, 988), "Reuters · BBC · NYT · CNN",
       font=font(SANS, 18), fill=(200, 200, 210), anchor="rm")

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
