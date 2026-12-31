"""Finding 282: does the weekday that a description names fit the date of its event?

Looks at every event with an exact day whose description names one weekday, and prints those that do not fit. Dates before
15 October 1582 are Julian; after it either calendar may fit. A mismatch is not yet an error: a "night of Friday" in Arabic,
Syriac or Old English is the night before Friday, and the weekday may belong to another date in the description.

Run: python research/weekdays.py
"""
import csv, re, sys
from pathlib import Path

DAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
MONTHS = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}


def weekday(y, m, d, gregorian=None):
    if gregorian is None:
        gregorian = (y, m, d) >= (1582, 10, 15)
    a = (14 - m) // 12
    y, m = y + 4800 - a, m + 12 * a - 3
    n = d + (153 * m + 2) // 5 + 365 * y + y // 4
    return DAYS[(n - y // 100 + y // 400 - 32045 if gregorian else n - 32083) % 7]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    fit = 0
    for r in csv.DictReader(open(Path(__file__).resolve().parents[1] / "data/timeline.csv", encoding="utf-8")):
        when, named = re.fullmatch(r"([A-Z][a-z]{2}) (\d+)", r["when"]), set(re.findall("|".join(DAYS), r["detail"]))
        if not when or len(named) != 1:
            continue
        day, date = named.pop(), (int(r["year"]), MONTHS[when[1]], int(when[2]))
        if day == weekday(*date) or date[0] > 1582 and day == weekday(*date, False):
            fit += 1
        else:
            print(f"{r['year']} {r['when']} is a {weekday(*date)}, the text names {day}: {r['title']}")
    print(fit, "others fit")
