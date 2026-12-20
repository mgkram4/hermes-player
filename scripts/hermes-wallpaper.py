# /// script
# dependencies = ["pillow"]
# ///
"""Generate a Hermes-inspired phone wallpaper (black + gold, winged emblem).

Usage: uv run scripts/hermes-wallpaper.py [WIDTHxHEIGHT] [out.png]
Default 720x1600 (Moto G Pure). Read your phone's size with `adb shell wm size`.
"""
import math
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

size = sys.argv[1] if len(sys.argv) > 1 else "720x1600"
out = sys.argv[2] if len(sys.argv) > 2 else "hermes-wallpaper.png"
W, H = map(int, size.lower().split("x"))
S = 3  # supersample for smooth lines
w, h = W * S, H * S

GOLD = (232, 170, 66)
GOLD_DIM = (120, 84, 30)
BG = (6, 6, 8)

img = Image.new("RGB", (w, h), BG)
d = ImageDraw.Draw(img)

# Soft radial glow behind the emblem
glow = Image.new("L", (w, h), 0)
gd = ImageDraw.Draw(glow)
cx, cy = w // 2, int(h * 0.42)
for r in range(int(w * 0.75), 0, -6 * S):
    a = int(46 * (1 - r / (w * 0.75)) ** 2)
    gd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=a)
glow = glow.filter(ImageFilter.GaussianBlur(40 * S))
img = Image.composite(Image.new("RGB", (w, h), (70, 44, 10)), img, glow)
d = ImageDraw.Draw(img)

# Faint star field
random.seed(7)
for _ in range(140):
    x, y = random.randrange(w), random.randrange(h)
    r = random.choice([1, 1, 1, 2]) * S
    c = random.randint(40, 110)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(c, int(c * 0.8), int(c * 0.5)))

lw = max(2, int(2.2 * S))

# Concentric orbit rings
for i, rr in enumerate([0.30, 0.37]):
    R = int(w * rr)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=GOLD_DIM if i else GOLD, width=lw)

# Central staff (caduceus rod)
rod_top, rod_bot = cy - int(w * 0.24), cy + int(w * 0.26)
d.line([cx, rod_top, cx, rod_bot], fill=GOLD, width=lw * 2)
d.ellipse([cx - 7 * S, rod_top - 14 * S, cx + 7 * S, rod_top], fill=GOLD)

# Two serpents as interleaved sine curves
amp, turns = w * 0.055, 2.5
for phase in (0, math.pi):
    pts = []
    for t in range(0, 401):
        f = t / 400
        y = rod_bot - 20 * S - f * (rod_bot - rod_top - 70 * S)
        x = cx + amp * math.sin(f * turns * 2 * math.pi + phase) * (0.6 + 0.4 * f)
        pts.append((x, y))
    d.line(pts, fill=GOLD, width=lw, joint="curve")

# Wings: fanned feather arcs on each side near the top
wy = rod_top + 46 * S
for side in (-1, 1):
    for k in range(7):
        length = w * (0.24 - k * 0.022)
        ang = math.radians(8 + k * 9)
        x0 = cx + side * 10 * S
        x1 = x0 + side * length * math.cos(ang)
        y1 = wy - length * math.sin(ang) * 0.55 + k * 9 * S
        ctrl_y = wy - length * 0.42
        pts = []
        for t in range(0, 41):
            u = t / 40
            bx = (1 - u) ** 2 * x0 + 2 * (1 - u) * u * (x0 + side * length * 0.5) + u ** 2 * x1
            by = (1 - u) ** 2 * (wy + k * 6 * S) + 2 * (1 - u) * u * ctrl_y + u ** 2 * y1
            pts.append((bx, by))
        d.line(pts, fill=GOLD if k < 4 else GOLD_DIM, width=lw)

# Wordmark
def font(px):
    for path in ["/System/Library/Fonts/Avenir Next.ttc", "/System/Library/Fonts/HelveticaNeue.ttc"]:
        try:
            return ImageFont.truetype(path, px, index=0)
        except OSError:
            continue
    return ImageFont.load_default()

title = "H E R M E S"
f1 = font(int(W * 0.075) * S)
tw = d.textlength(title, font=f1)
ty = int(h * 0.70)
d.text(((w - tw) / 2, ty), title, font=f1, fill=GOLD)
sub = "offline  ·  messenger of music"
f2 = font(int(W * 0.03) * S)
sw = d.textlength(sub, font=f2)
d.text(((w - sw) / 2, ty + int(W * 0.12) * S), sub, font=f2, fill=GOLD_DIM)
d.line([w * 0.3, ty - 30 * S, w * 0.7, ty - 30 * S], fill=GOLD_DIM, width=lw // 2 or 1)

img.resize((W, H), Image.LANCZOS).save(out)
print(f"wrote {out} ({W}x{H})")
