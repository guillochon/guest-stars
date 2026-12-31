"""Finding 281: does the Taejong sillok enter the sky notes of the 12th month of 1404-05 again under 1405-06?

1. Pairs of Korean glows on the same day of the month in successive reign years, against chance.
2. The sky notes of both months, read in the online Sillok on 2026-12-31, side by side.
3. The planets on the days that name them.

Run: uv run --no-project --with pyswisseph python research/sillok_repeats.py
"""
import collections, csv, json, random, re, sys
from pathlib import Path

import swisseph as swe

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
ID = re.compile(r"(k[a-z]a)_1(\d\d)(\d\d)(\d)(\d\d)_\d+")

# 1. One glow per day of the annals, from the ids in the sources and the excerpts
sky = {(int(r["year"]), r["when"], r["title"]): r["source"] for r in csv.DictReader(open(ROOT / "data/timeline.csv", encoding="utf-8")) if r["type"] == "sky"}
days = {(m[1], *map(int, m.groups()[1:])) for s in sky.values() for m in ID.finditer(s)}
for f in (ROOT / "data/excerpts").glob("*.json"):
    for e in json.loads(f.read_text(encoding="utf-8")):
        if (e["year"], e["when"], e["title"]) in sky and (m := ID.search(e.get("url", ""))):
            days.add((m[1], *map(int, m.groups()[1:])))


def pairs(d, o=0):
    d = set(d)
    return sum((r, y + 1, m, l, n + o) in d for r, y, m, l, n in d)


def chance(d, runs=1000):
    """Give each glow the day of the month of another glow of its reign: this keeps the season and the dark Moon."""
    by = collections.defaultdict(list)
    for x in d:
        by[x[0]].append(x[4])
    n = [pairs((x[0], x[1], x[2], x[3], random.choice(by[x[0]])) for x in d) for _ in range(runs)]
    return sum(n) / runs, sum(v >= pairs(d) for v in n) / runs


random.seed(1)
for name, d in (("Taejong", {x for x in days if x[0] == "kca"}), ("all other reigns", {x for x in days if x[0] != "kca"})):
    mean, p = chance(d)
    print(f"{name}: {len(d)} days with a glow; same day a year later {pairs(d)}, by chance {mean:.1f} (as many in {p:.3f} of runs);",
          "moved by -3..3 days:", [pairs(d, o) for o in range(-3, 4)])

# 2. Day of the month: notes of Taejong 4/12 and 5/12
A = {2: "halo with mock suns; Venus by day", 6: "mock sun; red vapor SW", 10: "mock sun; red vapor S", 11: "Venus by day", 12: "mock sun", 21: "red vapor ENE-E",
     22: "red vapor SE and NW", 23: "the same", 24: "red vapor E", 26: "red vapor NE"}
B = {2: "halo with mock suns; rain", 6: "red vapor SW", 7: "halo with mock suns", 10: "mock sun; rain", 11: "Venus by day; white vapor S", 12: "mock sun", 17: "rain",
     18: "Moon entered Taiwei", 21: "red vapor ENE-E", 24: "red vapor SE; Venus and Saturn met", 26: "red vapor NE"}
for n in sorted(A | B):
    print(f"{n:3} | {A.get(n, '-'):36} | {B.get(n, '-')}")

# 3. Venus at noon in Seoul on the days of "Venus by day"; Venus and Saturn on the evening of 5/12/24
F = swe.FLG_MOSEPH


def pos(j, b):
    return swe.calc_ut(j, b, F)[0][:2]


for y, m, d in ((1405, 1, 2), (1405, 1, 11), (1406, 1, 1)):
    p = swe.pheno_ut(swe.julday(y, m, d, 3.5, swe.JUL_CAL), swe.VENUS, F)
    print(f"Venus by day {y}-{m}-{d}: {p[2]:.0f} degrees from the Sun, magnitude {p[4]:.1f}")
for y, m, d in ((1405, 1, 24), (1406, 1, 14)):
    j = swe.julday(y, m, d, 10, swe.JUL_CAL)
    a, b = pos(j, swe.VENUS), pos(j, swe.SATURN)
    print(f"Venus to Saturn {y}-{m}-{d}: {swe.difdeg2n(a[0], b[0]):+.1f} in longitude, {a[1] - b[1]:+.1f} in latitude")
