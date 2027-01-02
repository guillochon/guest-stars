"""Do the comets in the logs of USS Essex (1882, 1886, 1895) stand where known comets stood?

The pages of the logs are at archive.org (Maritime Heritage Minnesota). Orbits are from the JPL Small-Body Database; Finlay's
orbit of 1886 is taken as a parabola near its perihelion, which is good to a degree or two. The last part gives the
sky of 14 November 1895 at 4:30 in the morning, when a "comet with a tail about 3 degrees long" was entered 8 or 10 degrees
under the Pole Star.

Run: python research/comets_uss_essex.py
"""
from math import asin, atan2, cos, degrees, radians, sin, sqrt

import comets_dutch_indies as c
import comets_southern as s
from comet_timor_1682 import julian, sun

c.ORBITS.update({"C/1882 F1 (Wells)": (.0608, 73.8, 207, 209, 2408607.53),
                 "C/1882 R1": (.00775, 142.0112, 347.6563, 69.5843, 2408706.2241),
                 "C/1886 T1 (Barnard-Hartwig)": (.663317, 101.6154, 138.9713, 86.3484, 2410257.4968),
                 "15P/Finlay": (.998, 3.03, 53.5, 315.1, 2410232.9),
                 "C/1895 W1 (Perrine)": (.191977, 141.6263, 321.9554, 272.6664, 2413546.3292),
                 "C/1895 W2 (Brooks)": (.843034, 76.2461, 84.5467, 298.7831, 2413488.0527),
                 "D/1895 Q1 (Swift)": (1.297763, 2.9923, 171.7537, 167.7817, 2413426.8156)})
NOV = ("C/1895 W1 (Perrine)", "C/1895 W2 (Brooks)", "D/1895 Q1 (Swift)")
CASES = [(("C/1882 F1 (Wells)",), 1882, 6, 18, (17, 17.5), -46.8, -63, "western heavens near the horizon, 4 to 6 pm"),
         (("C/1882 R1",), 1882, 9, 30, (3.5, 4.5), -27.1, -72.1, "about east, before and after 4 am"),
         (("C/1882 R1",), 1882, 10, 16, (2, 4), -16.2, -75, "eastern heavens, whole length, 2 to 4 am"),
         (("C/1882 R1",), 1882, 12, 3, (2, 4), -12, -77.1, "eastern sky, before 4 am (catalog)"),
         (("C/1886 T1 (Barnard-Hartwig)", "15P/Finlay"), 1886, 11, 24, (4.5,), 9.4, 61.1, "ENE 3/4 E, altitude 12, tail 4 degrees to the north"),
         (("C/1886 T1 (Barnard-Hartwig)", "15P/Finlay"), 1886, 11, 25, (4.5,), 9.5, 62.5, "about N 68 E"),
         (NOV, 1895, 11, 14, (4.5,), 23.9, -28.5, "under the Pole Star, 8 or 10 degrees from it")]


def radec_place(name, t):
    ls, rs = sun(t)
    prec = (t - 2451545) / 36525 * 1.39697
    r, p = c.place(name, t)
    v = p[0] + rs * cos(radians(ls - prec)), p[1] + rs * sin(radians(ls - prec)), p[2]
    dist = sqrt(sum(k * k for k in v))
    lam, bet = degrees(atan2(v[1], v[0])), degrees(asin(v[2] / dist))
    return r, dist, s.equator(lam, bet), lam + prec, bet, ls


def star(ra, dec, t, lat, lon):
    """Altitude and azimuth of a fixed place (degrees, of date)."""
    sid = (280.46062 + 360.98564737 * (t - 2451545) + lon) % 360
    h, d, f = radians(sid - ra), radians(dec), radians(lat)
    alt = asin(sin(f) * sin(d) + cos(f) * cos(d) * cos(h))
    return degrees(alt), degrees(atan2(-cos(d) * sin(h), sin(d) * cos(f) - cos(d) * cos(h) * sin(f))) % 360


if __name__ == "__main__":
    for names, y, m, d, hours, lat, lon, log in CASES:
        for hour in hours:
            t = julian(y, m, d) + (hour - lon / 15) / 24
            print(f"{y}-{m:02}-{d:02} {hour} h; log: {log}; Sun at altitude %.0f" % c.horizon(sun(t)[0], 0, t, lat, lon)[0])
            for name in names:
                r, dist, radec, lam, bet, _ = radec_place(name, t)
                print(f"   {name}: {r:.2f} au from the Sun, {dist:.2f} from the Earth, RA %.0f Dec %.0f, " % radec
                      + "altitude %.0f, azimuth %.0f" % c.horizon(lam, bet, t, lat, lon))
    t = julian(1895, 11, 14) + (4.5 + 28.5 / 15) / 24
    for name, ra, dec in (("Leonid radiant", 152.5, 22), ("Pole Star", 20.5, 88.74), ("Beta Ursae Minoris", 222.8, 74.6),
                          ("Gamma Ursae Minoris", 230.3, 72.2), ("Gamma Cephei", 353.8, 77.0), ("Beta Cephei", 322, 70.1)):
        print(f"1895-11-14 4.5 h {name}: altitude %.0f, azimuth %.0f" % star(ra, dec, t, 23.9, -28.5))
