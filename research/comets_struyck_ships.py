"""Where known comets stood for the Dutch ship journals that Struyck printed in 1753 (here from Pingre 1784).

Questions: (1) is the comet that a sailor saw rise E by N at the Cape on 24 April 1748, 4 h, near the beginning of
Aries (Pingre's third comet of 1748; Hasegawa no. 1028) one of the two known comets of that spring? (2) could the
comet of 11 and 14 April 1742 in the southeast be C/1742 C1? (3) was the comet of 22 April 1744 C/1743 X1?
(4) do the bearings of the head taken at Ternate in December 1689 fit C/1689 X1?
Orbits: JPL Small-Body Database. Longitudes of the ships are counted from Tenerife (16.64 W), which Pingre supposes.

Run: python research/comets_struyck_ships.py
"""
import sys
from math import asin, atan2, cos, degrees, radians, sin, sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import comets_company_journals  # noqa: F401  adds C/1742 C1 and C/1743 X1
import comets_dutch_indies as c
import comets_southern  # noqa: F401
from comet_timor_1682 import julian, sun

c.ORBITS.update({"C/1748 H1": (.841, 94.5, 236, 17.8, 2359622.809), "C/1748 K1": (.625, 67.1, 36.6, 246, 2359673.888),
                 "C/1689 X1": (.0644, 63.2, 284, 78.1, 2338289.159)})
CAPE, DRESDEN, TERNATE = (-33.92, 18.42), (51.05, 13.74), (.79, 127.38)
CASES = [(n, 1748, 4, 24, h, CAPE, "the sailor: rising E by N (azimuth 79), beginning of Aries") for n in ("C/1748 H1", "C/1748 K1") for h in (3, 4, 5)] \
    + [(n, 1748, 4, 28, 2, DRESDEN, "Kindermann: altitude 8, in line with Triangulum and Hamal") for n in ("C/1748 H1", "C/1748 K1")] \
    + [(n, 1748, 5, 3, 23.5, DRESDEN, "Kindermann: near Perseus") for n in ("C/1748 H1", "C/1748 K1")] \
    + [("C/1742 C1", 1742, 4, 11, 4.5, (-33.9, 36.9), "ship: southeast"), ("C/1742 C1", 1742, 4, 14, 4.5, (-35.6, 25.5), "ship: E by S"),
       ("C/1743 X1", 1744, 4, 22, 4, (-28.75, 0), "ship: comet still seen"), ("C/1743 X1", 1744, 4, 22, 5, (-28.75, 0), "ship: comet still seen")] \
    + [("C/1689 X1", 1689, 12, d, h, TERNATE, f"ship: bearing of the head {b}") for d, b, h in ((11, 125, 4.5), (15, 131, 4), (18, 140, 4), (22, 146, 4))]

if __name__ == "__main__":
    for name, y, m, d, h, (lat, lon), said in CASES:
        t = julian(y, m, d) + (h - lon / 15) / 24
        ls, rs = sun(t)
        prec = (t - 2451545) / 36525 * 1.39697
        r, p = c.place(name, t)
        v = p[0] + rs * cos(radians(ls - prec)), p[1] + rs * sin(radians(ls - prec)), p[2]
        dist = sqrt(sum(k * k for k in v))
        lam, bet = (degrees(atan2(v[1], v[0])) + prec) % 360, degrees(asin(v[2] / dist))
        a, s = c.horizon(lam, bet, t, lat, lon), c.horizon(ls, 0, t, lat, lon)
        print(f"{name} {y}-{m:02}-{d:02} {h:4} h: altitude {a[0]:5.1f}, azimuth {a[1]:5.1f}, ecliptic {lam:5.1f} {bet:+5.1f}, "
              f"{r:.2f} au from the Sun, {dist:.2f} from the Earth; Sun at {s[0]:.0f}.  {said}")
