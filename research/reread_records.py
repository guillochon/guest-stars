"""Checks of records reread on 2026-12-23: planets behind unnamed stars, a guest star that moved, entries copied 60 years off, day names of stone falls.

Needs pyswisseph. Run: python research/reread_records.py   (about a second)
"""
import math

import swisseph as swe
from ephemeris import BODIES, FLAGS, elongation, jd, magnitude, position

R = math.radians
S, B = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"


def day_name(y, m, d):
    n = int(math.floor(jd(y, m, d) + 0.5)) + 49
    return S[n % 10] + B[n % 12]


def sky(label, y, m, d, hour, lon, lat, star=None):
    J = jd(y, m, d, hour, lon)
    print("\n%s: %d-%02d-%02d %s, %.1f h local, Sun lon %.0f" % (label, y, m, d, day_name(y, m, d), hour, position("Sun", J)[0]))
    for b in BODIES:
        az, alt, _ = swe.azalt(J, swe.ECL2HOR, (lon, lat, 0), 0, 10, position(b, J))
        print("   %-8s lon %5.1f lat %4.1f  mag %5.1f  %4.0f from Sun  alt %4.0f az %3.0f" % (b, *position(b, J)[:2], magnitude(b, J), elongation(b, J), alt, (az + 180) % 360))
    if star:
        az, alt, _ = swe.azalt(J, swe.EQU2HOR, (lon, lat, 0), 0, 10, (*star, 1))
        print("   the star of reference: alt %.1f az %.1f" % (alt, (az + 180) % 360))


def sep(a, b, c, d):
    return math.degrees(math.acos(math.sin(R(b)) * math.sin(R(d)) + math.cos(R(b)) * math.cos(R(d)) * math.cos(R(a - c))))


sky("Goryeosa, great star enters Yugui (lon about 113-116)", 1031, 10, 4, 4, 126.6, 38)
sky("Injo sillok, Mars enters Yugui (lon about 121-124)", 1645, 5, 17, 20.5, 127, 37.5)
sky("Jeungbo munheon bigo, large star enters Yugui", 1645, 3, 12, 20.5, 127, 37.5)
sky("Mingshi, red star in the east", 1621, 5, 22, 20.5, 116.4, 39.9)
for d in ((1651, 2, 20), (1651, 3, 1), (1651, 3, 10)):
    sky("Toan thu, conspicuous star in the east", *d, 5.5, 105.8, 21)
sky("Struyck's star below Fomalhaut", 1741, 10, 30, 18.5, 4.8, 52.5, (340.85, -30.99))      # Fomalhaut, equator of 1741
sky("Mingshi, star came out of Dongbi", 1388, 3, 29, 5, 118.8, 32)

print("\nThe guest star of December 1661 (Korea): degrees of 365.25 to the circle, lodge stars Epsilon and Beta Aquarii")
du = 360 / 365.25
nu, xu = 307.4, 318.4                                                                  # right ascension of the lodge stars in 1661
track = [((1661, 12, 16), nu + 5 * du, 90 - 102 * du), ((1661, 12, 18), nu + 8 * du, 90 - 99 * du), ((1661, 12, 19), nu + 11 * du, 90 - 98 * du), ((1661, 12, 20), xu, 90 - 97 * du)]
for t in track:
    print("  ", *t[0], day_name(*t[0]), "RA %.1f dec %.1f, %.1f deg from the first place" % (t[1], t[2], sep(*track[0][1:], *t[1:])))

print("\nDay names: 14th day of the 10th month was 17 Nov 1744", day_name(1744, 11, 17), "and 20 Nov 1684", day_name(1684, 11, 20))
print("Stone falls of the Mingshi:")
for y, m, d, n in ((1470, 7, 23, "壬申"), (1478, 7, 20, "辛亥"), (1487, 5, 25, "壬寅"), (1491, 11, 15, "丁巳"), (1497, 3, 27, "丙申"), (1499, 6, 27, "戊寅"), (1506, 9, 2, "壬戌"),
                   (1514, 6, 9, "己卯"), (1518, 2, 28, "己未"), (1533, 5, 28, "丁未"), (1563, 4, 17, "癸卯"), (1568, 4, 6, "己未"), (1575, 7, 3, "癸亥"), (1589, 10, 22, "戊午"),
                   (1591, 6, 17, "辛酉"), (1616, 2, 22, "丁丑"), (1636, 10, 4, "丁未")):
    print("  ", y, m, d, day_name(y, m, d), "ok" if day_name(y, m, d) == n else "WRONG, want " + n)
