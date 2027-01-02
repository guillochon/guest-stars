"""Was the comet that Reeves reported from Canton in May 1820 the star cluster Omega Centauri?

The Asiatic Journal 12 (Nov. 1821), p. 487, gives its place with three lines: one through the foot and the easternmost
spur of the Cross, produced to the north-east; one through the western foot of the Centaur; and an arc through the
Centaur and the Wolf. It had no tail, and was "one of those called Hairy". This prints how far the naked-eye objects
of the Centaur's body stand from the first line, and the height of Omega Centauri and the Moon's light at Canton.

    uv run --no-project --with pyswisseph python research/comet_1820_canton.py
"""
from math import asin, atan2, cos, degrees, radians, sin, sqrt

import swisseph as swe

STARS = {  # right ascension and declination J2000, magnitude
    "Omega Centauri (cluster)": (201.70, -47.48, 3.9), "Zeta Centauri": (208.89, -47.29, 2.5), "Epsilon Centauri": (204.97, -53.47, 2.3),
    "Gamma Centauri": (190.38, -48.96, 2.2), "Mu Centauri": (207.40, -42.47, 3.4), "Nu Centauri": (207.38, -41.69, 3.4),
    "Phi Centauri": (209.57, -42.10, 3.8), "Eta Centauri": (218.88, -42.16, 2.3), "Iota Centauri": (200.15, -36.71, 2.7)}
ACRUX, MIMOSA, HADAR = (186.65, -63.10), (191.93, -59.69), (210.96, -60.37)
CANTON = 23.12, 113.25


def vec(p):
    r, d = radians(p[0]), radians(p[1])
    return cos(d) * cos(r), cos(d) * sin(r), sin(d)


def cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def off(a, b, p):
    """Distance of p from the great circle through a and b, in degrees."""
    n = cross(vec(a), vec(b))
    k = sqrt(sum(x * x for x in n))
    return degrees(asin(sum(x * y for x, y in zip(n, vec(p))) / k))


if __name__ == "__main__":
    for name, (ra, dec, mag) in STARS.items():
        print(f"{name}, magnitude {mag}: {abs(off(ACRUX, MIMOSA, (ra, dec))):.1f} degrees from the line of the Cross")
    w = STARS["Omega Centauri (cluster)"]
    print(f"Omega Centauri, Epsilon Centauri and Hadar (the western foot) lie within {abs(off(HADAR, STARS['Epsilon Centauri'], w)):.1f} degrees of one line")
    lat, lon = CANTON
    for day in (1, 5, 8, 12, 16):
        for hour in (20, 21, 22, 23):
            jd = swe.julday(1820, 5, day, hour - lon / 15)
            ra, dec = 201.70 - 2.6, -47.48 + .94  # carried back to 1820
            ha = radians((swe.sidtime(jd) * 15 + lon - ra) % 360)
            alt = asin(sin(radians(lat)) * sin(radians(dec)) + cos(radians(lat)) * cos(radians(dec)) * cos(ha))
            moon = swe.calc_ut(jd, swe.MOON, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)[0]
            mh = radians((swe.sidtime(jd) * 15 + lon - moon[0]) % 360)
            malt = asin(sin(radians(lat)) * sin(radians(moon[1])) + cos(radians(lat)) * cos(radians(moon[1])) * cos(mh))
            lit = swe.pheno_ut(jd, swe.MOON, swe.FLG_MOSEPH)[1]
            print(f"{day} May {hour} h: Omega Centauri {degrees(alt):.0f} degrees up; Moon {100 * lit:.0f}% lit, {degrees(malt):.0f} degrees up")
