"""Do medieval sunspots and aurorae fall near the solar maxima that tree rings give?

Usoskin et al. (2021, A&A 649, A141, Table 1) date each 11-year cycle from 971 on by yearly carbon-14 in tree rings. The
table below holds their cycles 1-43: year of minimum, year of maximum, mean sunspot number and quality (0-5; 0 marks the
grand minima and distorted cycles). For the sunspots and sky glows of the register we take the distance in years to
the nearest maximum, and compare its mean with the mean after sliding all the records together by 3 to 60 years. We
count each year with a record once, because records of one year are not independent.
Run from the repository root: python research/solar_cycles_medieval.py
"""
import csv
import re
from pathlib import Path

import numpy as np

CYCLES = """976 981 88 4;988 992 77 3;997 1002 82 5;1008 1013 33 5;1020 1026 10 5;1030 1035 3 3;1040 1045 5 1;1048 1053 33 2;
1057 1063 12 2;1065 1070 35 4;1074 1080 62 0;1083 1087 55 0;1093 1099 64 0;1109 1119 54 1;1125 1137 115 1;1142 1148 46 5;
1153 1158 14 5;1163 1169 49 4;1176 1184 49 3;1188 1193 106 4;1199 1205 54 5;1210 1214 28 3;1219 1225 10 2;1232 1237 68 4;
1241 1246 58 4;1251 1256 46 3;1262 1271 24 1;1275 1279 20 2;1287 1291 17 3;1297 1301 -5 0;1307 1313 7 0;1318 1320 -7 0;
1326 1334 7 0;1340 1344 16 0;1351 1357 108 3;1363 1369 114 3;1375 1381 35 4;1386 1391 -4 2;1395 1400 8 2;1405 1418 7 0;
1422 1435 -3 0;1432 1436 -5 0;1442 1453 -9 0"""
CYCLES = [tuple(map(int, c.split())) for c in CYCLES.replace("\n", "").split(";")]
MAXIMA = np.array([c[1] for c in CYCLES])
MINIMA = np.array([c[0] for c in CYCLES])
FIRST, LAST = 976, 1441


def off(years):
    return np.abs(np.subtract.outer(np.asarray(years), MAXIMA)).min(axis=1)


def number(years):
    """Mean sunspot number of the cycle that each year falls in."""
    return np.array([CYCLES[np.searchsorted(MINIMA, y, side="right") - 1][2] for y in years])


rows = [r for r in csv.DictReader(Path("data/timeline.csv").open(encoding="utf-8")) if FIRST <= int(r["year"]) <= LAST]
red = re.compile(r"\bred|fire|fiery|blood|flam|aurora", re.I)
glow = [r for r in rows if r["type"] == "sky" and red.search(r["title"] + " " + r["detail"])]
asia, west = {"China", "Korea", "Japan"}, {"Europe", "England", "Rus", "Bohemia", "Ireland", "Syria", "Francia"}
GROUPS = {
    "sunspots": [r for r in rows if r["type"] == "sunspot"],
    "red glows, East Asia": [r for r in glow if asia & set(r["cultures"].split("|"))],
    "red glows, Europe and Syria": [r for r in glow if west & set(r["cultures"].split("|"))]}
span = np.arange(FIRST, LAST + 1)
print(f"any year {FIRST}-{LAST}: {off(span).mean():.2f} years from a maximum, cycle sunspot number {number(span).mean():.0f}")
for name, group in GROUPS.items():
    years = np.array(sorted({int(r["year"]) for r in group}))
    got, level = off(years).mean(), number(years).mean()
    slides = [s for s in range(-60, 61) if abs(s) >= 3]
    wrap = [FIRST + (years - FIRST + s) % (LAST - FIRST + 1) for s in slides]
    null, null_level = np.array([off(w).mean() for w in wrap]), np.array([number(w).mean() for w in wrap])
    print(f"{name}: {len(years)} years\n"
          f"  distance to the nearest maximum {got:.2f} years; slid {null.mean():.2f} +- {null.std():.2f}; "
          f"as close or closer in {np.sum(null <= got)} of {len(null)} slides\n"
          f"  sunspot number of the cycle {level:.0f}; slid {null_level.mean():.0f} +- {null_level.std():.0f}; "
          f"as high or higher in {np.sum(null_level >= level)} of {len(null)} slides")
    if name == "sunspots":
        print("  year (distance):", ", ".join(f"{y} ({d})" for y, d in zip(years, off(years))))
