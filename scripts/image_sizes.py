"""Writes the width and height of every image to _data/image_sizes.json."""
import json
from pathlib import Path

from PIL import Image

TYPES = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
sizes = {}

for path in sorted(Path("assets/images").rglob("*")):
    if path.suffix.lower() not in TYPES:
        continue
    try:
        with Image.open(path) as image:
            width, height = image.size
            # phone photos can be stored sideways
            if image.getexif().get(274) in (5, 6, 7, 8):
                width, height = height, width
    except OSError as error:
        print(f"Skipped {path}: {error}")
        continue
    sizes["/" + path.as_posix()] = [width, height]

out = Path("_data/image_sizes.json")
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(sizes, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"{len(sizes)} images measured")
