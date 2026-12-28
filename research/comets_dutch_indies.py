"""Do three comets in the archive of the Dutch East India Company match the comets that are known from Europe?

Positions on parabolic orbits (JPL Small-Body Database) in local mean time: C/1695 U1 from Kupang, C/1701 U1 from Bantaeng in
South Celebes, and C/1737 C1 from Malacca.

Run: python research/comets_dutch_indies.py
"""
from math import asin, atan, atan2, copysign, cos, degrees, radians, sin, sqrt, tan

from comet_timor_1682 import julian, sun

# distance from the Sun at perihelion, inclination, node, argument of perihelion (J2000), time of perihelion
ORBITS = {"C/1695 U1": (.0423, 93.6, 286, 59.1, 2340442.268), "C/1701 U1": (.593, 138, 303, 165, 2342627.41),
          "C/1737 C1": (.223, 18.3, 230, 99.5, 2355516.347)}
CASES = [("C/1695 U1", 1695, 10, d, 4.5, -10.16, 123.58) for d in (25, 26, 27)] + \
        [("C/1701 U1", 1701, 8, 16, h, -5.54, 119.95) for h in (3, 4.5, 5.3)] + \
        [("C/1737 C1", 1737, 2, d, 19, 2.19, 102.25) for d in (16, 28)]


def place(name, t):
    """Distance from the Sun, and the position in the ecliptic frame of J2000."""
    q, i, node, w, t0 = ORBITS[name]
    i, node, w = map(radians, (i, node, w))
    b = 1.5 * .01720209895 / sqrt(2) * (t - t0) / q ** 1.5
    y = copysign(abs(b + sqrt(b * b + 1)) ** (1 / 3), b + sqrt(b * b + 1))
    s = y - 1 / y
    r, u = q * (1 + s * s), 2 * atan(s) + w
    return r, (r * (cos(node) * cos(u) - sin(node) * sin(u) * cos(i)), r * (sin(node) * cos(u) + cos(node) * sin(u) * cos(i)), r * sin(u) * sin(i))


def horizon(lam, bet, t, lat, lon):
    e, l, b, p = map(radians, (23.478, lam, bet, lat))
    ra, de = atan2(sin(l) * cos(e) - tan(b) * sin(e), cos(l)), asin(sin(b) * cos(e) + cos(b) * sin(e) * sin(l))
    h = radians(280.46061837 + 360.98564736629 * (t - 2451545) + lon) - ra
    return (degrees(asin(sin(p) * sin(de) + cos(p) * cos(de) * cos(h))),
            degrees(atan2(-cos(de) * sin(h), sin(de) * cos(p) - cos(de) * cos(h) * sin(p))) % 360)


if __name__ == "__main__":
    for name, y, m, d, hour, lat, lon in CASES:
        t = julian(y, m, d) + (hour - lon / 15) / 24
        ls, rs = sun(t)
        prec = (t - 2451545) / 36525 * 1.39697
        r, c = place(name, t)
        v = c[0] + rs * cos(radians(ls - prec)), c[1] + rs * sin(radians(ls - prec)), c[2]
        dist = sqrt(sum(k * k for k in v))
        lam, bet = degrees(atan2(v[1], v[0])) + prec, degrees(asin(v[2] / dist))
        print(f"{name} {y}-{m:02}-{d} {hour:4} h: {r:.2f} au from the Sun, {dist:.2f} from the Earth, altitude %.0f, azimuth %.0f;" %
              horizon(lam, bet, t, lat, lon), "Sun at altitude %.0f, azimuth %.0f" % horizon(ls, 0, t, lat, lon))
