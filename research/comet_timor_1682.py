"""Was the comet that the sentries at Kupang saw on 12 December 1682 Halley's comet?

Two-body positions from the elements of the 1682 return (Yeomans & Kiang 1981), as seen from Kupang in local mean time. The
brightness is a rough range: absolute magnitude 4 to 5.5, and 8 to 13 times the logarithm of the distance from the Sun.

Run: python research/comet_timor_1682.py
"""
from math import asin, atan2, copysign, cos, degrees, floor, hypot, acos, log10, radians, sin, sqrt, tan

LAT, LON = -10.16, 123.58  # Kupang
Q, E = 0.5826084, 0.9679230
PERI, NODE, INCL = (radians(x) for x in (109.20776, 54.85027, 162.26290))  # B1950


def julian(y: int, m: int, d: float) -> float:
    if m <= 2:
        y, m = y - 1, m + 12
    a = y // 100
    return floor(365.25 * (y + 4716)) + floor(30.6001 * (m + 1)) + d + 2 - a + a // 4 - 1524.5


T0 = julian(1682, 9, 15.28069)


def comet(t: float) -> tuple[float, tuple[float, float, float]]:
    """Distance from the Sun, and the position in the ecliptic frame of B1950."""
    a = Q / (1 - E)
    m = 0.01720209895 / a ** 1.5 * (t - T0)
    x = m if abs(m) > .5 else copysign((6 * abs(m)) ** (1 / 3), m)
    for _ in range(200):
        x -= (x - E * sin(x) - m) / (1 - E * cos(x))
    px, py = a * (cos(x) - E), a * sqrt(1 - E * E) * sin(x)
    r, u = hypot(px, py), atan2(py, px) + PERI
    return r, (r * (cos(NODE) * cos(u) - sin(NODE) * sin(u) * cos(INCL)),
               r * (sin(NODE) * cos(u) + cos(NODE) * sin(u) * cos(INCL)), r * sin(u) * sin(INCL))


def sun(t: float) -> tuple[float, float]:
    """Longitude of date in degrees, and distance."""
    c = (t - 2451545) / 36525
    m, ec = radians(357.52911 + 35999.05029 * c), .016708634 - .000042037 * c
    centre = (1.914602 - .004817 * c) * sin(m) + .019993 * sin(2 * m)
    return (280.46646 + 36000.76983 * c + centre) % 360, 1.000001 * (1 - ec * ec) / (1 + ec * cos(m + radians(centre)))


def horizon(lam: float, bet: float, t: float) -> tuple[float, float]:
    """Altitude and azimuth (from north through east) of a point given in ecliptic coordinates of date."""
    ep, l, b, p = radians(23.4805), radians(lam), radians(bet), radians(LAT)
    ra = atan2(sin(l) * cos(ep) - tan(b) * sin(ep), cos(l))
    de = asin(sin(b) * cos(ep) + cos(b) * sin(ep) * sin(l))
    h = radians(280.46061837 + 360.98564736629 * (t - 2451545) + LON) - ra
    return (degrees(asin(sin(p) * sin(de) + cos(p) * cos(de) * cos(h))),
            degrees(atan2(-cos(de) * sin(h), sin(de) * cos(p) - cos(de) * cos(h) * sin(p))) % 360)


if __name__ == "__main__":
    for month, day, hour in [(9, 7, 19), (12, 12, 2.5), (12, 12, 4)]:
        t = julian(1682, month, day) + (hour - LON / 15) / 24
        ls, rs = sun(t)
        prec = (t - 2433282.5) / 36525 * 1.39697
        r, c = comet(t)
        v = (c[0] + rs * cos(radians(ls - prec)), c[1] + rs * sin(radians(ls - prec)), c[2])
        d = sqrt(sum(k * k for k in v))
        lam, bet = degrees(atan2(v[1], v[0])) + prec, degrees(asin(v[2] / d))
        alt, az = horizon(lam, bet, t)
        elong = degrees(acos(cos(radians(bet)) * cos(radians(lam - ls))))
        mags = [h + 5 * log10(d) + k * log10(r) for h in (4, 5.5) for k in (8, 13)]
        print(f"1682-{month:02}-{day:02} {hour:4} h: {r:.2f} au from the Sun, {d:.2f} from the Earth, {elong:.0f} deg from the Sun in the sky, "
              f"altitude {alt:.0f}, azimuth {az:.0f}, magnitude {min(mags):.1f} to {max(mags):.1f}; Sun at altitude %.0f, azimuth %.0f" % horizon(ls, 0, t))
