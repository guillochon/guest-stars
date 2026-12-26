"""Find passages in the scans of the National Diet Library of Japan and cut them out, for data/excerpts/*.json.

The library publishes the machine-read text of its free scans with the place of every line. A passage is looked up in that text with
tolerance for misread characters, and the lines around it are cut out of the page image.

    python research/ndl_excerpt.py FILE.json      needs Pillow

FILE.json is a list of excerpts (see data/excerpts/README.md) which have, in place of image, w, h, box and url:
`name` (of the image), `pid` (the number of the book), `frames` ([first, last] to search); and for a short passage `before` and `after`,
the words around it, which are not cut out but help to find it. The == marks in `text` give the highlight.
The share of characters that agree is printed: look at every picture under 0.8. The finished excerpts go to FILE.done.json.
"""
import concurrent.futures
import difflib
import functools
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from siku_excerpt import CACHE, OUT, norm  # noqa: E402

UA = {"User-Agent": "Mozilla/5.0"}


def get(url, f):
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        for wait in (0, 3, 10):
            time.sleep(wait)
            try:
                f.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read())
                break
            except Exception as e:
                err = e
        else:
            raise err
    return f


def lines(pid, n):
    """The lines of one frame in reading order: down the bands of the page, and from right to left in each."""
    f = get(f"https://lab.ndl.go.jp/dl/api/page/{pid}_{n}", CACHE / f"ndl{pid}" / f"{n}.json")
    got = json.loads(json.loads(f.read_text(encoding="utf-8")).get("coordjson") or "[]")
    return [(norm(r["contenttext"]), r["xmin"], r["ymin"], r["xmax"], r["ymax"]) for r in got if norm(r["contenttext"])]


def tiers(rows):
    """Many books print their columns in two or three tiers: split where a level line crosses almost no column."""
    y0, y1 = min(r[2] for r in rows), max(r[4] for r in rows)
    step = (y1 - y0) / 200
    free = [sum(r[2] + step < y < r[4] - step for r in rows) for y in (y0 + i * step for i in range(200))]
    cuts, i = [], 40
    while i < 160:
        if free[i] <= .06 * len(rows) and free[i - 14] > .2 * len(rows) and free[min(199, i + 14)] > .2 * len(rows):
            j = min(range(i, min(i + 12, 160)), key=lambda k: free[k])
            cuts.append(y0 + j * step)
            i = j + 40
        i += 1
    edges = [y0 - 1, *cuts, y1 + 1]
    return [[r for r in rows if a <= (r[2] + r[4]) / 2 < b] for a, b in zip(edges, edges[1:])]


def ordered(rows):
    """The columns of a frame in reading order. Pieces of one column are joined from the top."""
    if not rows:
        return []
    mid = (min(r[1] for r in rows) + max(r[3] for r in rows)) / 2
    out = []
    for half in ([r for r in rows if r[1] + r[3] > 2 * mid], [r for r in rows if r[1] + r[3] <= 2 * mid]):
        for tier in tiers(half) if half else []:
            tier.sort(key=lambda r: -(r[1] + r[3]))
            cols = []
            for r in tier:
                w = r[3] - r[1]
                if cols and abs((cols[-1][0][1] + cols[-1][0][3]) / 2 - (r[1] + r[3]) / 2) < .45 * max(w, 30):
                    cols[-1].append(r)
                else:
                    cols.append([r])
            if not cols:
                continue
            tops, ends = sorted(r[2] for r in tier), sorted(r[4] for r in tier)
            span = tops[len(tops) // 20], ends[-1 - len(ends) // 20]
            out += [(sorted(c, key=lambda r: r[2]), span) for c in cols]
    return out


@functools.cache
def stream(pid, a, b):
    """Every character with its frame, column and height."""
    out = []
    for n in range(a, b + 1):
        for ci, (col, span) in enumerate(ordered(lines(pid, n))):
            for t, x0, y0, x1, y1 in col:
                h = (y1 - y0) / len(t)
                out += [(ch, n, ci, x0, y0 + i * h, x1, y0 + (i + 1) * h, span) for i, ch in enumerate(t)]
    return out


def find(chars, want):
    """Where the wanted characters stand: one index or None for each, and the share found."""
    whole = "".join(c[0] for c in chars)
    votes = {}
    for i in range(len(want) - 1):
        j = whole.find(want[i:i + 2])
        while j >= 0:
            votes[(j - i) // 6] = votes.get((j - i) // 6, 0) + 1
            j = whole.find(want[i:i + 2], j + 1)
    best = (0, None)
    for v in sorted(votes, key=lambda v: -votes[v] - votes.get(v + 1, 0))[:12]:
        a = max(0, v * 6 - 8)
        part = whole[a:a + len(want) + 26]
        m = difflib.SequenceMatcher(None, want, part, autojunk=False)
        at = [None] * len(want)
        for i, j, n in m.get_matching_blocks():
            for k in range(n):
                at[i + k] = a + j + k
        ok = sum(x is not None for x in at)
        if ok > best[0]:
            best = ok, at
    if not best[1]:
        raise LookupError("not found")
    at = best[1]
    for i in range(1, len(at)):  # misread characters stand between their neighbors
        if at[i] is None and at[i - 1] is not None:
            nxt = next((at[k] for k in range(i, len(at)) if at[k] is not None), None)
            if nxt is None or at[i - 1] + 1 < nxt:
                at[i] = min(at[i - 1] + 1, len(chars) - 1)
    for i in range(len(at) - 2, -1, -1):
        if at[i] is None and at[i + 1]:
            at[i] = at[i + 1] - 1
    return at, best[0] / len(want)


def cut(r):
    a, b = r["frames"]
    chars = stream(r["pid"], a, b)
    want, marks, key = "", [], False
    for piece in r["text"].split("=="):
        want += norm(piece)
        marks += [key] * len(norm(piece))
        key = not key
    pre, post = norm(r.get("before", "")), norm(r.get("after", ""))
    at, share = find(chars, pre + want + post)
    at = at[len(pre):len(pre) + len(want)]
    strips, boxes = {}, []
    for i, m in zip(at, marks):
        if i is None:
            continue
        _, n, col, x0, y0, x1, y1, span = chars[i]
        s = strips.setdefault((n, col), {"x": [], "y": [], "span": span, "all": []})
        s["x"] += [x0, x1]
        s["all"] += [y0, y1]
        if m:
            s["y"] += [y0, y1]
    pics, first, runs = [], None, []
    for (n, _), s in strips.items():  # neighboring columns are cut as one piece of the page, in order from the right
        first = first or n
        x0, x1 = min(s["x"]), max(s["x"])
        last = runs[-1] if runs else None
        if last and last["n"] == n and last["span"] == s["span"] and x1 > last["x0"] - (x1 - x0) and x0 < last["x1"]:
            last["x0"], last["x1"] = min(x0, last["x0"]), max(x1, last["x1"])
        else:
            last = {"n": n, "span": s["span"], "x0": x0, "x1": x1, "all": [], "marks": []}
            runs.append(last)
        last["all"] += s["all"]
        if s["y"]:
            m = last["marks"][-1] if last["marks"] else None
            if m and min(m[1], x1) - max(m[0], x0) > .7 * min(m[1] - m[0], x1 - x0):  # two pieces of one column
                m[:] = min(m[0], x0), max(m[1], x1), min(m[2], *s["y"]), max(m[3], *s["y"])
            else:
                last["marks"].append([x0, x1, min(s["y"]), max(s["y"])])
    for s in runs:
        n = s["n"]
        info = json.loads(get(f"https://dl.ndl.go.jp/api/iiif/{r['pid']}/R{n:07d}/info.json", CACHE / f"ndl{r['pid']}" / f"{n}.info").read_text())
        im = Image.open(get(f"https://dl.ndl.go.jp/api/iiif/{r['pid']}/R{n:07d}/full/full/0/default.jpg", CACHE / f"ndl{r['pid']}" / f"{n}.jpg")).convert("L")
        k = im.width / info["width"]
        x0, x1 = s["x0"] - 5, s["x1"] + 5
        y0, y1 = min(s["span"][0], *s["all"]) - 8, max(s["span"][1], *s["all"]) + 8
        pics.append(im.crop((round(x0 * k), round(y0 * k), round(x1 * k), round(y1 * k))))
        boxes += [(len(pics) - 1, (a - x0) * k, (b - x0) * k, (c - y0) * k, (d - y0) * k) for a, b, c, d in s["marks"]]
    H, W = max(p.height for p in pics), sum(p.width for p in pics)
    sheet, x, xs = Image.new("L", (W, H), 255), W, []
    for p in pics:
        x -= p.width
        sheet.paste(p, (x, 0))
        xs.append(x)
    k = 900 / H
    small = sheet.resize((max(1, round(W * k)), 900), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    small.save(OUT / f"{r['name']}.webp", quality=70, method=6)
    box = []
    for i, a, b, c, d in boxes:
        c, d = max(0, c / H), min(.999, d / H)
        box.append([round((xs[i] + a) / W, 3), round(c, 3), round((b - a) / W, 3), round(d - c, 3)])
    done = {k: v for k, v in r.items() if k not in ("name", "pid", "frames", "before", "after")}
    done |= {"image": r["name"], "w": small.width, "h": small.height, "box": box, "url": f"https://dl.ndl.go.jp/pid/{r['pid']}/1/{first}"}
    return done, f"{r['name']}: frames {sorted({n for n, _ in strips})}, {share:.2f}"


def main(name):
    todo = json.loads(Path(name).read_text(encoding="utf-8"))
    need = sorted({(r["pid"], n) for r in todo for n in range(r["frames"][0], r["frames"][1] + 1)})
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda a: lines(*a), need))
    done = []
    for r in todo:
        try:
            d, note = cut(r)
            done.append(d)
            print(note)
        except Exception as e:
            print(f"!! {r['name']}: {type(e).__name__} {e}")
    Path(name).with_suffix(".done.json").write_text(json.dumps(done, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(done), "of", len(todo))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1])
