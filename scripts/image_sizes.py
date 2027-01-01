"""Writes the size and a tiny blurred copy of every image to _data/image_sizes.json."""
import base64
import io
import json
from pathlib import Path

from PIL import Image, ImageFilter, ImageOps

TYPES = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
sizes = {}


def preview(image):
    """A very small blurred copy of the image, as a data address."""
    image = ImageOps.exif_transpose(image)
    # see-through images would show the blur behind them, so they get none
    if image.convert("RGBA").getchannel("A").getextrema()[0] < 255:
        return ""
    small = image.convert("RGB")
    small.thumbnail((32, 32))
    data = io.BytesIO()
    small.filter(ImageFilter.GaussianBlur(1)).save(data, "JPEG", quality=60, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(data.getvalue()).decode()


for path in sorted(Path("assets/images").rglob("*")):
    if path.suffix.lower() not in TYPES:
        continue
    try:
        with Image.open(path) as image:
            width, height = image.size
            # phone photos can be stored sideways
            if image.getexif().get(274) in (5, 6, 7, 8):
                width, height = height, width
            small = preview(image)
    except OSError as error:
        print(f"Skipped {path}: {error}")
        continue
    sizes["/" + path.as_posix()] = [width, height, small]

out = Path("_data/image_sizes.json")
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(sizes, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"{len(sizes)} images measured")
