"""Distance from the pole of Comet Swift-Tuttle in August-September 1862, against the Korean measurements.

Elements of the 1862 return (109P): perihelion 23.42 Aug 1862, q 0.9626, e 0.9628, i 113.57, node 139.37, omega 152.77 (J2000).
Korean values: Ilseongnok (Song et al. 2025, arXiv:2510.24541), Cheoljong 13, 7th month day 24 to 8th month day 24.
Needs pyswisseph. Prints date, right ascension and polar distance (equinox of date), and the Korean value.
"""
import math

import swisseph as swe

K = 0.01720209895
T, Q, E, I, NODE, W = swe.julday(1862, 8, 23, 0.42 * 24), 0.96265, 0.96280, 113.566, 139.37, 152.77


def place(jd: float) -> tuple[float, float]:
    a = Q / (1 - E)
    m = K * (jd - T) / a ** 1.5
    x = math.copysign((6 * abs(m)) ** (1 / 3), m)
    for _ in range(100):
        x -= (x - E * math.sin(x) - m) / (1 - E * math.cos(x))
    px, py = a * (math.cos(x) - E), a * math.sqrt(1 - E * E) * math.sin(x)
    r, u, n, i = math.hypot(px, py), math.atan2(py, px) + math.radians(W), math.radians(NODE), math.radians(I)
    v = (r * (math.cos(n) * math.cos(u) - math.sin(n) * math.sin(u) * math.cos(i)),
         r * (math.sin(n) * math.cos(u) + math.cos(n) * math.sin(u) * math.cos(i)), r * math.sin(u) * math.sin(i))
    sun = swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH | swe.FLG_XYZ | swe.FLG_J2000 | swe.FLG_TRUEPOS)[0]
    x, y, z = (p + q for p, q in zip(v, sun))
    # ecliptic J2000 to the equator of 1862: general precession in longitude, 50.29" a year
    lon = math.atan2(y, x) - math.radians((2000 - 1862.65) * 50.29 / 3600)
    lat, eps = math.atan2(z, math.hypot(x, y)), math.radians(23.457)
    dec = math.asin(math.sin(lat) * math.cos(eps) + math.cos(lat) * math.sin(eps) * math.sin(lon))
    ra = math.atan2(math.sin(lon) * math.cos(eps) - math.tan(lat) * math.sin(eps), math.cos(lon))
    return math.degrees(ra) % 360, 90 - math.degrees(dec)


for month, day, korea in ((8, 19, 10), (8, 21, 16), (8, 22, 19), (8, 23, 23), (8, 28, 46), (8, 31, 64), (9, 8, 102), (9, 10, 108),
                          (9, 11, 110), (9, 13, 114), (9, 16, 120), (9, 17, 121)):
    ra, pole = place(swe.julday(1862, month, day, 12))
    print(f"1862-{month:02}-{day:02}  RA {ra:5.0f}  from the pole {pole:5.1f}  Korea {korea:3}  difference {korea - pole:+.1f}")
