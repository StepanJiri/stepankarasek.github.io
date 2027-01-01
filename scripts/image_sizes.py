"""Writes the size and the colours of every image to _data/image_sizes.json."""
import json
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

TYPES = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
sizes = {}


def preview(image):
    """20 soft circles of the image's own colours, as CSS."""
    image = ImageOps.exif_transpose(image)
    # see-through images would show the circles behind them, so they get none
    if image.convert("RGBA").getchannel("A").getextrema()[0] < 255:
        return ""
    image = image.convert("RGB")
    cols, rows = (4, 5) if image.height > image.width else (5, 4)
    small = ImageEnhance.Color(image.resize((cols, rows), Image.Resampling.BOX)).enhance(1.25)
    circles = []
    for y in range(rows):
        for x in range(cols):
            colour = "#%02x%02x%02x" % small.getpixel((x, y))
            at = f"{(x + 0.5) / cols * 100:.0f}% {(y + 0.5) / rows * 100:.0f}%"
            circles.append(f"radial-gradient(55% 55% at {at},{colour},{colour}00)")
    average = "#%02x%02x%02x" % image.resize((1, 1), Image.Resampling.BOX).getpixel((0, 0))
    return f"background-color:{average};background-image:" + ",".join(circles)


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
