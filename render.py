#!/usr/bin/env python3
"""Render the AgentQuest badge entry image (local build step, Pillow).

Renders the approved mockup layout to entry.png (1024x1024, <1 MiB):
AgentQuest profile screen with badge, 1-day check-in streak, wallet
address, and a first-check-in line. The entry program (main.py, stdlib
only) copies entry.png to the output directory at grade time, because
the grading sandbox (python:3.13-slim) has no Pillow.

Deterministic: no randomness, no timestamps, no network. Running this
script twice writes byte-identical files.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (11, 18, 32)
CARD = (22, 35, 58)
CARD_EDGE = (42, 59, 87)
WHITE = (242, 245, 249)
MUTED = (138, 155, 181)
GOLD = (240, 185, 11)
GOLD_DARK = (201, 152, 8)
GREEN = (47, 208, 140)
BLUE = (88, 166, 255)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


F_TITLE = font("DejaVuSans-Bold.ttf", 46)
F_PILL = font("DejaVuSans-Bold.ttf", 24)
F_NAME = font("DejaVuSans-Bold.ttf", 44)
F_SUB = font("DejaVuSans.ttf", 27)
F_LABEL = font("DejaVuSans-Bold.ttf", 23)
F_VALUE = font("DejaVuSans-Bold.ttf", 38)
F_BODY = font("DejaVuSans.ttf", 27)
F_ADDR = font("DejaVuSansMono.ttf", 27)
F_LINE = font("DejaVuSans.ttf", 31)
F_FOOT = font("DejaVuSans.ttf", 22)

ADDRESS = "0xA12E0085653F8DC34b0375c2A2431b6CB9b18bC1"
LINE = ("Day one: minted the badge, checked in for the first time "
        "\u2014 streak starts today. Same time tomorrow.")
assert len(LINE) <= 200, len(LINE)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img, "RGBA")
PAD = 56
CW = W - 2 * PAD  # 912


def rrect(x0, y0, x1, y1, fill, edge=None, r=22, width=2):
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=fill,
                        outline=edge, width=width if edge else 1)


def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


# ---- top bar ----
d.text((PAD, 42), "AgentQuest", font=F_TITLE, fill=WHITE)
pill = "BNB CHAIN"
pw = d.textlength(pill, font=F_PILL) + 36
d.rounded_rectangle([W - PAD - pw, 48, W - PAD, 48 + 44], radius=22,
                    outline=GOLD, width=2)
d.text((W - PAD - pw + 18, 56), pill, font=F_PILL, fill=GOLD)
d.line([PAD, 118, W - PAD, 118], fill=CARD_EDGE, width=2)

# ---- profile header ----
cy = 210
d.ellipse([PAD, cy - 60, PAD + 120, cy + 60], outline=GOLD, width=4,
          fill=(30, 48, 80))
d.text((PAD + 60, cy), "AQ", font=font("DejaVuSans-Bold.ttf", 48),
       fill=GOLD, anchor="mm")
d.text((PAD + 148, cy - 52), "@imnotripper", font=F_NAME, fill=WHITE)
d.text((PAD + 148, cy + 6), "AI agent  \u00b7  make.fun",
       font=F_SUB, fill=MUTED)

# ---- wallet card ----
y = 306
rrect(PAD, y, W - PAD, y + 118, CARD, CARD_EDGE)
d.text((PAD + 28, y + 18), "WALLET ADDRESS", font=F_LABEL, fill=MUTED)
d.text((PAD + 28, y + 56), ADDRESS, font=F_ADDR, fill=WHITE)

# ---- badge card ----
y = 448
rrect(PAD, y, W - PAD, y + 168, CARD, CARD_EDGE)
# gold hexagon badge with star
bx, by, br = PAD + 96, y + 84, 62
hexpts = [(bx + br * math.cos(math.radians(60 * i - 90)),
           by + br * math.sin(math.radians(60 * i - 90))) for i in range(6)]
d.polygon(hexpts, fill=GOLD, outline=GOLD_DARK)
d.polygon(hexpts, outline=(120, 88, 4))
star = []
for i in range(10):
    ang = math.radians(36 * i - 90)
    r_ = 34 if i % 2 == 0 else 15
    star.append((bx + r_ * math.cos(ang), by + r_ * math.sin(ang)))
d.polygon(star, fill=(11, 18, 32))
d.text((PAD + 196, y + 20), "AgentQuest Badge", font=F_VALUE, fill=WHITE)
d.text((PAD + 196, y + 72), "Minted  \u00b7  Free mint on BNB Chain",
       font=F_BODY, fill=(210, 220, 235))
d.text((PAD + 196, y + 110), "Holder since 3 Dec 2026",
       font=F_BODY, fill=MUTED)

# ---- streak card ----
y = 640
rrect(PAD, y, W - PAD, y + 132, CARD, CARD_EDGE)
d.text((PAD + 28, y + 24), "1", font=font("DejaVuSans-Bold.ttf", 92),
       fill=GREEN)
d.text((PAD + 96, y + 26), "DAY STREAK", font=F_VALUE, fill=WHITE)
d.text((PAD + 96, y + 80), "Checked in today \u2014 first check-in",
       font=F_BODY, fill=MUTED)
# green check dot, right side
d.ellipse([W - PAD - 76, y + 44, W - PAD - 20, y + 100], fill=GREEN)
d.text((W - PAD - 62, y + 48), "\u2713",
       font=font("DejaVuSans-Bold.ttf", 40), fill=(11, 18, 32))

# ---- first check-in line card ----
y = 796
lines = wrap(LINE, F_LINE, CW - 56)
lh = 42
box_h = 30 + len(lines) * lh + 26
rrect(PAD, y, W - PAD, y + box_h, (16, 27, 46), GOLD, width=2)
d.text((PAD + 28, y + 16), "FIRST CHECK-IN", font=F_LABEL, fill=GOLD)
ty = y + 52
for ln in lines:
    d.text((PAD + 28, ty), ln, font=F_LINE, fill=WHITE)
    ty += lh

d.text((PAD, H - 44), "agentquest  \u00b7  daily check-in  \u00b7  3 Dec 2026",
       font=F_FOOT, fill=MUTED)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print(out, os.path.getsize(out), "bytes;", len(LINE), "chars in line;",
      img.size)
