#!/usr/bin/env python3
"""Draw the numbered underside overview that matches the monthly check list.

Usage:
    python3 tools/draw_underside_diagram.py

Writes images/reference/underside-overview.png. Edit the AREAS list or the
positions below if the checklist changes. Needs Pillow (pip install Pillow).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "reference" / "underside-overview.png"
W, H, S = 1000, 1080, 2  # logical size and supersampling factor

BOLD = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/Library/Fonts/Arial Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"]
REG = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/Library/Fonts/Arial.ttf", "C:/Windows/Fonts/arial.ttf"]

AREAS = [
    "Driver's side sill and seam",
    "Passenger side sill and seam",
    "Front driver's side arch",
    "Rear driver's side arch",
    "Front passenger side arch",
    "Rear passenger side arch",
    "Front subframe and mounts",
    "Rear subframe or axle mounts",
    "Floor pan, front to back",
    "Jacking points (4, on the sills)",
    "Brake and fuel lines (routes vary)",
    "Exhaust, flexi and joints",
    "Previous repairs and patches",
]

# Badge positions (logical px): number -> (badge centre, optional leader start)
BADGES = {
    1: ((490, 500), (440, 500)),
    2: ((50, 500), (100, 500)),
    3: ((490, 242), (445, 242)),
    4: ((490, 758), (445, 758)),
    5: ((50, 242), (95, 242)),
    6: ((50, 758), (95, 758)),
    7: ((270, 232), None),
    8: ((270, 758), None),
    9: ((190, 500), None),
    10: ((50, 330), (104, 330)),
    11: ((345, 520), None),
    12: ((250, 610), None),
}


def font(paths, size):
    for p in paths:
        try:
            return ImageFont.truetype(p, int(size * S))
        except OSError:
            continue
    return ImageFont.load_default()


img = Image.new("RGB", (W * S, H * S), "white")
d = ImageDraw.Draw(img)


def pts(*xy):
    return [int(v * S) for v in xy]


def box(x0, y0, x1, y1):
    return pts(x0, y0, x1, y1)


def line(points, fill, width, dash=None):
    flat = [(int(x * S), int(y * S)) for x, y in points]
    if not dash:
        d.line(flat, fill=fill, width=int(width * S), joint="curve")
        return
    on, off = dash
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        length = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        pos = 0
        while pos < length:
            end = min(pos + on, length)
            a = (x0 + (x1 - x0) * pos / length, y0 + (y1 - y0) * pos / length)
            b = (x0 + (x1 - x0) * end / length, y0 + (y1 - y0) * end / length)
            d.line([(a[0] * S, a[1] * S), (b[0] * S, b[1] * S)], fill=fill, width=int(width * S))
            pos += on + off


def text(xy, s, f, fill=(30, 30, 30), anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)


def badge(center, n):
    x, y, r = center[0], center[1], 17
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=(30, 64, 140), outline="white", width=3 * S // 2)
    text((x, y), str(n), font(BOLD, 20), fill="white", anchor="mm")


def wrap(s, f, max_w):
    lines, cur = [], ""
    for word in s.split():
        trial = f"{cur} {word}".strip()
        if d.textlength(trial, font=f) <= max_w * S or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# --- Car (plan view, front at the top) ---
d.rounded_rectangle(box(93, 70, 447, 918), radius=70 * S, fill=(236, 236, 236), outline=(90, 90, 90), width=3 * S)
d.rectangle(box(150, 320, 390, 690), fill=(247, 247, 247), outline=(170, 170, 170), width=2 * S)       # floor pan
d.rectangle(box(150, 165, 390, 300), fill=(214, 226, 214), outline=(90, 120, 90), width=2 * S)       # front subframe
d.rectangle(box(150, 716, 390, 800), fill=(214, 226, 214), outline=(90, 120, 90), width=2 * S)       # rear subframe
d.rectangle(box(100, 316, 126, 684), fill=(200, 215, 235), outline=(70, 100, 150), width=2 * S)      # sills
d.rectangle(box(414, 316, 440, 684), fill=(200, 215, 235), outline=(70, 100, 150), width=2 * S)
for cx, cy in [(116, 242), (424, 242), (116, 758), (424, 758)]:                                         # wheels
    d.rounded_rectangle(box(cx - 21, cy - 64, cx + 21, cy + 64), radius=10 * S, fill=(55, 55, 55))

line([(345, 262), (345, 760)], (205, 120, 30), 3, dash=(14, 9))                                        # brake and fuel lines
line([(250, 306), (250, 700), (250, 845)], (110, 110, 110), 6)                                         # exhaust
line([(250, 325), (262, 333), (238, 341), (262, 349), (238, 357), (250, 365)], (110, 110, 110), 4)     # flexi zigzag
d.rounded_rectangle(box(205, 830, 330, 880), radius=14 * S, fill=(150, 150, 150), outline=(90, 90, 90), width=2 * S)
for jx, jy in [(113, 330), (113, 670), (427, 330), (427, 670)]:                                         # jacking points
    d.polygon(pts(jx, jy - 10, jx + 10, jy, jx, jy + 10, jx - 10, jy), fill=(200, 60, 60), outline="white")
text((272, 345), "flexi", font(REG, 17), fill=(90, 90, 90), anchor="lm")

for n, (center, leader) in BADGES.items():
    if leader:
        line([leader, center], (30, 64, 140), 2)
    badge(center, n)

# Orientation labels
text((270, 38), "FRONT", font(BOLD, 24), anchor="mm")
text((270, 950), "REAR", font(BOLD, 24), anchor="mm")
text((60, 985), "Passenger (left)", font(BOLD, 18), anchor="lm")
text((480, 985), "Driver (right)", font(BOLD, 18), anchor="rm")
for i, s in enumerate(wrap("View from above, as if the car were see-through. Right-hand-drive UK car, so the driver's side is on the right.", font(REG, 17), 440)):
    text((60, 1022 + i * 22), s, font(REG, 17), fill=(80, 80, 80), anchor="lm")

# --- Legend ---
x0 = 560
text((x0, 60), "Checklist areas", font(BOLD, 30))
text((x0, 98), "Numbers match the monthly check log", font(REG, 18), fill=(90, 90, 90))
y = 150
for i, name in enumerate(AREAS, start=1):
    badge((x0 + 17, y), i)
    text((x0 + 48, y), name, font(REG, 22), anchor="lm")
    y += 54

y += 20
text((x0, y), "Markings", font(BOLD, 22))
y += 36
d.polygon(pts(x0 + 8, y - 10, x0 + 18, y, x0 + 8, y + 10, x0 - 2, y), fill=(200, 60, 60), outline="white")
text((x0 + 36, y), "Jacking point", font(REG, 19), anchor="lm")
y += 32
line([(x0 - 2, y), (x0 + 28, y)], (205, 120, 30), 3, dash=(8, 5))
text((x0 + 36, y), "Brake and fuel lines (approximate)", font(REG, 19), anchor="lm")
y += 32
line([(x0 - 2, y), (x0 + 28, y)], (110, 110, 110), 6)
text((x0 + 36, y), "Exhaust (typical route)", font(REG, 19), anchor="lm")
y += 40
for i, s in enumerate(wrap("Simplified schematic, not to scale. Positions differ on the real car, so your own annotated photos are the real reference.", font(REG, 17), 400)):
    text((x0, y + i * 22), s, font(REG, 17), fill=(80, 80, 80), anchor="lm")

OUT.parent.mkdir(parents=True, exist_ok=True)
img.resize((W, H), Image.LANCZOS).save(OUT, "PNG", optimize=True)
print(f"Saved {OUT.relative_to(ROOT)}")
