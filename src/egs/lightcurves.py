"""Light curves of the supernovae and novae, shown between the world map and the excerpts of an event.

``data/lightcurves.json`` is a list of events (``year``, ``when``, ``title``, as in ``data/timeline.csv``), each with
a ``note`` for the caption, ``line`` if a curve is drawn through the points to guide the eye (``break`` is a day at which
it stops and starts again), and its ``points``:

- ``date``: the evening, in the calendar of the time (Julian before 15 October 1582);
- ``mag`` and ``err``, or neither when the record only says that the star was seen; ``limit`` is ``fainter`` when the
  star was looked for and not seen, down to ``mag``;
- ``est``: true when the magnitude is an estimate from the words of a record or from the days that the star was seen;
- ``until``: the star was seen from ``date`` to this day; ``range``: the sighting falls somewhere from ``date`` to this day;
- ``who``; ``culture``, which gives the color; ``source``, which may be left out when there is no magnitude and the
  event's own sources hold the record; ``label``, to replace the date shown; ``about``, when the date is not exact;
- ``at``: the marker of the observer on the world map, as in ``data/excerpts/README.md``. A point without it lights
  up neither map nor excerpt.

Left out on purpose: Hartwig's curve of 1885, which is about 1.9 magnitudes too faint in the Open Supernova
Catalog, Tycho's colors turned into B magnitudes, and
Schaefer's limit of -6 for August 1006, which says nothing.
"""
from __future__ import annotations

import json
import math

from . import DATA
from .excerpts import marker
from .places import places

NEED = {"date", "who", "culture"}
MAY = {"mag", "err", "limit", "until", "range", "source", "label", "about", "at", "est"}
LONG = 1500  # days; a longer curve is drawn on an even scale and marked by years, here and in drawCurve
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def day(y: int, m: int, d: int) -> int:
    """Julian day number at noon; Julian calendar before 15 October 1582."""
    a = (14 - m) // 12
    yy, mm = y + 4800 - a, m + 12 * a - 3
    n = d + (153 * mm + 2) // 5 + 365 * yy + yy // 4
    return n - yy // 100 + yy // 400 - 32045 if (y, m, d) >= (1582, 10, 15) else n - 32083


def parts(date: str) -> tuple[int, int, int]:
    y, m, d = map(int, date.split("-"))
    return y, m, d


def said(date: str) -> str:
    y, m, d = parts(date)
    return f"{d} {MONTHS[m - 1]} {y}"


def rows() -> list[dict]:
    return json.loads((DATA / "lightcurves.json").read_text(encoding="utf-8"))


def check(p: dict) -> str:
    """What is wrong with a point, or nothing."""
    if NEED - set(p) or set(p) - NEED - MAY:
        return f"lacks {sorted(NEED - set(p))} or has unknown fields {sorted(set(p) - NEED - MAY)}"
    if "mag" in p and not p.get("source"):
        return "needs a source for its magnitude"
    if p.get("limit", "fainter") != "fainter" or ("limit" in p and "mag" not in p):
        return "has a limit without a magnitude, or of an unknown kind"
    if "est" in p and ("mag" not in p or "limit" in p):
        return "is an estimate without a magnitude, or of a limit"
    if "mag" in p and ("until" in p or "range" in p) or "until" in p and "range" in p:
        return "has more than one of mag, until and range"
    if day(*parts(p.get("until") or p.get("range") or p["date"])) < day(*parts(p["date"])):
        return "ends before it begins"
    return ""


def guide(pts: list[tuple[float, float]], stop: float) -> list[list[list[float]]]:
    """A smooth line through (day, magnitude) as pieces of [day, magnitude], broken at the day `stop`.

    Fewer than five points on one side of the break get no line.
    """
    pts = sorted(pts)
    return [smooth(part) for part in ([p for p in pts if p[0] < stop], [p for p in pts if p[0] >= stop]) if len(part) > 4]


def smooth(pts: list[tuple[float, float]]) -> list[list[float]]:
    """Local straight-line fits over the square root of time, as the page draws it, with outliers weighed down."""
    pts = [(math.sqrt(d), m) for d, m in pts]
    first, full, k = pts[0][0], pts[-1][0] - pts[0][0], max(6, len(pts) // 5)
    trust = [1.0] * len(pts)

    def fit(u: float) -> float:
        h = max(sorted(abs(x - u) for x, _ in pts)[min(k, len(pts) - 1)] * 1.1, full * .04)
        w = [t * (1 - min(1, abs(x - u) / h) ** 3) ** 3 for (x, _), t in zip(pts, trust)]
        s = sum(w)
        mx, my = sum(a * x for a, (x, _) in zip(w, pts)) / s, sum(a * y for a, (_, y) in zip(w, pts)) / s
        xx = sum(a * (x - mx) ** 2 for a, (x, _) in zip(w, pts))
        return my + (u - mx) * (sum(a * (x - mx) * (y - my) for a, (x, y) in zip(w, pts)) / xx if xx > 1e-9 else 0)

    for _ in range(3):
        off = [abs(y - fit(x)) for x, y in pts]
        mid = max(sorted(off)[len(off) // 2], .05)
        trust = [max(.01, 1 - min(1, o / (6 * mid)) ** 2) ** 2 for o in off]
    return [[round((first + full * j / 40) ** 2, 1), round(fit(first + full * j / 40), 2)] for j in range(41)]


def build(events: list[dict], cite, region) -> int:
    """Give each event its light curve, after the excerpts have added their markers. Returns the number of points."""
    known, table, total = {(e["year"], e["when"], e["title"]): e for e in events if not e.get("computed")}, places(), 0
    for r in rows():
        e, name = known[r["year"], r["when"], r["title"]], f"lightcurves.json, {r['year']} {r['title']}"
        first = min(day(*parts(p["date"])) for p in r["points"])
        whos, sources, out = {}, {}, []
        for p in sorted(r["points"], key=lambda p: (p["date"], p["who"])):
            assert not (why := check(p)), f"{name}: {p}: {why}"
            assert p["culture"] in e["cultures"], f"{name}: the event does not have the culture {p['culture']}"
            spot = marker(e, {"at": p["at"]}, table) if p.get("at") else 0
            assert not isinstance(spot, str), f"{name}: {p}: {spot}"
            end = p.get("until") or p.get("range")
            label = p.get("label") or ("about " if p.get("about") else "") + said(p["date"]) + (f" to {said(end)}" if end else "")
            src = sources.setdefault(p["source"], len(sources)) if p.get("source") else -1
            out.append([day(*parts(p["date"])) - first, day(*parts(end)) - first if end else 0, 1 if "until" in p else 2 if end else 0,
                        p.get("mag"), p.get("err", 0), 1 if "limit" in p else 2 if p.get("est") else 0, whos.setdefault(p["who"], len(whos)), src, spot,
                        region(p["culture"]), label])
        last = max(max(p[0], p[1]) for p in out)
        # A nova followed for years: most points fall in the first weeks, which then get more of the width.
        steep = last > LONG and 20 * sorted(p[0] for p in out)[len(out) // 2] < last
        y, m, _ = parts(min(p["date"] for p in r["points"]))
        ticks = []
        while (d := day(y, m, 1) - first) <= last:
            if d >= 0 and (last <= LONG or m == 1 or steep and d < 200):
                ticks.append([d, m - 1, y])
            y, m = (y, m + 1) if m < 12 else (y + 1, 1)
        if not ticks:  # all within one month: name it at the first point
            y, m, _ = parts(min(p["date"] for p in r["points"]))
            ticks = [[0, m - 1, y]]
        e["lc"] = {"note": r["note"], "who": list(whos), "src": [[[c["text"], c["url"]] for c in cite(s)] for s in sources],
                   "ticks": ticks, "pts": out}
        if steep:
            e["lc"]["steep"] = 1
        if r.get("line"):
            e["lc"]["line"] = guide([(p[0], p[3]) for p in out if p[3] is not None and p[5] != 1],
                                    day(*parts(r["break"])) - first if r.get("break") else -1)
        total += len(out)
    return total
