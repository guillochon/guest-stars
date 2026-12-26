"""Cut the pictures of excerpts from the Joseon annals (sillok) out of the page pictures of sillok.history.go.kr.

The National Institute of Korean History shows the Taebaeksan copy, marks the pictures as free to use with credit
(KOGL type 1), and gives the outline of every article on its page. So a passage is found by its number, and a
character by counting along the outline.

Input: a JSON list of excerpts with two more fields, `_id` (the number of the article) and `_all` (its whole text).
The pages of the site must be in the folder: sil/<id>.v (the answer of /popup/viewer.do) and simg/<page>.jpg
(/images/org_images/...). The site stops answering when it is asked too fast: ask for one thing at a time.

Where the count goes wrong (a wrong outline, or many blanks in a long article), `_mark` gives the marks by hand:
a list of [column of the picture, counted from the right, from 0 (the column added for context comes last); top; bottom], with the picture 900 pixels high.

Run: python research/sillok_excerpt.py FOLDER LIST.json   (needs Pillow; writes LIST.done.json and FOLDER/ex/*.webp)
"""
import json
import re
import statistics
import sys
from pathlib import Path

from PIL import Image

COLUMN = 142  # usual width of a column, in pixels of the page pictures
SPAN = {3744: (320, 3450), 3808: (310, 3515), 4416: (329, 3971), 3712: (311, 3412),
        4608: (634, 4210), 4912: (485, 4561), 4928: (485, 4561), 3616: (370, 3350), 3584: (369, 3320)}  # the text area of a page, by the height of its picture


def chars(s):
    return re.sub(r"[^\u3007\u3400-\u9fff\uf900-\ufaff\U00020000-\U0003ffff]", "", s)


def outline(folder, number):
    """The columns of an article in reading order: page, left, right, top, bottom, height of the page."""
    t = (folder / "sil" / f"{number}.v").read_text(encoding="utf-8")
    images = json.loads(re.search(r"imgArr = (\[.*?\]);", t)[1])
    out = []
    for image, area in zip(images, json.loads(re.search(r"hlArr = (\[.*?\]);", t)[1])):
        tall = int(area["imgsize"].split(",")[1])
        for piece in area["hlcord"].split("||"):
            p = [tuple(map(int, a.split(","))) for a in piece.split("|")]
            x0, x1 = min(x for x, _ in p), max(x for x, _ in p)
            n = max(1, round((x1 - x0) / COLUMN))
            for k in range(n):
                a, b = x1 - (k + 1) * (x1 - x0) / n, x1 - k * (x1 - x0) / n
                x = (a + b) / 2
                ys = sorted(y + (x - u) * (v - y) / (w - u) for (u, y), (w, v) in zip(p, p[1:] + p[:1]) if min(u, w) <= x < max(u, w))
                out.append((image.split("/")[1], a, b, ys[0], ys[-1], tall))
    return out


def cut(folder, r):
    cols = outline(folder, r["_id"])
    whole, shown = chars(r["_all"]), chars(r["text"].replace("==", ""))
    pitch = sum(c[4] - c[3] for c in cols) / (len(whole) + 1)  # the circle before the article counts
    first = whole.index(shown)
    keys, n = [], first  # the marked passages, by the characters of the article
    for i, part in enumerate(r["text"].split("==")):
        if i % 2:
            keys.append((n, n + len(chars(part))))
        n += len(chars(part))
    place, at = [], 0.  # for each column, the characters that it holds
    for c in cols:
        n = (c[4] - c[3]) / pitch
        place.append((at - 1, at + n - 1))
        at += n
    use = [k for k, (p, q) in enumerate(place) if q > first + .4 and p < first + len(shown) - .4]
    strips = []
    for k in use:
        image, x0, x1, y0, y1, tall = cols[k]
        p, q = place[k]
        mark = [(y0 + (max(a, p) - p) * pitch, y0 + (min(b, q) - p) * pitch) for a, b in keys if min(b, q) - max(a, p) > .4]
        if strips and strips[-1]["image"] == image:
            strips[-1]["cols"].append((x0, x1, mark))
        else:
            strips.append({"image": image, "tall": tall, "cols": [(x0, x1, mark)]})
    if len(use) == 1:  # a second column for context: the one before it, or the one after it at the edge of the page
        s = strips[0]
        x0, x1, _ = s["cols"][0]
        s["cols"].append((x1, x1 + COLUMN, []) if x1 < 2200 else (x0 - COLUMN, x0, []))
    pics, boxes, seen = [], [], 0
    for s in strips:
        im = Image.open(folder / "simg" / f"{s['image']}.jpg").convert("RGB")
        k = im.height / s["tall"]
        top, end = SPAN[s["tall"]]
        high, low = (f(v for c in cols if c[0] == s["image"] for v in c[3:5]) for f in (min, max))
        if high < top - 60 or low > end + 60:  # some pages hold more characters to a column than others
            top, end = min(top, high), max(end, low)
        top, end = top - 25, end + 25
        left, right = min(c[0] for c in s["cols"]) - 6, min(max(c[1] for c in s["cols"]) + 6, im.width / k)
        left = max(0, left)
        z = 900 / (end - top)
        pics.append(im.crop((round(left * k), round(top * k), round(right * k), round(end * k))).resize((round((right - left) * z), 900), Image.LANCZOS))
        by_hand = [(c, m) for i, c in enumerate(s["cols"], seen) for m in r.get("_mark", []) if m[0] == i]
        seen += len(s["cols"])
        boxes += [(len(pics) - 1, (c[0] - left) * z, m[1], (c[1] - left) * z, m[2]) for c, m in by_hand]
        if r.get("_mark"):
            continue
        boxes += [(len(pics) - 1, (x0 - left) * z, (m[0] - top) * z, (x1 - left) * z, (m[1] - top) * z) for x0, x1, marks in s["cols"] for m in marks]
    gap = 14
    sheet = Image.new("RGB", (sum(p.width for p in pics) + gap * (len(pics) - 1), 900), (205, 205, 205))
    x, xs = sheet.width, []
    for p in pics:  # the first page stands on the right
        x -= p.width
        sheet.paste(p, (x, 0))
        xs.append(x)
        x -= gap
    (folder / "ex").mkdir(exist_ok=True)
    sheet.save(folder / "ex" / f"{r['image']}.webp", quality=70, method=6)
    W, box = sheet.width, []
    for n, xa, ya, xb, yb in boxes:
        xa, xb, ya, yb = max(0, (xa + xs[n]) / W), min(.999, (xb + xs[n]) / W), max(0, ya / 900), min(.999, yb / 900)
        box.append([round(xa, 3), round(ya, 3), round(xb - xa, 3), round(yb - ya, 3)])
    return {k: v for k, v in r.items() if k[0] != "_"} | {"w": W, "h": 900, "box": box}, pitch


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    folder, name = Path(sys.argv[1]), Path(sys.argv[2])
    todo, done, sizes = json.loads(name.read_text(encoding="utf-8")), [], []
    for r in todo:
        try:
            d, pitch = cut(folder, r)
            done.append(d)
            sizes.append((pitch, r["image"]))
        except Exception as e:
            print(f"!! {r['image']}: {type(e).__name__} {e}")
    usual = statistics.median(p for p, _ in sizes) if sizes else 0
    for p, n in sizes:  # another height of the characters means that the outline and the text do not agree
        if abs(p / usual - 1) > .08:
            print(f"look at {n}: {p:.0f} pixels to a character, usually {usual:.0f}")
    name.with_suffix(".done.json").write_text(json.dumps(done, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(done), "of", len(todo))
