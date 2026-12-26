"""Were unnamed bright stars of 1348-1843 planets? Checks made 2026-12-23: Saturn behind the Moon in 1644, stars by day, stars at dusk.

Needs pyswisseph. Run: python research/daytime_planets.py   (a few seconds)
"""
import math

import swisseph as swe
from ephemeris import FLAGS, elongation, jd, magnitude, position


def angle(a, b):
    """Degrees between two places given as (longitude, latitude, ...)."""
    (l1, b1), (l2, b2) = [[math.radians(x) for x in p[:2]] for p in (a, b)]
    return math.degrees(math.acos(min(1, math.sin(b1) * math.sin(b2) + math.cos(b1) * math.cos(b2) * math.cos(l1 - l2))))


def show(label, y, m, d, hour, lon, lat, names=("Venus", "Mars", "Jupiter", "Saturn", "Moon")):
    J = jd(y, m, d, hour, lon)
    print("\n%s: %d-%02d-%02d %.1f h" % (label, y, m, d, hour))
    for b in ("Sun",) + tuple(names):
        az, alt, _ = swe.azalt(J, swe.ECL2HOR, (lon, lat, 0), 0, 10, position(b, J))
        print("   %-8s lon %5.1f  mag %5.1f  %4.0f from Sun  %5.1f from Moon  alt %4.0f az %3.0f" % (
            b, position(b, J)[0], magnitude(b, J), elongation(b, J), angle(position(b, J), position("Moon", J)), alt, (az + 180) % 360))


def occult(label, body, y, m, d, lon, lat, h0, h1):
    """Topocentric distance of a planet from the Moon's center, minute by minute."""
    swe.set_topo(lon, lat, 50)
    hid = []
    for k in range(int((h1 - h0) * 60)):
        J = jd(y, m, d, h0 + k / 60, lon)
        a = swe.calc_ut(J, body, FLAGS | swe.FLG_TOPOCTR)[0]
        b = swe.calc_ut(J, swe.MOON, FLAGS | swe.FLG_TOPOCTR)[0]
        r = swe.pheno_ut(J, swe.MOON, FLAGS | swe.FLG_TOPOCTR)[3] / 2
        if angle(a, b) < r:
            hid.append(h0 + k / 60)
    print("\n%s: %s" % (label, "hidden from %.2f to %.2f h local" % (hid[0], hid[-1]) if hid else "not hidden"))


occult("Saturn and the Moon at Peking, 11 Feb 1644", swe.SATURN, 1644, 2, 11, 116.4, 39.9, 17, 21)
for name, lon, lat in (("Hejian", 116.1, 38.45), ("Gaoyi", 114.6, 37.6)):
    occult("The same at " + name, swe.SATURN, 1644, 2, 11, lon, lat, 17, 21)
g = (112.16, 37.55, 750)
J = jd(1688, 4, 30, 8.8, g[0])
e = swe.sol_eclipse_when_loc(J - 1, g, FLAGS)
print("\nEclipse at Jiaocheng: greatest at %s, %.2f h local, magnitude %.3f, covered %.3f" % (
    swe.revjul(e[1][0], 1)[:3], (swe.revjul(e[1][0], 1)[3] + g[0] / 15) % 24, e[2][0], e[2][2]))
show("Jiaocheng, star by day", 1688, 4, 30, 8.8, g[0], g[1])
show("Jinan, star at midday", 1630, 8, 5, 12, 117, 36.7)
show("Tongshan, two stars below the Moon by day", 1572, 6, 14, 9, 114.5, 29.6)
show("Shanghai, star by day", 1668, 6, 14, 14, 121, 31)
show("Shanghai, star by day", 1668, 7, 17, 14, 121, 31)
show("Taiping, star by day", 1654, 9, 15, 9, 111.3, 35.8)
show("Ryukyu, large star at dawn", 1843, 3, 30, 5.2, 127.7, 26.2)
show("Ryukyu, large star at dawn", 1843, 6, 27, 4.5, 127.7, 26.2)
show("Grenoble, new star after noon", 1614, 2, 26, 13, 5.7, 45.2)
show("Stockholm, star from noon", 1665, 5, 1, 14, 18.1, 59.3)
show("Hamburg, star in the forenoon", 1665, 9, 5, 10, 10, 53.5)
show("Paris, star before sunset", 1348, 8, 15, 18.5, 2.3, 48.9)
show("Seoul, large star in the east", 1467, 8, 20, 20, 127, 37.6)
show("Goryeo, star by day", 1350, 8, 27, 9, 126.6, 38)
show("Bi in the fifth month", 304, 7, 1, 3, 112.5, 34.7)
show("Villani's comet, Taurus 16", 1347, 8, 15, 2, 11.3, 43.8)
show("Yugui, strange star", 881, 9, 15, 4, 109, 34.3)
show("Heijo, Venus by day", 808, 10, 4, 9, 135.8, 34.7)
