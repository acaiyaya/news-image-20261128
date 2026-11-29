from io import BytesIO
from pathlib import Path

from PIL import Image


TARGET_BYTES = 150_000


def optimize(path):
    with Image.open(path) as image:
        rgb = image.convert("RGB")

    smallest = None
    for color_count in (128, 96, 64):
        indexed = rgb.quantize(colors=color_count, method=Image.Quantize.MEDIANCUT)
        with BytesIO() as buffer:
            indexed.save(buffer, format="PNG", optimize=True)
            candidate = buffer.getvalue()
        if smallest is None or len(candidate) < len(smallest):
            smallest = candidate
        if len(candidate) < TARGET_BYTES:
            break

    path.write_bytes(smallest)


if __name__ == "__main__":
    optimize(Path(__file__).with_name("entry.png"))
