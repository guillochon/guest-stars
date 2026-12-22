"""Do the aurora-like records of the first millennium BCE fall in years when the Sun was active?

Brehm et al. (2025, Nature Communications 16, 406) give the solar modulation month by month from carbon-14 in tree
rings, 990 to 2 BCE; their Source Data file (sheet "c") is the input. For the records that Stothers (1979), Hayakawa
et al. (2016, 2019) or Yau (1988) take as possible aurorae we measure two things in the year of each record: the
three-year mean minus the fifteen-year mean, which follows the 11-year cycle, and the fifteen-year mean itself, the
slow level. Each mean over the records is compared with the same mean after sliding all of them together by 5 to 60
years. Run from the repository root: python research/solar_cycles_bce.py path/to/41467_2024_55757_MOESM3_ESM.xlsx
"""
import csv
import re
import sys
from pathlib import Path

import numpy as np
import openpyxl

FIRST, LAST = -960, -10

sheet = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)["c"]
rows = [r for r in sheet.iter_rows(min_row=2, values_only=True) if r[0] is not None and r[2] is not None]
bce, phi = np.array([[float(r[0]), float(r[2])] for r in rows]).T
annual = {-y: phi[np.abs(bce - y) <= 0.5].mean() for y in range(2, 991)}


def mean(year, half):
    return np.mean([annual[y] for y in range(year - half, year + half + 1) if y in annual])


cycle = {y: mean(y, 1) - mean(y, 7) for y in annual}
slow = {y: mean(y, 7) for y in annual}

table = [r for r in csv.DictReader(Path("data/timeline.csv").open(encoding="utf-8")) if FIRST <= int(r["year"]) <= LAST]
listed = [r for r in table if re.search(r"Stothers 1979|Hayakawa et al\. 20(16|19)|Yau 1988, App\. V", r["source"])
          and r["type"] in ("sky", "uncertain")]
rain = re.compile(r"\b(milk|blood|oil)\b", re.I)
GROUPS = {"all": listed, "fires and lights": [r for r in listed if not rain.search(r["title"])],
          "rains of milk, oil or blood": [r for r in listed if rain.search(r["title"])]}
if __name__ == "__main__":
    print("solar modulation, MeV: whole series", round(np.mean(list(annual.values()))),
          "| 833-705 BCE", round(np.mean([annual[y] for y in range(-833, -704)])),
          "| 413-325 BCE", round(np.mean([annual[y] for y in range(-413, -324)])))
    for name, group in GROUPS.items():
        years = sorted({int(r["year"]) for r in group})
        print(f"\n{name}: {len(years)} years")
        for what, series in (("11-year cycle", cycle), ("slow level", slow)):
            for lag in ((0, 1, 2, -1, -2) if what == "11-year cycle" else (0,)):
                got = np.mean([series[y + lag] for y in years])
                null = np.array([np.mean([series[y + lag + s] for y in years if y + lag + s in series])
                                 for s in range(-60, 61) if abs(s) >= 5])
                print(f"  {what}, {lag:+d} yr: {got:6.1f} MeV; slid {null.mean():6.1f} +- {null.std():4.1f}; "
                      f"higher in {np.mean(null >= got):.0%} of slides")
    print("\nrecord by record (cycle, slow level):")
    for r in listed:
        y = int(r["year"])
        print(f"  {-y:4} BCE {cycle[y]:+5.0f} {slow[y]:5.0f}  {r['title']}")
