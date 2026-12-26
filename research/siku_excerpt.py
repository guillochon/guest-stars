"""Find passages in the scans of the Siku Quanshu and cut them out, for data/excerpts/*.json.

The Kanripo texts in corpus/ keep the page and column breaks of the Siku Quanshu (8 columns of 21 characters to a page), and the scans on
archive.org ("06058785.cn") show one page to an image. So the place of a passage on the page follows from its text.
The page number in the scan is found by comparing the lengths of the columns, and the match is printed.

    python research/siku_excerpt.py FILE.json      needs Pillow, numpy and PyMuPDF

FILE.json is a list of excerpts (see data/excerpts/README.md) which have, in place of image, w, h, box and url:
`name` (of the image), `scan` (archive.org item), `kr` (Kanripo text) and `juan`. `text` must agree with the Kanripo text apart from
punctuation; the == marks give the highlight. Where the border of a page is too broken to be found, `frames` gives it by hand, in pixels of the
image: {"39": [left, top, right, bottom]}. The finished excerpts go to FILE.done.json, the images where research/make_excerpt.py puts them.
"""
import concurrent.futures
import functools
import http.client
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(os.environ.get("EXCERPT_DIR") or ROOT / "out" / "timeline" / "excerpts")
CACHE = Path(os.environ.get("SCAN_CACHE") or ROOT / "papers" / "scans")
SAME = str.maketrans("爲徳眞巻黒歴曆夘寕寜厯閠凖衆産説鷄鶏亀黃㣲宫旣即歳嵗縂靣緑鈎内羣竒佀淸靑隠掲絶頴尢戸稅郞兾𤓰横鬬徃巳已戍柸㑹来㨱厠壊没乆栁岀㬰熈湏",
                     "為德真卷黑歷歷卯寧寧歷閏準眾產說雞雞龜黄微宮既卽歲歲總面綠鉤內群奇似清青隱揭絕穎尤戶税郎冀瓜橫鬭往己己戌杯會來搖廁壞沒久柳出臾熙須")
ROWS, COLS = 21, 8


def norm(s: str) -> str:
    return re.sub(r"[^\u3400-\u9fff\U00020000-\U0003ffff〇]", "", s.translate(SAME))


@functools.lru_cache(None)
def pages(kr: str, juan: int):
    """The columns of each page, and one record (character, page, column, row, half) for each character."""
    raw = (ROOT / "corpus" / kr / f"{kr}_{juan:03d}.txt").read_text(encoding="utf-8")
    leaves = {}  # the mark of the second side stands one column late, so the 16 columns of a leaf are counted off anew
    for leaf, side in re.findall(r"<pb:[^>]*_\d+-(\d+)[ab]>¶?\n?([^<]*)", re.sub(r"<(?!pb:)[^>]*>", "", raw)):
        leaves.setdefault(int(leaf), []).extend(side.rstrip("\n").split("\n"))
    cols, chars = [], []
    for leaf in range(1, max(leaves) + 1):
        lines = leaves.get(leaf, [])
        while len(lines) > 2 * COLS and "¶" in lines:  # some texts have empty lines between the titles which the page has not
            lines.remove("¶")
        for side in (lines[:COLS], lines[COLS:]):
            cols.append([])
            for line in side:
                line = re.sub(r"&[^;]*;", "〓", line.replace("¶", ""))
                row, c = 0, len(cols[-1])
                for m in re.finditer(r"\(([^/)]*)/?([^)]*)\)|(.)", line):
                    if m[3]:
                        if m[3] not in "　 ":
                            chars.append((m[3], len(cols) - 1, c, row, 0))
                        row += 1
                    else:
                        for half, part in ((1, m[1]), (2, m[2])):
                            for i, ch in enumerate(part):
                                if ch not in "　 ":
                                    chars.append((ch, len(cols) - 1, c, row + i, half))
                        row += max(len(m[1]), len(m[2]))
                cols[-1].append(row)
    chars = [(norm(c), *rest) for c, *rest in chars]
    return cols, [c for c in chars if c[0]]


def locate(kr, juan, text, nth=0):
    chars = pages(kr, juan)[1]
    whole = "".join(c[0] for c in chars)
    want = norm(text)
    at = [m.start() for m in re.finditer(re.escape(want), whole)]
    if len(at) <= nth:
        k = max((n for n in range(len(want) + 1) if want[:n] in whole), default=0)
        i = whole.find(want[:k])
        raise LookupError(f"not found after {want[max(0, k - 8):k]!r}: text has {whole[i + k:i + k + 12]!r}, wanted {want[k:k + 12]!r}")
    return chars[at[nth]:at[nth] + len(want)]


def fetch(scan, n):
    f = CACHE / scan / f"n{n}.jpg"
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        for wait in (0, 3, 8):
            time.sleep(wait)
            try:
                q = urllib.request.Request(f"https://archive.org/download/{scan}/page/n{n}.jpg", headers={"User-Agent": "Mozilla/5.0"})
                f.write_bytes(urllib.request.urlopen(q, timeout=60).read())
                break
            except (OSError, http.client.HTTPException) as e:
                err = e
        else:
            raise err
    return Image.open(f).convert("L")


def edges(im):
    """The ink of a page, and the edges of its text: left, top, right, bottom. Borders and rules are often broken, so the nine rules are
    fitted together, as a comb."""
    dark = np.asarray(im) < 128
    h, w = dark.shape
    k = max(3, h // 400)
    thick = np.convolve(dark.mean(1), np.ones(k) / k, "same")
    for least in (.2, .1):  # a faint border needs the lower bar
        lines = np.where(thick > least * dark.any(0).mean())[0]
        if len(lines) >= 4 and lines[-1] - lines[0] >= w * .69:
            break
    else:
        return None
    y0, y1 = lines[0], lines[-1]
    y0, y1 = y0 + .0155 * (y1 - y0), y1 - .0155 * (y1 - y0)
    k = max(3, w // 250)
    ink = np.convolve(dark[int(y0):int(y1)].mean(0), np.ones(k) / k, "same")
    # a rule has more ink than the white next to it
    side = round((y1 - y0) * .012)
    rule = ink - np.maximum(np.roll(ink, side), np.roll(ink, -side))
    full = np.where(ink > .02)[0]
    if len(full) < 4:
        return None
    a, b = full[0], full[-1]
    best = None
    for pitch in np.arange(.0785, .0845, .0005) * (y1 - y0):
        for x in np.arange(a - .1 * pitch, b - 7.9 * pitch, max(1, w / 900)):
            at = np.round(x + pitch * np.arange(9)).astype(int)
            at = at[(at >= 0) & (at < w)]
            score = np.minimum(rule[at], .5).sum()
            if best is None or score > best[0]:
                best = score, x, pitch
    if best is None:
        return None
    _, x, pitch = best
    return dark, (x, y0, x + 8 * pitch, y1)


def lengths(im):
    """How far down each column has ink, right to left, in rows."""
    if not (f := edges(im)):
        return None
    dark, (x0, y0, x1, y1) = f
    cw, rh = (x1 - x0) / COLS, (y1 - y0) / ROWS
    out = []
    for c in range(COLS):
        a = dark[int(y0 + rh * .1):int(y1 - rh * .1), max(0, int(x1 - (c + 1) * cw + cw * .2)):int(x1 - c * cw - cw * .2)]
        ink = np.where(a.mean(1) > .03)[0] if a.size else []
        out.append(float((ink.max() + rh * .1) / rh) if len(ink) else 0.)
    return out


@functools.lru_cache(None)
def volume(scan):
    """The lengths of the columns on every page of a scan, from its small PDF; kept in the cache."""
    f = CACHE / scan / "lengths.json"
    if not f.exists():
        import pymupdf
        f.parent.mkdir(parents=True, exist_ok=True)
        q = urllib.request.Request(f"https://archive.org/download/{scan}/{scan}.pdf", headers={"User-Agent": "Mozilla/5.0"})
        doc, out = pymupdf.open(stream=urllib.request.urlopen(q, timeout=100).read()), []
        for p in doc:
            z = 900 / p.rect.height
            pix = p.get_pixmap(matrix=pymupdf.Matrix(z, z), colorspace=pymupdf.csGRAY)
            out.append(lengths(Image.frombytes("L", (pix.width, pix.height), pix.samples)))
        f.write_text(json.dumps(out), encoding="utf-8")
    return json.loads(f.read_text(encoding="utf-8"))


@functools.lru_cache(None)
def offset(scan, kr, juan, page):
    """The number to add to a page of the text for its page of the scan, with the share of unfull columns that differ, for the best and the
    next match. Only the pages around it are compared, since a volume can have a title page or a blank more than the text."""
    want, got = pages(kr, juan)[0], volume(scan)
    for reach in (8, 14, 22, 40, 400):
        near = range(max(0, page - reach), min(len(want), page + reach + 1))
        if sum(0 < x < 18 for i in near for x in want[i]) >= 40:
            break
    tries = []
    for k in range(-page, len(got) - page):
        pairs = [(a, b) for i in near if 0 <= i + k < len(got) and got[i + k]
                 for a, b in zip(got[i + k], (want[i] + [0] * COLS)[:COLS]) if a < 18 or b < 18]  # full columns tell nothing
        if len(pairs) >= 12:
            tries.append((sum(abs(a - b) > 1.4 for a, b in pairs) / len(pairs), k))
    tries.sort()
    return tries[0][1], tries[0][0], tries[1][0]


def cut(r):
    text = r["text"]
    place = locate(r["kr"], r["juan"], text, r.get("nth", 0))
    marks, key, i = [], False, 0
    for piece in re.split("(==)", text):
        if piece == "==":
            key = not key
        else:
            marks += [key] * len(norm(piece))
    strips, boxes, first, notes = [], [], None, []
    for page in sorted({p for _, p, *_ in place}):
        k, score, second = offset(r["scan"], r["kr"], r["juan"], page)
        n = page + k + r.get("shift", 0)
        first = n if first is None else first
        notes.append(f"p{page}=n{n} ({score:.2f}, next {second:.2f})")
        im = fetch(r["scan"], n)
        if str(n) in r.get("frames", {}):
            x0, y0, x1, y1 = r["frames"][str(n)]
            y0, y1 = y0 + .0155 * (y1 - y0), y1 - .0155 * (y1 - y0)
        else:
            x0, y0, x1, y1 = edges(im)[1]
        cw, rh = (x1 - x0) / COLS, (y1 - y0) / ROWS
        here = [(c, row, half, m) for (_, p, c, row, half), m in zip(place, marks) if p == page]
        c0, c1 = min(h[0] for h in here), max(h[0] for h in here)
        left, right = x1 - (c1 + 1) * cw - cw * .04, x1 - c0 * cw + cw * .04
        t, b = y0 + 2, y1 - 2
        strips.append(im.crop((round(left), round(t), round(right), round(b))))
        for c in range(c0, c1 + 1):
            rs = [(row, half) for cc, row, half, m in here if cc == c and m]
            if rs:
                halves = {h for _, h in rs}
                xa = x1 - (c + 1) * cw + (cw / 2 if halves == {1} else 0)
                xb = x1 - c * cw - (cw / 2 if halves == {2} else 0)
                a, z = min(rs)[0], max(rs)[0] + 1
                boxes.append((len(strips) - 1, xa - left, a * rh - 2, xb - left, min(z * rh + rh * .08, b - t)))
    H = max(s.height for s in strips)
    gap = 0 if len(strips) == 1 else 14
    W = sum(s.width for s in strips) + gap * (len(strips) - 1)
    sheet, x, xs = Image.new("L", (W, H), 205 if gap else 255), W, []
    for s in strips:  # the first page stands on the right
        x -= s.width
        sheet.paste(s, (x, 0))
        xs.append(x)
        x -= gap
    k = 900 / H if H > .9 * W else 1000 / W
    small = sheet.resize((round(W * k), round(H * k)), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    small.save(OUT / f"{r['name']}.webp", quality=70, method=6)
    box = []
    for s, xa, ya, xb, yb in boxes:
        xa, xb = max(0, (xa + xs[s]) / W), min(.999, (xb + xs[s]) / W)
        ya, yb = max(0, ya / H), min(.999, yb / H)
        box.append([round(xa, 3), round(ya, 3), round(xb - xa, 3), round(yb - ya, 3)])
    done = {k: v for k, v in r.items() if k not in ("name", "scan", "kr", "juan", "nth", "shift", "frames")}
    done |= {"image": r["name"], "w": small.width, "h": small.height, "box": box, "url": f"https://archive.org/details/{r['scan']}/page/n{first}"}
    if len(strips) > 1:
        extra = "The passage runs over two pages: the picture puts their columns side by side, and the link opens the first."
        done["note"] = f"{r['note']} {extra}" if r.get("note") else extra
    return done, notes


def main(name):
    todo = json.loads(Path(name).read_text(encoding="utf-8"))
    groups = {}
    for r in todo:
        groups.setdefault((r["scan"], r["juan"]), []).append(r)

    def work(rs):
        out = []
        for r in rs:
            try:
                d, notes = cut(r)
                out.append((d, f"{r['name']}: {'; '.join(notes)}"))
            except Exception as e:
                out.append((None, f"!! {r['name']}: {type(e).__name__} {e}"))
        return out

    done = []
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for part in pool.map(work, groups.values()):
            for d, note in part:
                print(note)
                if d:
                    done.append(d)
    Path(name).with_suffix(".done.json").write_text(json.dumps(done, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(done), "of", len(todo))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1])
