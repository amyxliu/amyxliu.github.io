"""Prepare the website's photos before Jekyll builds the site.

GitHub runs this automatically every time the site is published
(see .github/workflows/pages.yml), so you never need to run it yourself.

For every photo in media/ it:
  1. Turns sideways phone/camera photos upright for good (this is what
     caused the stretched pop-up pictures in the old Publii site).
  2. Shrinks anything wider or taller than MAX_SIDE pixels.
  3. Removes hidden photo data (camera info, GPS location).
  4. Makes a small thumbnail in a thumbs/ folder next to the photo,
     used for gallery grids.
  5. Writes every photo's width and height to _data/image_sizes.json,
     which the pop-up photo viewer needs.

To preview the site on a computer: python scripts/prepare_images.py
"""

import json
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
MEDIA = ROOT / "media"
SIZES_FILE = ROOT / "_data" / "image_sizes.json"

MAX_SIDE = 2400       # longest side of a full-size photo, in pixels
THUMB_WIDTH = 720     # width of gallery thumbnails, in pixels
JPEG_QUALITY = 85
PHOTO_TYPES = {".jpg", ".jpeg", ".png", ".webp"}


def save(img, path):
    if path.suffix.lower() in {".jpg", ".jpeg"}:
        img.convert("RGB").save(path, quality=JPEG_QUALITY, optimize=True, progressive=True)
    else:
        img.save(path, optimize=True)


def prepare(path):
    """Fix one photo in place. Returns its final (width, height)."""
    with Image.open(path) as original:
        original.load()
        has_metadata = bool(original.getexif())
        img = ImageOps.exif_transpose(original)
        changed = has_metadata
        if max(img.size) > MAX_SIDE:
            img.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
            changed = True
        if changed:
            save(img, path)
        size = img.size

    thumb = path.parent / "thumbs" / path.name
    if not thumb.exists() or thumb.stat().st_mtime < path.stat().st_mtime:
        thumb.parent.mkdir(exist_ok=True)
        with Image.open(path) as img:
            height = round(img.height * THUMB_WIDTH / img.width)
            small = img.resize((THUMB_WIDTH, height), Image.LANCZOS) if img.width > THUMB_WIDTH else img.copy()
            save(small, thumb)
    return size


def main():
    sizes = {}
    for path in sorted(MEDIA.rglob("*")):
        if path.suffix.lower() not in PHOTO_TYPES or "thumbs" in path.parts:
            continue
        width, height = prepare(path)
        sizes["/" + path.relative_to(ROOT).as_posix()] = [width, height]
        print(f"{width:>5} x {height:<5} {path.relative_to(ROOT)}")
    SIZES_FILE.parent.mkdir(exist_ok=True)
    SIZES_FILE.write_text(json.dumps(sizes, indent=1) + "\n")
    print(f"Prepared {len(sizes)} photos.")


if __name__ == "__main__":
    main()
