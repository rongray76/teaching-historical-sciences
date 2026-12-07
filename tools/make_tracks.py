"""Draw the three "Mystery footprints" panels for the elementary activity.

Writes assets/img/elementary/tracks-1.png, tracks-2.png and tracks-3.png (and a combined
tracks-all.png). Run once: python3 tools/make_tracks.py
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent.parent / "assets" / "img" / "elementary"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1400, 520
BG, INK, MUD = (247, 242, 230), (78, 60, 40), (232, 222, 200)
random.seed(7)


def toe(d, x, y, ang, length, width):
    pts = []
    for i in range(24):
        t = 2 * math.pi * i / 24
        px, py = math.cos(t) * length / 2 + length / 2, math.sin(t) * width / 2
        pts.append((x + px * math.cos(ang) - py * math.sin(ang), y + px * math.sin(ang) + py * math.cos(ang)))
    d.polygon(pts, fill=INK)


def foot(d, x, y, heading, size):
    """A three-toed print with its heel at (x, y), pointing along heading (radians)."""
    d.ellipse([x - size * 0.22, y - size * 0.22, x + size * 0.22, y + size * 0.22], fill=INK)
    for spread, length in ((-0.55, 0.95), (0, 1.15), (0.55, 0.95)):
        toe(d, x, y, heading + spread, size * length, size * 0.26)


def trail(d, x0, y0, x1, y1, size, step, gap, jitter=0.0):
    dist = math.hypot(x1 - x0, y1 - y0)
    heading = math.atan2(y1 - y0, x1 - x0)
    n = int(dist // step)
    for i in range(n + 1):
        t = i * step / dist
        side = gap if i % 2 else -gap
        x = x0 + (x1 - x0) * t - math.sin(heading) * side
        y = y0 + (y1 - y0) * t + math.cos(heading) * side
        foot(d, x, y, heading + random.uniform(-jitter, jitter), size)


def panel(n):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    for _ in range(260):  # a little mud texture
        x, y, r = random.randint(0, W), random.randint(0, H), random.randint(2, 7)
        d.ellipse([x - r, y - r, x + r, y + r], fill=MUD)
    if n == 1:   # two trails heading toward the same spot
        trail(d, 40, 380, 1080, 300, 46, 120, 26)
        trail(d, 1360, 40, 1130, 250, 24, 58, 12)
    elif n == 2:  # where the trails meet: a jumble of prints
        trail(d, 40, 320, 520, 280, 46, 120, 26)
        trail(d, 1100, 40, 760, 230, 24, 58, 12)
        for _ in range(9):
            foot(d, random.randint(580, 900), random.randint(170, 390), random.uniform(0, 2 * math.pi), 46)
        for _ in range(11):
            foot(d, random.randint(600, 920), random.randint(150, 400), random.uniform(0, 2 * math.pi), 24)
    else:        # only the big trail leaves, with longer steps
        for _ in range(5):
            foot(d, random.randint(30, 220), random.randint(170, 380), random.uniform(0, 2 * math.pi), 46)
        trail(d, 280, 290, 1360, 200, 46, 175, 24)
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=4)
    im.save(OUT / f"tracks-{n}.png", optimize=True)
    return im


ims = [panel(n) for n in (1, 2, 3)]
combo = Image.new("RGB", (W, H * 3 + 40), (255, 255, 255))
for i, im in enumerate(ims):
    combo.paste(im, (0, i * (H + 20)))
combo.save(OUT / "tracks-all.png", optimize=True)
print("wrote tracks")
