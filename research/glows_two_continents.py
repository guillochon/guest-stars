"""Do glows of East Asia and of Europe or the Near East fall on the same nights more often than chance?

A great magnetic storm lights the sky over both ends of Eurasia, so a pair of independent records of one night is good evidence
for an aurora. For rows of type sky dated to the day, 300-1770, count the western nights with an East Asian glow within a window,
and compare with the count after shifting the western dates by whole years, which keeps the season and roughly the activity level.
Rows that name cultures of both sides are already joined and count as a pair. Run from the repository root:
python research/glows_two_continents.py
"""
import csv
import re
from pathlib import Path

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
EAST = {"China", "Korea", "Japan", "Vietnam"}
FIRST, LAST = 300, 1770
GLOW = re.compile(r"red|vapor|aurora|fire|fiery|flame|light|battle|beam|spear|lance|chasma|glow", re.I)


def julian_day(year, month, day):
    a = (14 - month) // 12
    y, m = year + 4800 - a, month + 12 * a - 3
    n = day + (153 * m + 2) // 5 + 365 * y + y // 4
    return n - 32083 if (year, month, day) < (1582, 10, 15) else n - y // 100 + y // 400 - 32045


def day(row):
    m = re.match(r"([A-Z][a-z]{2}) (\d+)", row["when"])
    if m and m[1] in MONTHS:
        return julian_day(int(row["year"]), MONTHS.index(m[1]) + 1, int(m[2]))


east, west = {}, {}
for r in csv.DictReader(Path("data/timeline.csv").open(encoding="utf-8")):
    if r["type"] != "sky" or not FIRST <= int(r["year"]) <= LAST or not GLOW.search(r["title"] + r["detail"]):
        continue
    d = day(r)
    if d is None:
        continue
    names = set(r["cultures"].split("|"))
    if names & EAST:
        east.setdefault(d, []).append(r)
    if names - EAST:
        west.setdefault(d, []).append(r)

print(f"{len(west)} western and {len(east)} East Asian nights with a dated glow, {FIRST}-{LAST}")


def hits(shift, window):
    return sum(any(d + shift + k in east for k in range(-window, window + 1)) for d in west)


for window in (0, 1, 2, 3, 7):
    seen = hits(0, window)
    null = [hits(round(k * 365.2425), window) for k in range(-40, 41) if k]
    print(f"within {window} days: {seen}; shifted 1-40 years: mean {sum(null) / len(null):.1f}, range {min(null)}-{max(null)}, "
          f"as many or more in {sum(n >= seen for n in null)} of {len(null)}")
for d in sorted(west):
    for k in range(-2, 3):
        for e in east.get(d + k, []):
            for w in west[d]:
                same = "joined" if e is w else f"{k:+d} d"
                print(f"{w['year']} {w['when']:9} {same:7} {w['cultures']}: {w['title']} | {e['when']} {e['cultures']}: {e['title']}")
