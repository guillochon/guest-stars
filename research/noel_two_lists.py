"""Does anything in Noel's southern star map (1710) date it, and with it the extra star beside Theta Doradus?

Noel published two lists. The first is in Gouye, Observations physiques et mathematiques (Paris 1692), pp. 101-111, observed at Rachol
and Macau: https://archive.org/details/ita-bnc-mag-00001653-001 . The second is in Noel, Observationes (Prague 1710), pp. 44-56, observed
at Rachol, Macau and Bahia: https://books.google.com/books?id=35-M_9XlKcIC . The map was drawn from the second.
noel_lists.csv holds both, read by eye from the page pictures, the second with the corrections of its p. 133 ("5.5" is "5 or 6").
noel_hipparcos.csv: Hipparcos stars to V 6.6 south of -24 degrees (VizieR I/239).
Noel gives his own dates for Goa and Bahia on pp. 34-35.
"""
import csv
import math
from pathlib import Path
from statistics import median

from lmc_1700 import precess

HERE = Path(__file__).parent
CARINA = {"Eta Car": (161.265, -59.684), "w Car": (160.884, -60.567), "u Car": (163.374, -58.853), "Theta Car": (160.739, -64.394)}
MARKED = (80 + 41 / 60, -(67 + 39 / 60))
# place, latitude, day (Gregorian)
PLACES = [("Goa", 15.55, (1707, 1, 30)), ("Goa", 15.55, (1707, 2, 7)), ("Bahia", -12.91, (1708, 6, 23)), ("Bahia", -12.91, (1708, 7, 20))]


def sep(a, b, c, d):
    a, b, c, d = map(math.radians, (a, b, c, d))
    return math.degrees(2 * math.asin(min(1, math.sqrt(math.sin((b - d) / 2) ** 2 + math.cos(b) * math.cos(d) * math.sin((a - c) / 2) ** 2))))


def lists():
    out = {"1692": [], "1710": []}
    for r in csv.DictReader(open(HERE / "noel_lists.csv")):
        out[r["list"]].append((int(r["ra_deg"]) + int(r["ra_min"]) / 60, -int(r["dec_south_deg"]) - int(r["dec_min"]) / 60, float(r["magnitude"])))
    return out["1692"], out["1710"]


def sun(year, month, day):
    """Right ascension and declination of the Sun, good to about a tenth of a degree."""
    n = 367 * year - 7 * (year + (month + 9) // 12) // 4 - 3 * ((year + (month - 9) // 7) // 100 + 1) // 4 + 275 * month // 9 + day - 730516
    g = math.radians(357.53 + .9856003 * n)
    lam, eps = math.radians(280.46 + .9856474 * n + 1.915 * math.sin(g) + .02 * math.sin(2 * g)), math.radians(23.48)
    return math.degrees(math.atan2(math.cos(eps) * math.sin(lam), math.cos(lam))) % 360, math.degrees(math.asin(math.sin(eps) * math.sin(lam)))


if __name__ == "__main__":
    first, second = lists()
    stars = [(float(r["vmag"]), *precess(float(r["ra2000"]), float(r["dec2000"]), 1687)) for r in csv.DictReader(open(HERE / "noel_hipparcos.csv"))]
    new = [s for s in second if min(sep(*s[:2], *f[:2]) for f in first) > .6]
    print(f"{len(first)} stars in 1692, {len(second)} in 1710; {len(new)} of them have no star of 1692 within 0.6 degrees")
    print("south of -66.5:", sum(s[1] < -66.5 for s in first), "in 1692,", sum(s[1] < -66.5 for s in second), "in 1710")
    print("nearest star of 1692 to the marked star: %.1f degrees" % min(sep(*MARKED, *f[:2]) for f in first))

    print("\nHow far each entry is from the nearest real star that is not much fainter (V up to 1.6 below the listed magnitude)")
    for name, group in (("in both lists", [s for s in second if s not in new]), ("only in 1710", new), ("south of -66.5", [s for s in second if s[1] < -66.5])):
        d = [min(sep(a, b, x, y) for v, x, y in stars if v <= m + 1.6) for a, b, m in group]
        print(f"  {name}: {len(d)} entries, middle value {median(d):.2f}, more than 1.2 degrees off: {sum(x > 1.2 for x in d)}")

    print("\nEta Carinae and its neighbors in 1687")
    for n, p in CARINA.items():
        print("  %s %.2f %.2f" % (n, *precess(*p, 1687)))
    for year, group in (("1692", first), ("1710", second)):
        print("  ", year, [(round(a, 2), round(b, 2), m) for a, b, m in group if 155.5 < a < 161 and -63 < b < -57])

    print("\nThe Large Cloud's marked star on the meridian")
    for place, lat, day in PLACES:
        ra, de = sun(*day)
        hour = (12 + (MARKED[0] - ra) / 15) % 24
        h = math.radians(15 * (hour - 12))
        alt = math.degrees(math.asin(math.sin(math.radians(lat)) * math.sin(math.radians(de)) + math.cos(math.radians(lat)) * math.cos(math.radians(de)) * math.cos(h)))
        print(f"  {place} {day}: {hour:.1f} h local time, altitude {90 - abs(lat - MARKED[1]):.0f}, Sun at {alt:.0f}")
        # stars that cross the meridian with the Sun 12 degrees or more below the horizon
        x = (math.sin(math.radians(-12)) - math.sin(math.radians(lat)) * math.sin(math.radians(de))) / (math.cos(math.radians(lat)) * math.cos(math.radians(de)))
        dark = math.degrees(math.acos(x))
        far = [s for s in new if s[1] < -66.5]
        print(f"     dark for {sum(abs((s[0] - ra + 180) % 360 - 180) > dark for s in far)} of the {len(far)} new stars south of -66.5")
