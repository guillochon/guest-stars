"""Are the "vapors like fire" of the Joseon annals aurorae or the glow of spring fires?

Three tests on the register: the months against recorded Joseon forest fires (Kim et al. 2019, Forests 10, 29,
Table 3), the directions, and whether the nights coincide with aurorae seen in Europe.
Then four tests on the 2,013 records of Wang et al. (2021), which He et al. (2021) and Yan et al. (2023) use: months by
direction, yearly counts against sunspots, return after 27 days, and which months carry the 8-year period.
They need two files that we do not redistribute, in papers/processed/wang2021-jgr/:
  korean_aurora.csv  "Ancient Korean Aurora.xlsx" saved as CSV, from the zip at https://doi.org/10.6084/m9.figshare.14471154
  sn.csv             yearly sunspot numbers, https://www.sidc.be/SILSO/INFO/snytotcsv.php
Run from the repository root: python research/fire_vapors.py   (needs numpy and scipy)
"""
import collections
import csv
import datetime
import re
from pathlib import Path

import numpy as np
from scipy.stats import fisher_exact, spearmanr

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
FOREST_FIRES = [1, 3, 5, 26, 16, 4, 7, 0, 0, 0, 0, 1]  # Kim et al. 2019, Table 3
COMPASS = ["north", "northeast", "east", "southeast", "south", "southwest", "west", "northwest"]


def day(row):
    m = re.fullmatch(r"(\w{3}) (\d+)(?:-\d+)?", row["when"])
    return (int(row["year"]), MONTHS.index(m[1]) + 1, int(m[2])) if m and m[1] in MONTHS else None


def ordinal(d):
    """Day count; Julian dates are used as written, except that they are moved to the Gregorian calendar."""
    y, m, dd = d
    if d < (1582, 10, 15):
        a = (14 - m) // 12
        yy, mm = y + 4800 - a, m + 12 * a - 3
        return dd + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - 32083 - 1721425
    return datetime.date(y, m, dd).toordinal()


def gregorian_month(d):
    return datetime.date.fromordinal(ordinal(d)).month


rows = [(r, day(r)) for r in csv.DictReader(open("data/timeline.csv", encoding="utf-8"))]
rows = [(r, d) for r, d in rows if d and d[0] > 900]
korea = [(r, d) for r, d in rows if r["cultures"] == "Korea"]
joseon = [(r, d) for r, d in korea if 1392 <= d[0] <= 1770]
fire = [(r, d) for r, d in joseon if r["type"] == "sky" and re.search(r"(?i)(fire|flame)-like|flam(e|ing)", r["title"] + r["detail"])]
goryeo = [(r, d) for r, d in korea if d[0] < 1392 and r["type"] == "sky" and re.search("(?i)red|fire", r["title"])]
meteors = [(r, d) for r, d in joseon if r["type"] == "meteor"]
europe = [(r, d) for r, d in rows if r["type"] == "sky" and "Europe" in r["cultures"]]


def months(s):
    c = collections.Counter(gregorian_month(d) for _, d in s)
    return [c[i] for i in range(1, 13)]


print("Months (Gregorian)".ljust(34), *(m.rjust(4) for m in MONTHS))
table = {"Joseon fire-like vapors": months(fire), "Joseon forest fires (Kim)": FOREST_FIRES, "Joseon meteors": months(meteors),
         "Goryeo red vapors": months(goryeo), "European glows": months(europe)}
for k, v in table.items():
    print(k.ljust(28), str(sum(v)).rjust(5), *(str(x).rjust(4) for x in v))
f = table["Joseon fire-like vapors"]
for k, v in table.items():
    if v is not f:
        spring, autumn = sum(v[1:5]), sum(v[7:11])
        print(f"  {k}: Feb-May {spring}, Aug-Nov {autumn}; rank correlation with the vapors {spearmanr(f, v)[0]:+.2f}; "
              f"spring share against the vapors, Fisher p {fisher_exact([[sum(f[1:5]), sum(f[7:11])], [spring, autumn]])[1]:.1e}")

print("\nDirections named")
for name, s in (("Joseon fire-like vapors", fire), ("Goryeo red vapors", goryeo)):
    c = collections.Counter()
    for r, _ in s:
        t = (r["title"] + " " + r["detail"]).lower().replace("-", "")
        c.update(set(re.findall(r"\b(northeast|northwest|southeast|southwest|north|south|east|west)(?:ern)?\b", t)))
    print(" ", name, {k: c[k] for k in COMPASS}, "north side", c["north"] + c["northeast"] + c["northwest"], "south side",
          c["south"] + c["southeast"] + c["southwest"])

print("\nNights within a day of a European aurora, and the same after moving the dates by 20 to 400 days")
eu = {ordinal(d) for _, d in europe}
for name, s in (("Joseon fire-like vapors", fire), ("Joseon fire-like vapors 1550-1640", [x for x in fire if 1550 <= x[1][0] <= 1640]), ("Goryeo red vapors", goryeo)):
    o = [ordinal(d) for _, d in s]
    hit = lambda k: sum(any(x + k + j in eu for j in (-1, 0, 1)) for x in o)
    bg = [hit(k) for k in [*range(-400, -19, 5), *range(20, 401, 5)]]
    print(f"  {name}: {len(o)} nights, {hit(0)} matches, {np.mean(bg):.1f} by chance, share of shifts that do as well {np.mean(np.array(bg) >= hit(0)):.2f}")


# --- the full catalog of Wang et al. 2021 ---
HERE = Path("papers/processed/wang2021-jgr")
if not (HERE / "korean_aurora.csv").exists():
    raise SystemExit("\nThe catalog of Wang et al. is not here; see the top of this file.")
POINTS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
rng = np.random.default_rng(1)
catalog = []
for r in list(csv.reader(open(HERE / "korean_aurora.csv", encoding="utf-8")))[1:]:
    if not all((x or "").strip().isdigit() for x in r[1:4]):
        continue
    points = set(POINTS) if "all directions" in r[6] else set()
    for m in re.finditer(r"in the ([NSEW, and]+?) directions?", r[6]):
        points |= set(re.findall(r"[NSEW]{1,2}", m[1]))
    catalog.append(((int(r[1]), int(r[2]), int(r[3])), points))
sunspots = {int(float(a)): float(b) for a, b in (x.split(";")[:2] for x in open(HERE / "sn.csv") if x.strip())}


def count_months(s):
    return [sum(d[1] == m for d, _ in s) for m in range(1, 13)]


late = [x for x in catalog if x[0][0] >= 1500]
south = [x for x in late if x[1] & {"S", "SE", "SW"}]
print("\nWang et al. 2021:", len(catalog), "records with a full date")
for name, s in (("before 1392", [x for x in catalog if x[0][0] < 1392]), ("from 1500", late), ("north side only", [x for x in late if x[1] and x[1] <= {"N", "NE", "NW"}]),
                ("south side only", [x for x in late if x[1] and x[1] <= {"S", "SE", "SW"}])):
    c = count_months(s)
    print(f"  {name}: {c}  Feb-May {sum(c[1:5])}, Aug-Nov {sum(c[7:11])}, rank correlation with forest fires {spearmanr(c, FOREST_FIRES)[0]:+.2f}")


def smooth(z):
    return np.convolve(np.pad(np.asarray(z, float), 5, mode="edge"), np.ones(11) / 11, "valid")


print("\nYearly counts against sunspot numbers, both less their 11-year running mean")
for name, s in (("all", late), ("south side, as Yan et al.", south)):
    for a, b in ((1700, 1775), (1700, 1810)):
        y = np.arange(a, b + 1)
        n = collections.Counter(d[0] for d, _ in s)
        v, spots = np.array([n[i] for i in y], float), np.array([sunspots[i] for i in y])
        seen, base, mean = spearmanr(v - smooth(v), spots - smooth(spots))[0], smooth(v), np.maximum(smooth(spots), 1)
        out = []
        for share in (0.25, 0.5, 1.0):
            sims = []
            for _ in range(600):
                k = rng.poisson(base * ((1 - share) + share * spots / mean) * rng.gamma(1.5, 1 / 1.5, len(y)))
                sims.append(spearmanr(k - smooth(k), spots - smooth(spots))[0])
            out.append(f"{share:.0%}: {np.mean(np.array(sims) <= seen):.3f}")
        print(f"  {name}, {a}-{b}: {int(v.sum())} nights, rank correlation {seen:+.2f}; share of simulations as low, if this part were aurorae in step with the spots: {', '.join(out)}")

nights = {ordinal(d) for d, _ in late}
pairs = [sum(x + k in nights for x in nights) for k in range(1, 61)]
print("\nPairs of nights k days apart:", {k: pairs[k - 1] for k in (1, 2, 3, 5, 10, 15, 20, 25, 26, 27, 28, 29, 30, 35, 40, 50, 60)})

print("\nHighest peak at 4-20 years in the counts of 1645-1715 (square roots, straight line removed), against red noise")
y, periods = np.arange(1645, 1716), np.arange(4, 20.1, 0.25)
wave = np.exp(2j * np.pi * y[None, :] / periods[:, None])


def power(v):
    v = v - np.polyval(np.polyfit(y, v, 1), y)
    return np.abs(wave @ v) ** 2 / v.var() / len(y)


for name, s in (("all", late), ("south side, as Yan et al.", south), ("south side, Feb-May", [x for x in south if 2 <= x[0][1] <= 5]), ("south side, other months", [x for x in south if not 2 <= x[0][1] <= 5])):
    n = collections.Counter(d[0] for d, _ in s)
    v = np.sqrt([n[i] for i in y])
    p, flat = power(v), v - np.polyval(np.polyfit(y, v, 1), y)
    lag = np.corrcoef(flat[1:], flat[:-1])[0, 1]
    tops = []
    for _ in range(600):
        e = rng.normal(size=len(y) + 50)
        for i in range(1, len(e)):
            e[i] += lag * e[i - 1]
        tops.append(power(e[50:]).max())
    band = (periods >= 7.5) & (periods <= 9)
    print(f"  {name}: {sum(n[i] for i in y)} nights, highest at {periods[p.argmax()]:.1f} years, power {p.max():.1f}; red noise does as well in {np.mean(np.array(tops) >= p.max()):.0%}; power near 8 years {p[band].max():.1f}")

print("\nWatch of the night, records from 1500 on, on nights without the Moon (lunar days 27-30, 1, 2)")
WATCHES = ["first", "second", "third", "fourth", "fifth"]


def watches(text):
    seen = set()
    for m in re.finditer(r"((?:%s)(?:\W+(?:to |and |the )*(?:%s))*)\s*(?:night )?watch" % (("|".join(WATCHES),) * 2), text.lower()):
        k = [WATCHES.index(w) for w in re.findall("|".join(WATCHES), m[1])]
        seen |= set(range(k[0], k[1] + 1)) if len(k) == 2 and re.search("-|to", m[1]) else set(k)
    return seen


with open("papers/processed/wang2021-jgr/korean_aurora.csv", encoding="utf8") as f:
    timed = [(int(r["Month"]), watches(r["Description"])) for r in csv.DictReader(f)
             if r["Month"].isdigit() and r["Lunar Day"].isdigit() and int(r["Year"]) >= 1500 and (int(r["Lunar Day"]) >= 27 or int(r["Lunar Day"]) <= 2)]
for name, months in (("February-May", (2, 3, 4, 5)), ("June-August", (6, 7, 8)), ("September-January", (9, 10, 11, 12, 1))):
    w = [s for m, s in timed if m in months and s]
    print(f"  {name}: {len(w)} nights;", ", ".join(f"{WATCHES[k]} {np.mean([k in s for s in w]):.0%}" for k in range(5)))
