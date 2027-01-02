"""Where did the comet of 6-8 November 1618 stand for the Nodal brothers, off Brazil?

The log (Relacion 1621; Markham 1911, pp. 206-207) gives the latitude at noon and "a very large comet to the S.W." Orbits:
C/1618 V1 from Meyer & Kronk 2026, Table 3 (orbits 2-4); C/1618 W1 from the JPL Small-Body Database. The tail is taken as
straight and away from the Sun, 0.1, 0.3 and 0.6 au long. The longitude is our estimate from the course (35 to 37 degrees west).

Run: python research/comet_nodal_1618.py
"""
from math import asin, atan2, cos, degrees, radians, sin, sqrt

import comets_dutch_indies as c
import comets_southern as s
from comet_timor_1682 import julian, sun

T = julian(1618, 11, 1) - 1
ORBITS = {"C/1618 V1, orbit 2": (.0147, 86.91, 6.22, 148.50, T + 7.884), "C/1618 V1, orbit 3": (.0115, 84.94, 5.05, 148.08, T + 7.906),
          "C/1618 V1, orbit 4": (.0070, 66.33, 347.33, 143.00, T + 8.065), "C/1618 W1": (.38954, 287.43, 81.0, 37.2, T + 8.851)}
c.ORBITS.update(ORBITS)
NOONS = ((5, -12.25), (6, -14.3), (7, -16.33), (8, -17.67), (9, -18.4))


def look(name, day, hour, lat, lon=-36):
    t = julian(1618, 11, day) + (hour - lon / 15) / 24
    ls, rs = sun(t)
    prec = (t - 2451545) / 36525 * 1.39697
    r, p = c.place(name, t)
    out = []
    for length in (0, .1, .3, .6):
        q = [k * (1 + length / r) for k in p]
        v = q[0] + rs * cos(radians(ls - prec)), q[1] + rs * sin(radians(ls - prec)), q[2]
        d = sqrt(sum(k * k for k in v))
        out.append((degrees(atan2(v[1], v[0])), degrees(asin(v[2] / d)), d))
    sky = [c.horizon(lam + prec, bet, t, lat, lon) for lam, bet, _ in out]
    a = c.horizon(ls, 0, t, lat, lon)
    print(f"{day} Nov {hour:5.2f} h, {name}: {r:.2f} au from the Sun, head at altitude %.0f, azimuth %.0f; tail %s; Sun %.0f, %.0f" % (
        *sky[0], ", ".join("%.0f/%.0f" % k for k in sky[1:]), *a))


if __name__ == "__main__":
    for name in ORBITS:
        for day, lat in NOONS:
            for hour in (4.5, 18.5):
                look(name, day, hour, lat)
