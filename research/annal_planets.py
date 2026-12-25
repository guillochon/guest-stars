"""Planets behind stars in the annals of Siam, Manipur, Transylvania, Paris and Moscow. Checks made 2026-12-23.

Needs pyswisseph. Run: python research/annal_planets.py   (a few seconds). Civil dates, local mean time.
"""
import math

import swisseph as swe
from ephemeris import FLAGS, elongation, jd, magnitude, position


def angle(a, b):
    (l1, b1), (l2, b2) = [[math.radians(x) for x in p[:2]] for p in (a, b)]
    return math.degrees(math.acos(min(1, math.sin(b1) * math.sin(b2) + math.cos(b1) * math.cos(b2) * math.cos(l1 - l2))))


def moon(label, body, y, m, d, lon, lat, h0, h1):
    """Closest approach of a planet to the Moon's center as seen from the place, and when it was hidden."""
    swe.set_topo(lon, lat, 10)
    seen = []
    for k in range(int((h1 - h0) * 60)):
        J = jd(y, m, d, h0 + k / 60, lon)
        a = swe.calc_ut(J, body, FLAGS | swe.FLG_TOPOCTR)[0]
        b = swe.calc_ut(J, swe.MOON, FLAGS | swe.FLG_TOPOCTR)[0]
        seen.append((angle(a, b), h0 + k / 60, swe.pheno_ut(J, swe.MOON, FLAGS | swe.FLG_TOPOCTR)[3] / 2,
                     swe.azalt(J, swe.ECL2HOR, (lon, lat, 0), 0, 10, b)[1]))
    hid = [h for s, h, r, _ in seen if s < r]
    s, h, r, alt = min(seen)
    print("%s: closest %.2f deg at %.2f h (Moon's radius %.2f, altitude %.0f)%s" % (
        label, s, h, r, alt, "; hidden %.2f to %.2f h" % (hid[0], hid[-1]) if hid else "; not hidden"))


def sky(label, y, m, d, hour, lon, lat, names=("Venus", "Mars", "Jupiter", "Saturn", "Moon")):
    J = jd(y, m, d, hour, lon)
    s = position("Sun", J)[0]
    print("\n%s: %d-%02d-%02d %.1f h" % (label, y, m, d, hour))
    for b in ("Sun",) + names:
        p = position(b, J)
        az, alt, _ = swe.azalt(J, swe.ECL2HOR, (lon, lat, 0), 0, 10, p)
        print("   %-8s lon %5.1f  mag %5.1f  %4.0f %s of Sun  alt %4.0f az %3.0f" % (
            b, p[0], magnitude(b, J), elongation(b, J), "E" if (p[0] - s) % 360 < 180 else "W", alt, (az + 180) % 360))


if __name__ == "__main__":
    BK, IM = (100.49, 13.73), (93.94, 24.8)
    moon("Saturn and the Moon, Siam, 29 Nov 1774", swe.SATURN, 1774, 11, 29, *BK, 4, 7)
    moon("Venus and the Moon, Siam, 20 Feb 1811", swe.VENUS, 1811, 2, 20, *BK, 3, 6)
    moon("Saturn and the eclipsed Moon, Siam, 14 Dec 1796", swe.SATURN, 1796, 12, 14, *BK, 19, 23.5)
    moon("Saturn and the Moon, Manipur, 13 Jan 1740", swe.SATURN, 1740, 1, 13, *IM, 22, 24)
    for n, (y, m, d, g) in {"Manipur": (1740, 1, 13, IM), "Siam": (1796, 12, 14, BK)}.items():
        t = swe.lun_eclipse_when(jd(y, m, d, 12, g[0]), FLAGS)[1]
        print(n, "eclipse of the Moon, greatest:", swe.revjul(t[0] + g[0] / 360, 1), "magnitude %.2f" % swe.lun_eclipse_how(t[0], (g[0], g[1], 0), FLAGS)[1][0])
    sky("Siam, star in the ring of the Sun", 1831, 3, 17, 15.2, *BK)
    sky("Siam, day star", 1735, 12, 10, 8, *BK)
    for d in (6, 8, 10, 17):
        sky("Transylvania, three stars", 1604, 10, d, 18.3, 25.6, 45.65)
    sky("Transylvania, two stars before the Moon", 1606, 1, 12, 18, 25.6, 45.65)
    sky("Paris, star at noon", 1569, 6, 15, 13, 2.35, 48.85)
    sky("Paris, new star after Easter", 1606, 3, 28, 19.5, 2.35, 48.85)
    sky("Moscow, star at noon", 1604, 6, 20, 12, 37.6, 55.75)
    for m, d in ((11, 12), (11, 30), (12, 10)):
        sky("Goa, star like Venus", 1618, m, d, 5.5, 73.9, 15.5, ("Mercury", "Venus", "Mars", "Jupiter", "Saturn"))
