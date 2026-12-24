#!/usr/bin/env python3
"""Draw the lift and stand points diagram for the A3 (8P Sportback).

Usage:
    python3 tools/draw_lift_points_diagram.py

Writes images/reference/lift-points.png. Positions are schematic. Edit the
S_POS, J_POS and BLOCKED lists below as the real positions are confirmed on
the car and as repairs are done. Needs Pillow (pip install Pillow).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "reference" / "lift-points.png"
W, H, S = 1400, 1200, 2

BOLD = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/Library/Fonts/Arial Bold.ttf", "C:/Windows/Fonts/arialbd.ttf"]
REG = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/Library/Fonts/Arial.ttf", "C:/Windows/Fonts/arial.ttf"]

BLUE = (30, 64, 140)
ORANGE = (210, 105, 10)
RED = (200, 50, 50)
AMBER = (235, 165, 20)
GREY = (110, 110, 110)

K, OX, OY = 1.1, 120, 110  # scale and offset for the car drawing (base coordinates from the overview diagram)

# Official stand points (sill jacking points) and community-sourced jack points
S_POS = {"S1": (113, 330), "S2": (427, 330), "S3": (113, 670), "S4": (427, 670)}
J_POS = {"J1": (196, 276), "J2": (344, 276), "J3": (196, 728), "J4": (344, 728)}
# Points that photos show are next to damaged metal. Remove a label once that area is repaired or confirmed sound.
BLOCKED = ["S2", "S4", "J2", "J4"]


def T(x, y):
    return (OX + (x - 93) * K, OY + (y - 70) * K)


def font(paths, size):
    for p in paths:
        try:
            return ImageFont.truetype(p, int(size * S))
        except OSError:
            continue
    return ImageFont.load_default()


img = Image.new("RGB", (W * S, H * S), "white")
d = ImageDraw.Draw(img)


def box(x0, y0, x1, y1):
    return [int(v * S) for v in (x0, y0, x1, y1)]


def tbox(x0, y0, x1, y1):
    a, b = T(x0, y0), T(x1, y1)
    return box(a[0], a[1], b[0], b[1])


def line(points, fill, width, dash=None):
    if not dash:
        d.line([(int(x * S), int(y * S)) for x, y in points], fill=fill, width=int(width * S), joint="curve")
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


def hatch(rect, color):
    x0, y0, x1, y1 = [int(v) for v in rect]
    w, h = x1 - x0, y1 - y0
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for off in range(-h, w, 16 * S):
        ld.line([(off, h), (off + h, 0)], fill=color + (190,), width=3 * S // 2)
    img.paste(layer, (x0, y0), layer)
    d.rectangle(rect, outline=color, width=2 * S)


def stand_marker(center, label):
    x, y = center
    d.rounded_rectangle(box(x - 24, y - 15, x + 24, y + 15), radius=6 * S, fill=BLUE, outline="white", width=2 * S)
    text((x, y), label, font(BOLD, 18), fill="white", anchor="mm")


def jack_marker(center, label):
    x, y, r = center[0], center[1], 21
    d.ellipse(box(x - r, y - r, x + r, y + r), fill="white")
    for a in range(0, 360, 40):
        d.arc(box(x - r, y - r, x + r, y + r), a, a + 24, fill=ORANGE, width=int(4 * S))
    text((x, y), label, font(BOLD, 18), fill=ORANGE, anchor="mm")


def cross(center, size=30):
    x, y = center
    for w, col in ((9, "white"), (5, RED)):
        line([(x - size, y - size), (x + size, y + size)], col, w)
        line([(x - size, y + size), (x + size, y - size)], col, w)


def warning_triangle(cx, cy, size=20, fill=AMBER):
    d.polygon([(cx * S, (cy - size) * S), ((cx + size) * S, (cy + size * 0.8) * S), ((cx - size) * S, (cy + size * 0.8) * S)],
              fill=fill, outline=(120, 80, 0))
    text((cx, cy + 3), "!", font(BOLD, int(size * 1.1)), fill=(60, 40, 0), anchor="mm")


# ---------- Car, plan view, front at the top ----------
d.rounded_rectangle(tbox(93, 70, 447, 918), radius=int(70 * K * S), fill=(236, 236, 236), outline=(90, 90, 90), width=3 * S)
d.rectangle(tbox(150, 320, 390, 690), fill=(247, 247, 247), outline=(170, 170, 170), width=2 * S)        # floor pan
d.rectangle(tbox(150, 165, 390, 300), fill=(214, 226, 214), outline=(90, 120, 90), width=2 * S)         # front subframe
d.rectangle(tbox(150, 716, 390, 800), fill=(214, 226, 214), outline=(90, 120, 90), width=2 * S)         # rear subframe
d.rectangle(tbox(100, 316, 126, 684), fill=(200, 215, 235), outline=(70, 100, 150), width=2 * S)        # sills
d.rectangle(tbox(414, 316, 440, 684), fill=(200, 215, 235), outline=(70, 100, 150), width=2 * S)
for cx, cy in [(116, 242), (424, 242), (116, 758), (424, 758)]:                                          # wheels
    a, b = T(cx - 21, cy - 64), T(cx + 21, cy + 64)
    d.rounded_rectangle(box(a[0], a[1], b[0], b[1]), radius=10 * S, fill=(55, 55, 55))

# Exhaust (keep clear)
line([T(250, 306), T(250, 700), T(250, 845)], GREY, 6)
a, b = T(205, 830), T(330, 880)
d.rounded_rectangle(box(a[0], a[1], b[0], b[1]), radius=14 * S, fill=(150, 150, 150), outline=(90, 90, 90), width=2 * S)
text(T(262, 520), "exhaust", font(REG, 15), fill=(80, 80, 80), anchor="lm")

# Never-lift zones
hatch(tbox(205, 105, 295, 325), RED)
hatch(tbox(185, 585, 315, 700), RED)
for (x, y, s) in [(250, 150, "ENGINE"), (250, 175, "SUMP"), (250, 200, "GEARBOX"), (250, 640, "FUEL TANK")]:
    c = T(x, y)
    f = font(BOLD, 14)
    w = d.textlength(s, font=f) / S
    d.rectangle(box(c[0] - w / 2 - 4, c[1] - 11, c[0] + w / 2 + 4, c[1] + 11), fill="white")
    text(c, s, f, fill=RED, anchor="mm")

for label, (x, y) in S_POS.items():
    stand_marker(T(x, y), label)
for label, (x, y) in J_POS.items():
    jack_marker(T(x, y), label)
for label in BLOCKED:
    cross(T(*(S_POS.get(label) or J_POS.get(label))))


# Damage seen in the December 2026 photos
def damage_note(base, anchor, msg):
    wx, wy = T(*base)
    warning_triangle(wx, wy)
    line([(wx - 18, wy + 4), T(*anchor)], AMBER, 3)
    for i, s in enumerate(wrap(msg, font(REG, 15), 135)):
        text((wx + 26, wy - 22 + i * 20), s, font(REG, 15), fill=(120, 80, 0))


damage_note((472, 255), (440, 318), "Front driver's side: holes and a delaminating sill seam in the photos.")
damage_note((472, 745), (440, 684), "Rear driver's side: split seams and flaking metal near a mounting bolt.")

# Orientation
text(T(270, 40), "FRONT", font(BOLD, 24), anchor="mm")
text(T(270, 950), "REAR", font(BOLD, 24), anchor="mm")
text((OX - 10, 1120), "Passenger (left)", font(BOLD, 18), anchor="lm")
text((OX + 389 + 10, 1120), "Driver (right)", font(BOLD, 18), anchor="rm")
text((OX - 10, 1155), "View from above, as if the car were see-through. RHD UK car.", font(REG, 16), fill=(80, 80, 80), anchor="lm")

# ---------- Right panel ----------
x0, y = 700, 60
text((x0, y), "Where to jack and put stands", font(BOLD, 32))
y += 52
text((x0, y), "2006 Audi A3 Sportback (8P), schematic and not to scale", font(REG, 18), fill=(90, 90, 90))
y += 54

stand_marker((x0 + 26, y), "S1")
text((x0 + 66, y), "Stand: sill jacking point (slotted rubber pad)", font(REG, 20), anchor="lm")
y += 44
jack_marker((x0 + 26, y), "J1")
text((x0 + 66, y), "Trolley jack: subframe, with a wood block or pad", font(REG, 20), anchor="lm")
y += 44
hatch(box(x0 + 2, y - 15, x0 + 50, y + 15), RED)
text((x0 + 66, y), "Never lift or support here", font(REG, 20), anchor="lm")
y += 44
cross((x0 + 26, y), 16)
text((x0 + 66, y), "Do not load: photos show damage beside it", font(REG, 20), anchor="lm")
y += 44
warning_triangle(x0 + 26, y, 17)
text((x0 + 66, y), "Damage seen in the photos", font(REG, 20), anchor="lm")
y += 38
for i, s in enumerate(wrap("Solid S markers are documented. Dashed J markers come from owner forums and still need confirming on the car.", font(REG, 17), 640)):
    text((x0, y + i * 23), s, font(REG, 17), fill=(80, 80, 80))
y += 23 * 3 + 26

text((x0, y), "Right now", font(BOLD, 24), fill=RED)
y += 40
now = [
    "Do not put a jack or stand on any driver's side point (S2, S4, J2, J4). The photos show split seams and holes beside them.",
    "Use drive-on ramps and chocks for inspection. Ramps load the tyres, not the body.",
    "If a wheel has to come off, have a garage assess the rust first. Tell them before they use a lift, because lifts take the car by the sill points.",
]


def numbered(items, y, color):
    for n, s in enumerate(items, start=1):
        d.ellipse(box(x0, y - 4, x0 + 30, y + 26), fill=color)
        text((x0 + 15, y + 11), str(n), font(BOLD, 17), fill="white", anchor="mm")
        lines = wrap(s, font(REG, 18), 600)
        for i, ln in enumerate(lines):
            text((x0 + 46, y + 11 + i * 24), ln, font(REG, 18), anchor="lm")
        y += max(1, len(lines)) * 24 + 16
    return y


y = numbered(now, y, RED)
y += 14
text((x0, y), "Once the driver's side is repaired or confirmed sound", font(BOLD, 22))
y += 40
later = [
    "Level, firm ground. Handbrake on, DSG in P, chock the wheels that stay on the ground.",
    "Put a flat rubber pad or hardwood block on the jack. Never a bare cup on the sill.",
    "Lift one end at J, then fit stands at S on both sides, each with a slotted rubber pad.",
    "Lower onto the stands, leave the jack lightly raised under J as a backup, and push the car at shoulder height to check it is solid.",
    "Never get under a car held only by the jack.",
]
y = numbered(later, y, BLUE)

OUT.parent.mkdir(parents=True, exist_ok=True)
img.resize((W, H), Image.LANCZOS).save(OUT, "PNG", optimize=True)
print(f"Saved {OUT.relative_to(ROOT)} (panel ends at y={y})")
