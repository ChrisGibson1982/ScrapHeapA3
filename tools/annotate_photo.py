#!/usr/bin/env python3
"""Draw numbered markings and a legend on a photo, from a JSON spec.

Usage:
    python3 tools/annotate_photo.py images/annotated/2026-12/<name>.json

Spec format (paths are relative to the repo root):
{
  "source": "photos/2026-12_area_angle.jpg",
  "output": "images/annotated/2026-12/2026-12_area_angle_annotated.jpg",
  "items": [
    {"n": 1, "shape": "ellipse", "box": [x0, y0, x1, y1], "color": "red",
     "badge": [x, y], "label": "What to look at and why"},
    {"n": 2, "shape": "polygon", "points": [[x, y], ...], "color": "amber",
     "badge": [x, y], "label": "..."}
  ]
}

Shapes: ellipse, rect (both use "box") and polygon (uses "points").
Several items can share a number; the legend shows the first label for each number.
Colours: red = damage, amber = check closer, green = drain or access hole,
blue = wax access point.

The original photo is never changed. Needs Pillow (pip install Pillow).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
COLORS = {
    "red": (220, 38, 38),
    "amber": (245, 158, 11),
    "green": (22, 163, 74),
    "blue": (37, 99, 235),
}
KEY = [
    ("red", "Damage"),
    ("amber", "Check closer"),
    ("green", "Drain or access hole"),
    ("blue", "Wax access point"),
]
FONT_FILES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
]


def load_font(size):
    for path in FONT_FILES:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def wrap(draw, text, font, max_width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def badge(draw, center, number, color, radius, font):
    x, y = center
    draw.ellipse([x - radius, y - radius, x + radius, y + radius],
                 fill=COLORS[color], outline=(255, 255, 255), width=max(3, radius // 8))
    text_color = (30, 30, 30) if color == "amber" else (255, 255, 255)
    draw.text((x, y), str(number), fill=text_color, font=font, anchor="mm")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    spec = json.loads(Path(sys.argv[1]).read_text())
    photo = ImageOps.exif_transpose(Image.open(ROOT / spec["source"])).convert("RGB")
    width, height = photo.size
    draw = ImageDraw.Draw(photo)
    line_w = max(6, width // 260)
    radius = max(22, width // 65)
    badge_font = load_font(int(radius * 1.2))

    for item in spec["items"]:
        color = COLORS[item.get("color", "red")]
        if item["shape"] == "ellipse":
            draw.ellipse(item["box"], outline=color, width=line_w)
        elif item["shape"] == "rect":
            draw.rectangle(item["box"], outline=color, width=line_w)
        elif item["shape"] == "polygon":
            pts = [tuple(p) for p in item["points"]]
            draw.line(pts + [pts[0]], fill=color, width=line_w, joint="curve")
        else:
            sys.exit(f"Unknown shape: {item['shape']}")
    for item in spec["items"]:
        badge(draw, item["badge"], item["n"], item.get("color", "red"), radius, badge_font)

    # Legend panel under the photo
    legend, seen = [], set()
    for item in spec["items"]:
        if item["n"] not in seen:
            seen.add(item["n"])
            legend.append(item)
    text_font = load_font(max(26, width // 55))
    pad = width // 45
    scratch = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    text_x = pad + radius * 2 + pad // 2
    rows = []
    for item in sorted(legend, key=lambda i: i["n"]):
        lines = wrap(scratch, item["label"], text_font, width - text_x - pad)
        rows.append((item, lines))
    line_h = int(text_font.size * 1.35)
    panel_h = pad + sum(max(len(l), 1) * line_h + pad // 2 for _, l in rows) + line_h + pad
    out = Image.new("RGB", (width, height + panel_h), (255, 255, 255))
    out.paste(photo, (0, 0))
    pd = ImageDraw.Draw(out)
    y = height + pad
    for item, lines in rows:
        badge(pd, (pad + radius, y + radius), item["n"], item.get("color", "red"), radius, badge_font)
        ty = y + max(0, radius - line_h // 2)
        for line in lines:
            pd.text((text_x, ty), line, fill=(30, 30, 30), font=text_font)
            ty += line_h
        y += max(len(lines) * line_h, radius * 2) + pad // 2
    # Colour key
    x = pad
    for name, text in KEY:
        pd.rectangle([x, y + 4, x + line_h * 0.7, y + 4 + line_h * 0.7], fill=COLORS[name])
        x += int(line_h * 0.7) + 10
        pd.text((x, y), text, fill=(60, 60, 60), font=text_font)
        x += int(pd.textlength(text, font=text_font)) + pad
    dest = ROOT / spec["output"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    out.save(dest, "JPEG", quality=88)  # saved without metadata
    print(f"Saved {dest.relative_to(ROOT)} ({out.width}x{out.height})")


if __name__ == "__main__":
    main()
