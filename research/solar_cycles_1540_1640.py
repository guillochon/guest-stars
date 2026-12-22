"""Do our glows and naked-eye sunspots of 1540-1640 follow the solar cycles that Petrovay et al. found from aurorae?

Petrovay et al. (2026, Scientific Reports, arXiv 2609.14143, Table 1) give the years of the minima. Large magnetic storms fall
mostly between phases 0.18 and 0.79 of the cycle (Owens et al. 2021). For each set of records we count the share of its years in
that active part, and compare it with the share after sliding all the years together, wrapping at the ends.
Run from the repository root: python research/solar_cycles_1540_1640.py
"""
import csv
import re

MINIMA = [1540, 1550, 1559, 1566, 1577, 1587, 1597, 1609, 1619, 1627, 1640]
GLOW = re.compile(r"red|fire|fiery|aurora|vapor|light|battle|beam")


def active(year):
    for start, end in zip(MINIMA, MINIMA[1:]):
        if start <= year < end:
            return 0.18 <= (year - start) / (end - start) < 0.79
    return False


def share(years):
    return sum(map(active, years)) / len(years)


def test(name, rows, first, last=1640):
    years = sorted({int(r["year"]) for r in rows if first <= int(r["year"]) < last})
    span = last - first
    slid = [share([first + (y - first + d) % span for y in years]) for d in range(1, span)]
    found = share(years)
    print(f"{first}-{last} {name}: {len(years)} years, {found:.2f} active, {share(range(first, last)):.2f} by chance, "
          f"{sum(s >= found for s in slid)} of {len(slid)} slides do as well")


with open("data/timeline.csv", encoding="utf-8") as f:
    records = list(csv.DictReader(f))
glows = [r for r in records if r["type"] == "sky" and GLOW.search((r["title"] + r["detail"]).lower())]
for first in (1540, 1559):
    test("sunspots", [r for r in records if r["type"] == "sunspot"], first)
    for name, places in (("Europe", "Europe|England"), ("China", "China"), ("Korea", "Korea")):
        test("glows, " + name, [r for r in glows if re.search(places, r["cultures"])], first)
