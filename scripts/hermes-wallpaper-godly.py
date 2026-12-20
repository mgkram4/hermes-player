# /// script
# dependencies = ["pillow"]
# ///
"""'Godly' Hermes wallpaper in the style of hermesagent.com.

Takes the engraved multi-armed Hermes hero art from the Hermes Agent site,
duotones it into Nous cobalt blue (or black/silver), extends the light rays
to fill a tall phone screen, and adds a thin condensed HERMES AGENT wordmark.

Usage: uv run scripts/hermes-wallpaper-godly.py [WIDTHxHEIGHT] [blue|black] [out.png]

The art is Nous Research's. It's downloaded at run time for personal
wallpaper use and kept out of git (see .gitignore).
"""
import math
import os
import random
import sys
import urllib.request

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ART_URL = ("https://web-assets.nousresearch.com/marketing/"
           "9cab206d89052f6b3436ad1d67157a0f3b49c212/assets/hermes-agent/hero-stage-sm.webp")
CACHE = os.path.expanduser("~/.hermes/cache/scratch/hermes-art/hero-stage-sm.webp")

size = sys.argv[1] if len(sys.argv) > 1 else "720x1600"
theme = sys.argv[2] if len(sys.argv) > 2 else "blue"
out = sys.argv[3] if len(sys.argv) > 3 else f"hermes-godly-{theme}-{size}.png"
W, H = map(int, size.lower().split("x"))
S = 2
w, h = W * S, H * S

if theme == "blue":
    BG, LIGHT, LINE = (4, 4, 236), (236, 238, 255), (150, 160, 255)
else:
    BG, LIGHT, LINE = (4, 4, 6), (232, 232, 236), (120, 120, 128)

if not os.path.exists(CACHE):
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    urllib.request.urlretrieve(ART_URL, CACHE)
art = Image.open(CACHE).convert("L")

canvas = Image.new("RGB", (w, h), BG)
cx, cy = w // 2, int(h * 0.40)

# 1. Full-screen light rays from the center (the "glory"), faint, behind art.
rays = Image.new("L", (w, h), 0)
rd = ImageDraw.Draw(rays)
random.seed(3)
R = int(math.hypot(w, h))
for i in range(180):
    a = 2 * math.pi * i / 180 + random.uniform(-0.004, 0.004)
    r0 = w * 0.44 + random.uniform(0, w * 0.05)
    r1 = R * random.uniform(0.55, 1.0)
    rd.line([cx + r0 * math.cos(a), cy + r0 * math.sin(a),
             cx + r1 * math.cos(a), cy + r1 * math.sin(a)],
            fill=random.randint(50, 120), width=S)
# Fade rays out toward the screen edges
fade = Image.radial_gradient("L").resize((w, int(h * 1.1)))
fade = ImageOps.invert(fade).crop((0, int(h * 0.05) + (cy - h // 2), w, int(h * 0.05) + (cy - h // 2) + h))
rays = Image.composite(rays, Image.new("L", (w, h), 0), fade)
canvas = Image.composite(Image.new("RGB", (w, h), LINE), canvas, rays)

# 2. Soft halo glow behind the figure
halo = Image.new("L", (w, h), 0)
hd = ImageDraw.Draw(halo)
hr = int(w * 0.42)
hd.ellipse([cx - hr, cy - hr, cx + hr, cy + hr], fill=90)
halo = halo.filter(ImageFilter.GaussianBlur(70 * S))
canvas = Image.composite(Image.new("RGB", (w, h), LIGHT), canvas, halo.point(lambda v: v // 3))

# 3. The engraved Hermes art, duotoned, with its own black bg made transparent
aw = int(w * 1.08)
ah = int(art.height * aw / art.width)
art = art.resize((aw, ah), Image.LANCZOS)
# crush the art's near-black background to true black, boost the engraving
art = art.point(lambda v: 0 if v < 40 else min(255, int((v - 40) * 255 / 170)))
mask = art.point(lambda v: min(255, int(v * 1.5)))
# round, feathered mask: kills the square engraved backdrop at the corners
edge = Image.new("L", (aw, ah), 0)
r = int(aw * 0.40)
ecx, ecy = aw // 2, int(ah * 0.47)
ImageDraw.Draw(edge).ellipse([ecx - r, ecy - r, ecx + r, ecy + r], fill=255)
edge = edge.filter(ImageFilter.GaussianBlur(aw * 0.06))
mask = Image.composite(mask, Image.new("L", (aw, ah), 0), edge)
colored = ImageOps.colorize(art, black=BG, white=LIGHT)
canvas.paste(colored, (cx - aw // 2, cy - ah // 2), mask)

# 4. Wordmark: thin condensed, stacked, like the site logo
d = ImageDraw.Draw(canvas)
FONT = "/System/Library/Fonts/Avenir Next Condensed.ttc"
def font(px, idx=10):  # 10 = Ultra Light
    try:
        return ImageFont.truetype(FONT, px, index=idx)
    except OSError:
        return ImageFont.load_default()

f_big = font(int(W * 0.13) * S)
y = int(h * 0.665)
for word in ("HERMES", "AGENT"):
    tw = d.textlength(word, font=f_big)
    d.text(((w - tw) / 2, y), word, font=f_big, fill=LIGHT)
    y += int(W * 0.115) * S
f_small = font(int(W * 0.026) * S, idx=7)
tag = "OFFLINE  ·  MESSENGER OF MUSIC"
tw = d.textlength(tag, font=f_small)
d.text(((w - tw) / 2, y + 14 * S), tag, font=f_small, fill=LINE)

canvas.resize((W, H), Image.LANCZOS).save(out)
print(f"wrote {out} ({W}x{H}, {theme})")
