"""The aurora nights of Tycho Brahe's weather diary, Hven 1582-1597.

1. Nights per year and month against la Cour's table of 1876 (p. LXXII, new calendar), a check on the dates in the register.
2. Do the nights return after 27 days, as aurorae from long-lived solar wind streams do when the Sun turns? Pairs of nights by lag, against
   the same count after moving each season's nights by a random number of days.
3. Moon phase of the nights, since a bright Moon hides faint aurorae.
Run from the repository root: python research/hven_aurorae.py
"""
import collections
import csv
import random
import re
from datetime import date, timedelta
from pathlib import Path

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
TABLE = {1582: 2, 1583: 18, 1584: 16, 1585: 3, 1586: 4.5, 1587: 3, 1588: 5, 1589: 4.5, 1590: 15.5, 1591: 4, 1594: 1, 1597: 1}

nights = set()
for r in csv.DictReader(Path("data/timeline.csv").open(encoding="utf-8")):
    if "Meteorologisk dagbog" not in r["source"] or "Hven" not in r["title"] + r["detail"] or "Württemberg" in r["title"]:
        if r["title"] != "Tycho Brahe watches aurorae cross the whole sky":
            continue
    m = re.fullmatch(r"([A-Z][a-z]{2}) (\d+)(?:-(\d+))?", r["when"])
    first = date(int(r["year"]), MONTHS.index(m[1]) + 1, int(m[2]))
    nights |= {first + timedelta(k) for k in range(int(m[3] or m[2]) - int(m[2]) + 1)}
nights.add(date(1590, 12, 20))  # in the register under the observing log of 1666
nights = sorted(nights)
print(len(nights), "nights; per year, here and in la Cour's table (doubtful nights count one half there):")
print("  ".join(f"{y}: {n}/{TABLE.get(y, 0)}" for y, n in sorted(collections.Counter(d.year for d in nights).items())))


def lags(ns):
    return collections.Counter((b - a).days for i, a in enumerate(ns) for b in ns[i + 1:] if (b - a).days <= 60)


real = lags(nights)
print("pairs of nights by lag in days:", " ".join(f"{k}:{real[k]}" for k in range(1, 41)))
runs = []  # nights at most 3 days apart move together, so that storms of several nights stay whole
for d in nights:
    runs[-1].append(d) if runs and (d - runs[-1][-1]).days <= 3 else runs.append([d])
random.seed(1)
for low, high in ((25, 29), (26, 28), (52, 56)):
    seen = sum(real[k] for k in range(low, high + 1))
    null = []
    for _ in range(2000):
        moved = sorted({d + timedelta(s) for run in runs for s in [random.randint(-15, 15)] for d in run})
        c = lags(moved)
        null.append(sum(c[k] for k in range(low, high + 1)))
    print(f"lag {low}-{high} days: {seen} pairs; runs moved by up to 15 days: mean {sum(null) / len(null):.1f}, "
          f"as many or more in {sum(n >= seen for n in null) / len(null):.1%}")

NEW_MOON = 2451550.1  # 2000 Jan 6
age = [((d.toordinal() + 1721424.5 + 0.4 - NEW_MOON) % 29.530588) for d in nights]
print("Moon's age in days, by quarter from new Moon:", [sum(q * 7.38 <= a < (q + 1) * 7.383 for a in age) for q in range(4)])
