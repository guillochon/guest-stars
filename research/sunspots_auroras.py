"""Do the red glows in the register crowd around the sunspots that people saw by eye?

For each East Asian or Western sunspot dated to the day before 1610, count the East Asian and European sky glows dated
to the day within a window around it, and compare with the same count after shifting every sunspot by a whole number of
years, which keeps the season and roughly the century. A spot group that lasts reappears every 27 days or so, hence the
wider windows. Run from the repository root: python research/sunspots_auroras.py
"""
import csv
import re
from pathlib import Path

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
FIRST, LAST = 300, 1609


def day(row):
    """A running day number from the first date in the row, or None when no day is given."""
    m = re.match(r"([A-Z][a-z]{2}) (\d+)", row["when"])
    if not m or m[1] not in MONTHS:
        return None
    return int(row["year"]) * 365.25 + MONTHS.index(m[1]) * 30.44 + int(m[2])


rows = [r for r in csv.DictReader(Path("data/timeline.csv").open(encoding="utf-8")) if FIRST <= int(r["year"]) <= LAST]
spots = sorted(d for r in rows if r["type"] == "sunspot" and (d := day(r)))
glow = re.compile(r"red|vapor|aurora|fire|light", re.I)
glows = sorted(d for r in rows if r["type"] == "sky" and glow.search(r["title"] + r["detail"]) and (d := day(r)))


def hits(shift, window):
    return sum(any(abs(g - s - shift) <= window for g in glows) for s in spots)


print(f"{len(spots)} dated sunspots and {len(glows)} dated glows, {FIRST}-{LAST}")
for window in (3, 7, 15, 30, 60):
    seen = hits(0, window)
    for name, years in (("shifted 1-3 years", (-3, -2, -1, 1, 2, 3)), ("shifted 10-40 years", [k for k in range(-40, 41) if abs(k) >= 10])):
        null = [hits(k * 365.25, window) for k in years]
        print(f"within {window:2} days: {seen:3} of {len(spots)}; {name}: mean {sum(null) / len(null):5.1f}, "
              f"range {min(null)}-{max(null)}, as many or more in {sum(n >= seen for n in null)} of {len(null)}")
