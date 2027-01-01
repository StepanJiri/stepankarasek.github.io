"""Writes the size and a tiny blurred copy of every image to _data/image_sizes.json."""
import base64
import io
import json
from pathlib import Path

from PIL import Image, ImageOps

TYPES = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
sizes = {}


def preview(image, width, height):
    """A very small copy of the image inside a blurring SVG, as a data address."""
    small = ImageOps.exif_transpose(image).convert("RGB")
    small.thumbnail((20, 20))
    w, h = small.size
    data = io.BytesIO()
    small.save(data, "WEBP", quality=50)
    tiny = base64.b64encode(data.getvalue()).decode()
    svg = (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}' "
        f"viewBox='0 0 {w} {h}' preserveAspectRatio='none'>"
        "<filter id='b' color-interpolation-filters='sRGB'>"
        "<feGaussianBlur stdDeviation='1' edgeMode='duplicate'/>"
        "<feComponentTransfer><feFuncA type='discrete' tableValues='1 1'/></feComponentTransfer>"
        "</filter>"
        f"<image filter='url(#b)' width='{w}' height='{h}' preserveAspectRatio='none' "
        f"href='data:image/webp;base64,{tiny}'/></svg>"
    )
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


for path in sorted(Path("assets/images").rglob("*")):
    if path.suffix.lower() not in TYPES:
        continue
    try:
        with Image.open(path) as image:
            width, height = image.size
            # phone photos can be stored sideways
            if image.getexif().get(274) in (5, 6, 7, 8):
                width, height = height, width
            small = preview(image, width, height)
    except OSError as error:
        print(f"Skipped {path}: {error}")
        continue
    sizes["/" + path.as_posix()] = [width, height, small]

out = Path("_data/image_sizes.json")
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(sizes, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"{len(sizes)} images measured")
