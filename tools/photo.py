"""Prepare an approved food photo with Pillow. Never copy original metadata."""
import re
import sys
from pathlib import Path
from PIL import Image, ImageOps

source, slug = sys.argv[1:]
if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
    sys.exit("Expected a lowercase dish slug")
dest = Path(__file__).resolve().parents[1] / "recipes" / "photos" / (slug + ".jpg")
dest.parent.mkdir(exist_ok=True)
with Image.open(source) as original:
    image = ImageOps.exif_transpose(original).convert("RGB")
    image.thumbnail((1440, 1440))
    image.info.clear()
    image.save(dest, quality=84, optimize=True)
print(dest)
