"""Do Dutch, Portuguese and Jesuit reports from the south match the great comets of 1680, 1686, 1689 and 1695?

Positions on parabolic orbits (JPL Small-Body Database) in local mean time: C/1680 V1 from a sloop off Damar in the Banda Sea,
C/1686 R1 from the Cape of Good Hope, Banda, Ambon, Makassar, Hanoi and Ayutthaya, C/1689 X1 from the Cape and Pernambuco, C/1695 U1 from Macao.
Right ascension and declination are of the date.

Run: python research/comets_southern.py
"""
from math import asin, atan2, cos, degrees, radians, sin, sqrt, tan

import comets_dutch_indies as c
from comet_timor_1682 import julian, sun

c.ORBITS.update({"C/1680 V1": (.00622, 60.7, 277, 351, 2335019.988), "C/1686 R1": (.336, 35, 358, 81.9, 2337117.825),
                 "C/1689 X1": (.0644, 63.2, 284, 78.1, 2338289.159)})
DAMAR, CAPE, BANDA = (-7.3, 128.4), (-33.93, 18.42), (-4.52, 129.9)
AMBON = (-3.69, 128.18)
MAKASSAR, PERNAMBUCO, MACAO = (-5.13, 119.41), (-8.05, -34.9), (22.19, 113.54)
TONKIN, AYUTTHAYA = (21.03, 105.85), (14.35, 100.57)
CASES = [("C/1680 V1", 1680, m, d, 3, DAMAR) for m in (11, 12) for d in (23, 24, 25)] + \
        [("C/1686 R1", 1686, 8, 12, h, CAPE) for h in (1, 3, 5)] + [("C/1686 R1", 1686, 8, 14, 3, BANDA)] + \
        [("C/1686 R1", 1686, 8, d, h, AMBON) for d, h in ((13, 3.5), (17, 18.5), (26, 4), (26, 5), (26, 5.5))] + \
        [("C/1686 R1", 1686, 8, d, 5, MAKASSAR) for d in (12, 26)] + \
        [("C/1686 R1", 1686, 8, 18, 4.5, TONKIN), ("C/1686 R1", 1686, 8, 27, 5, AYUTTHAYA)] + \
        [("C/1689 X1", 1689, m, d, 4, CAPE) for m, d in ((11, 24), (11, 25), (12, 9), (12, 24))] + \
        [("C/1689 X1", 1689, 12, d, 4.5, PERNAMBUCO) for d in (6, 10, 23)] + [("C/1695 U1", 1695, 11, d, 5, MACAO) for d in (2, 8)]


def equator(lam, bet):
    e, l, b = map(radians, (23.478, lam, bet))
    return degrees(atan2(sin(l) * cos(e) - tan(b) * sin(e), cos(l))) % 360, degrees(asin(sin(b) * cos(e) + cos(b) * sin(e) * sin(l)))


if __name__ == "__main__":
    for name, y, m, d, hour, (lat, lon) in CASES:
        t = julian(y, m, d) + (hour - lon / 15) / 24
        ls, rs = sun(t)
        prec = (t - 2451545) / 36525 * 1.39697
        r, p = c.place(name, t)
        v = p[0] + rs * cos(radians(ls - prec)), p[1] + rs * sin(radians(ls - prec)), p[2]
        dist = sqrt(sum(k * k for k in v))
        lam, bet = degrees(atan2(v[1], v[0])) + prec, degrees(asin(v[2] / dist))
        print(f"{name} {y}-{m:02}-{d:02} {hour:3} h from {lat:.0f}: {r:.2f} au from the Sun, {dist:.2f} from the Earth, RA %.0f Dec %.0f," %
              equator(lam, bet), "altitude %.0f, azimuth %.0f;" % c.horizon(lam, bet, t, lat, lon),
              "Sun at altitude %.0f, azimuth %.0f" % c.horizon(ls, 0, t, lat, lon))
