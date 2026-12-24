"""Cut an excerpt out of a page image: needs Pillow, and PyMuPDF for PDFs.

    python research/make_excerpt.py page SOURCE [PAGE] OUT.png            a page with a red ruler, to find the place
    python research/make_excerpt.py cut NAME SOURCE [PAGE] X0 Y0 X1 Y1     fractions of the page -> out/timeline/excerpts/NAME.webp
    python research/make_excerpt.py show FILE.json OUT.png                 all images of one data file with their highlights

PAGE counts from 0. `cut` prints w and h for the data file. Tall cuts (columns of Chinese) become 900 pixels high,
others up to 1,000 pixels wide; the picture is never changed otherwise.
"""
import json
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw

# EXCERPT_DIR sends the images to another folder, for work that is not ready for the site
OUT = Path(os.environ.get("EXCERPT_DIR") or Path(__file__).resolve().parents[1] / "out" / "timeline" / "excerpts")


def load(source, page=None):
    if page is None:
        return Image.open(source).convert("RGB")
    import pymupdf
    p = pymupdf.open(source)[int(page)]
    widest = max((i[2] for i in p.get_images(full=True)), default=0)
    z = min(max(widest / p.rect.width, 2), 8)
    pix = p.get_pixmap(matrix=pymupdf.Matrix(z, z))
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def page(*a):
    im = load(*a[:-1])
    im.thumbnail((1600, 1600))
    d = ImageDraw.Draw(im)
    for i in range(1, 20):
        n = 22 if i % 2 == 0 else 10
        d.line((im.width * i / 20, 0, im.width * i / 20, n), fill="red", width=2)
        d.line((0, im.height * i / 20, n, im.height * i / 20), fill="red", width=2)
    im.save(a[-1])


def cut(name, *a):
    *src, x0, y0, x1, y1 = a
    im = load(*src)
    x0, y0, x1, y1 = (float(v) for v in (x0, y0, x1, y1))
    im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
    s = 900 / im.height if im.height > 1.6 * im.width else min(1000 / im.width, 1.6)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    im.save(OUT / f"{name}.webp", quality=70, method=6)
    print(json.dumps({"image": name, "w": im.width, "h": im.height}), (OUT / f"{name}.webp").stat().st_size // 1024, "KB")


def show(data, out):
    tiles = []
    for r in json.loads(Path(data).read_text(encoding="utf-8")):
        if not r.get("image"):
            continue
        im = Image.open(OUT / f"{r['image']}.webp").convert("RGB")
        o = im.copy()
        for x, y, w, h in r["box"]:
            ImageDraw.Draw(o).rectangle((x * im.width, y * im.height, (x + w) * im.width, (y + h) * im.height), fill="#ffd23c")
        im = Image.blend(im, o, .42)
        im.thumbnail((640, 640))
        tiles.append((r["image"], im))
    x = y = row = 0
    spots = []
    for n, im in tiles:
        if x + im.width > 1900:
            x, y, row = 0, y + row + 26, 0
        spots.append((n, im, x, y))
        x, row = x + im.width + 12, max(row, im.height)
    sheet = Image.new("RGB", (1920, y + row + 26), "#888")
    for n, im, x, y in spots:
        ImageDraw.Draw(sheet).text((x, y + 2), n, fill="yellow")
        sheet.paste(im, (x, y + 16))
    sheet.save(out)
    print(len(tiles), "images", sheet.size)


if __name__ == "__main__":
    {"page": page, "cut": cut, "show": show}[sys.argv[1]](*sys.argv[2:])
