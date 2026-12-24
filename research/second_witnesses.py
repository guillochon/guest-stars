"""Checks behind the additions of 23 December 2026: planets near guest stars, star distances, weekdays.

Needs pyswisseph. Run: python research/second_witnesses.py   (a few seconds)
"""
import math

import swisseph as swe
from ephemeris import FLAGS, jd, magnitude

STARS = {  # J2000 degrees
    "Zeta Cnc": (123.053, 17.648), "U Gem": (118.772, 22.001), "Beta Cas": (2.295, 59.150), "V592 Cas": (5.220, 55.704),
    "V709 Cas": (7.204, 59.289), "Zeta Cet": (27.865, -10.335), "MASTER J0152": (28.217, -10.4487),
    # the stars that open the lodges Zhen, Jiao, Kang, Di, and Shi, Bi
    "Gamma Crv": (183.952, -17.542), "Alpha Vir": (201.298, -11.161), "Kappa Vir": (213.224, -10.274),
    "Alpha Lib": (222.720, -16.042), "Alpha Aqr": (331.446, -0.320), "Alpha Peg": (346.190, 15.205), "Gamma Peg": (3.309, 15.184),
}


def sep(a, b):
    (r1, d1), (r2, d2) = [[math.radians(x) for x in p] for p in (a, b)]
    return math.degrees(math.acos(min(1, math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(r1 - r2))))


def star_ra(name, J):
    """Right ascension of date: precession only."""
    r, d = [math.radians(x) for x in STARS[name]]
    e = math.radians(23.4392911)
    lon = math.atan2(math.sin(r) * math.cos(e) + math.tan(d) * math.sin(e), math.cos(r))
    lat = math.asin(math.sin(d) * math.cos(e) - math.cos(d) * math.sin(e) * math.sin(r))
    T = (J - 2451545) / 36525
    lon += math.radians((5029.0966 * T + 1.11113 * T * T) / 3600)
    e = math.radians(23.4392911 - 0.0130042 * T)
    return math.degrees(math.atan2(math.sin(lon) * math.cos(e) - math.tan(lat) * math.sin(e), math.cos(lon))) % 360


def planet_ra(body, J):
    return swe.calc_ut(J, getattr(swe, body.upper()), FLAGS | swe.FLG_EQUATORIAL)[0][0]


def lodge(body, y, m, d, first, last, lon=114):
    J = jd(y, m, d, 20, lon)
    a, b, r = star_ra(first, J), star_ra(last, J), planet_ra(body, J)
    print("%d-%02d-%02d %-7s RA %6.2f  mag %5.1f  lodge %s %.2f to %.2f: %s" % (
        y, m, d, body, r, magnitude(body, J), first, a, b, "inside" if (r - a) % 360 < (b - a) % 360 else "outside, %.1f before" % ((a - r) % 360)))


print("Jupiter and Kang")
for y, m, d in [(1139, 3, 23), (1140, 2, 15), (1140, 3, 1), (1140, 3, 17), (1140, 6, 15), (1140, 8, 15), (1140, 8, 31), (1140, 9, 15), (1140, 10, 25)]:
    lodge("Jupiter", y, m, d, "Kappa Vir", "Alpha Lib")
lodge("Jupiter", 1139, 3, 23, "Gamma Crv", "Alpha Vir")
print("\nMars and Yingshi")
lodge("Mars", 1072, 10, 14, "Alpha Peg", "Gamma Peg", 127)
print("\nDistances in degrees")
for a, b in [("U Gem", "Zeta Cnc"), ("V592 Cas", "Beta Cas"), ("V709 Cas", "Beta Cas"), ("MASTER J0152", "Zeta Cet")]:
    print("%-13s %-9s %.2f" % (a, b, sep(STARS[a], STARS[b])))
print("chance of such a star within 30' : 1 in %.0f" % (1 / (1 - math.exp(-6 / (4 * 2.5 ** 2) * .5 ** 2))))
print("\nWeekdays")


def easter(y, gregorian):
    a, b, c = y % 19, y // 100, y % 100
    if gregorian:
        h = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30
        k = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7
        n = h + k - 7 * ((a + 11 * h + 22 * k) // 451) + 114
    else:
        d = (19 * a + 15) % 30
        n = d + (2 * (y % 4) + 4 * (y % 7) - d + 34) % 7 + 114
    return n // 31, n % 31 + 1


for y, g, k, name in [(1553, 0, 60, "Corpus Christi"), (1607, 1, 50, "Whit Monday")]:
    m, d = easter(y, g)
    print(y, name, swe.revjul(swe.julday(y, m, d, 12, g) + k, g)[:3])
for y, m, d, g in [(1553, 1, 13, 0), (1716, 6, 14, 1), (1675, 1, 21, 1), (1251, 11, 6, 0), (1256, 7, 9, 0)]:
    print(y, m, d, "Mon Tue Wed Thu Fri Sat Sun".split()[int(swe.julday(y, m, d, 12, g) + .5) % 7])
