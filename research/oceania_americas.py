"""Sky checks for the Cuzco lights of 1683-1744 (FINDINGS nos. 98-100) and for planets covered by the Moon, 554-1075.

Same conventions as ephemeris.py: Julian dates before 15 October 1582, Gregorian after; hours are local mean time.
Needs: pip install pyswisseph.   Run: python research/oceania_americas.py   (about a second)
"""
import math

import swisseph as swe
from ephemeris import clock, height, jd, position, separation

CUZCO = (-72.0, -13.5)
DAYS = "Mon Tue Wed Thu Fri Sat Sun".split()


def weekday(y, m, d):
    return DAYS[swe.day_of_week(jd(y, m, d))]


def comet_1744(J):
    """Longitude, latitude and rough magnitude of C/1743 X1 from a parabola (perihelion 1.8 March 1744); good to about a degree."""
    q, i, node, arg = 0.22222, *map(math.radians, (47.14, 49.30, 151.49))
    w = 3 * 0.01720209895 / math.sqrt(2) * (J - jd(1744, 3, 1, 19.9)) / q ** 1.5
    y = (w / 2 + math.sqrt(w * w / 4 + 1)) ** (1 / 3)
    s = y - 1 / y
    r, u = q * (1 + s * s), 2 * math.atan(s) + arg
    lon, _, dist = position("Sun", J)
    x = r * (math.cos(node) * math.cos(u) - math.sin(node) * math.sin(u) * math.cos(i)) + dist * math.cos(math.radians(lon))
    y = r * (math.sin(node) * math.cos(u) + math.cos(node) * math.sin(u) * math.cos(i)) + dist * math.sin(math.radians(lon))
    z = r * math.sin(u) * math.sin(i)
    d = math.sqrt(x * x + y * y + z * z)
    return math.degrees(math.atan2(y, x)) % 360, math.degrees(math.asin(z / d)), 0.5 + 5 * math.log10(d) + 10 * math.log10(r)


def up(lon, lat, J):
    return swe.azalt(J, swe.ECL2HOR, (*CUZCO, 3400), 0, 10, (lon, lat, 1))[1]


if __name__ == "__main__":
    print("Weekdays named in the Anales del Cuzco")
    for date in ((1668, 3, 2), (1668, 3, 4), (1683, 3, 31), (1702, 2, 19), (1703, 8, 27), (1720, 7, 16), (1720, 7, 26), (1743, 4, 14), (1744, 4, 20)):
        print("  ", date, weekday(*date))
    for date, h in (((1683, 3, 31), 19.5), ((1744, 4, 20), 20)):
        J = jd(*date, h, CUZCO[0])
        age = (position("Moon", J)[0] - position("Sun", J)[0]) % 360 / 12.19
        print("   Moon", date, "age %.1f days, %.0f degrees up" % (age, height("Moon", J, CUZCO)[0]))
    print("August 1700, 7 pm: height of the zodiac 30, 60 and 90 degrees from the Sun, and of the Moon")
    for d in (4, 8, 12, 16, 20, 24):
        J = jd(1700, 8, d, 19, CUZCO[0])
        s = position("Sun", J)[0]
        print("  ", d, *("%.0f" % up(s + e, 0, J) for e in (30, 60, 90)), "Moon %.0f" % height("Moon", J, CUZCO)[0])
    print("Comet C/1743 X1 at Cuzco: hours from its rising to the Sun's, and its rough magnitude")
    for m, d in ((4, 1), (4, 10), (4, 20), (5, 1), (5, 15), (5, 30)):
        rise = {}
        for k in range(480):
            J = jd(1744, m, d, k / 60, CUZCO[0])
            lon, lat, mag = comet_1744(J)
            if up(lon, lat, J) > 0:
                rise.setdefault("comet", k / 60)
            if height("Sun", J, CUZCO)[0] > 0:
                rise.setdefault("sun", k / 60)
        print("  ", (m, d), "%.1f h, magnitude %.0f" % (rise["sun"] - rise["comet"], mag))
    print("Moon and planet: least distance seen from the place")
    for body, date, place in (("Venus", (554, 10, 9), (6.2, 49.1)), ("Jupiter", (755, 11, 23), (-1.1, 54.0)), ("Saturn", (806, 2, 11), (6.1, 50.8)),
                              ("Jupiter", (807, 1, 30), (6.1, 50.8)), ("Venus", (1075, 2, 20), (10.2, 45.5))):
        gaps = [(separation("Moon", body, J, place), J) for J in (jd(*date, k / 12) for k in range(420))
                if height("Moon", J, place)[0] > 0]
        gap, J = min(gaps)
        print("  ", body, date, "%.2f degrees at %s UT" % (gap, clock(J, 0)))
