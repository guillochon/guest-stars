"""Was the Tarim fire of AH 1116 the fall that made the Wabar craters? Checks the date and what Tarim could have seen (FINDINGS no. 102).

Needs: pip install pyswisseph.   Run: python research/tarim_fire.py   (about a second)
Gregorian dates; hours are local mean time. Crescent test: Yallop (1997), NAO Technical Note 69.
"""
import math

import swisseph as swe

TARIM, WABAR = (49.0, 16.05, 600), (50.47, 21.50, 0)
DAYS = "Mon Tue Wed Thu Fri Sat Sun".split()
R = 6371.0


def weekday(y, m, d):
    return DAYS[swe.day_of_week(swe.julday(y, m, d))]


def crescent(y, m, d):
    """How easily the new crescent could be seen at Tarim after sunset: Yallop's q."""
    swe.set_topo(*TARIM)
    noon = swe.julday(y, m, d, 12 - TARIM[0] / 15)
    sunset, moonset = (swe.rise_trans(noon, b, swe.CALC_SET, TARIM, 0, 10, 4)[1][0] for b in (0, 1))
    best = sunset + 4 / 9 * (moonset - sunset)
    sun, moon = (swe.calc_ut(best, b, 4)[0] for b in (0, 1))
    arcv = swe.azalt(best, 0, TARIM, 0, 10, moon[:3])[1] - swe.azalt(best, 0, TARIM, 0, 10, sun[:3])[1]
    gap = math.acos(math.cos(math.radians(moon[1])) * math.cos(math.radians(moon[0] - sun[0])))
    parallax = math.degrees(math.asin(6378.14 / (moon[2] * 149597870.7))) * 60
    width = 0.27245 * parallax * (1 - math.cos(gap))
    q = (arcv - (11.8371 - 6.3226 * width + 0.7319 * width ** 2 - 0.1018 * width ** 3)) / 10
    word = "easy" if q > 0.216 else "only in perfect air" if q > -0.014 else "perhaps, with luck" if q > -0.16 else "not by eye"
    return f"Moon sets {(moonset - sunset) * 1440:.0f} min after the Sun, q = {q:.2f}: {word}"


def distance_bearing(a, b):
    (lo1, la1), (lo2, la2) = ((math.radians(p[0]), math.radians(p[1])) for p in (a, b))
    c = math.acos(math.sin(la1) * math.sin(la2) + math.cos(la1) * math.cos(la2) * math.cos(lo2 - lo1))
    az = math.atan2(math.sin(lo2 - lo1) * math.cos(la2), math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(lo2 - lo1))
    return R * c, math.degrees(az) % 360


def back(p, bearing, d):
    lo, la, b, c = math.radians(p[0]), math.radians(p[1]), math.radians(bearing), d / R
    la2 = math.asin(math.sin(la) * math.cos(c) + math.cos(la) * math.sin(c) * math.cos(b))
    return math.degrees(lo + math.atan2(math.sin(b) * math.sin(c) * math.cos(la), math.cos(c) - math.sin(la) * math.sin(la2))), math.degrees(la2)


def elevation(d, h):
    c = d / R
    return math.degrees(math.atan2(math.cos(c) - R / (R + h), math.sin(c)))


if __name__ == "__main__":
    letters = dict(zip("بريعالخ", (2, 200, 10, 70, 1, 30, 600)))
    for words in ("بربيعالاخر", "ربيعالاخر"):
        print("chronogram", words, "=", sum(letters[c] for c in words))
    for date in ((1704, 8, 29), (1704, 9, 1), (1702, 9, 22)):
        print("weekday", date, weekday(*date))
    print("First evening of Rabi II 1116 and 1114:")
    for date in ((1704, 8, 1), (1704, 8, 2), (1702, 8, 24), (1702, 8, 25)):
        print("  ", date, weekday(*date), crescent(*date))
    d, az = distance_bearing(TARIM, WABAR)
    print(f"Wabar lies {d:.0f} km from Tarim, bearing {az:.0f}; a light there must be {R / math.cos(d / R) - R:.0f} km up to clear a flat horizon")
    print("Fireball coming down to Wabar at 20, 30 and 45 degrees: how high above Tarim's horizon it stood")
    for name, bearing in (("from the northwest", 315), ("from the north", 0), ("from the south", 180)):
        for slope in (20, 30, 45):
            row = []
            for h in (90, 60, 40, 30):
                p = back(WABAR, bearing, h / math.tan(math.radians(slope)))
                dd, aa = distance_bearing(TARIM, p)
                row.append(f"{h} km: {elevation(dd, h):.0f}° at az {aa:.0f}")
            print("  ", name, slope, "deg;", ", ".join(row))
