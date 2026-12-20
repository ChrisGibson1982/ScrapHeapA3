#!/usr/bin/env python3
"""Copy a photo without its metadata (EXIF, including GPS location).

The repo is public, so run every phone photo through this before committing it.

Usage:
    python3 tools/strip_exif.py input.jpg photos/2026-12_area_angle.jpg

Needs Pillow (pip install Pillow).
"""
import sys

from PIL import Image, ImageOps


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")  # apply rotation, then drop metadata
    im.save(dst, "JPEG", quality=90)
    print(f"Saved {dst} ({im.width}x{im.height}) with no metadata")


if __name__ == "__main__":
    main()
