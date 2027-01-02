"""Do the comets in the journals and ship logs of the Dutch East India Company stand where the known comets stood?

The texts are in the GLOBALISE transcriptions of the Company's archive (National Archives, The Hague, 1.04.02). Parabolic orbits
from the JPL Small-Body Database; local mean time. Where a journal gives a distance from a star or a place in the sky, the same
quantity on the orbit is printed beside it. Places are for the equinox of the date.

Run: python research/comets_company_journals.py
"""
from math import asin, atan2, cos, degrees, radians, sin, sqrt, tan

import comets_dutch_indies as c
import comets_southern as s
from comet_timor_1682 import julian, sun
from comets_ship_logs import gap

c.ORBITS.update({"C/1664 W1": (1.03, 159, 86.1, 311, 2329162.483), "C/1680 V1": (.00622, 60.6784, 276.6339, 350.6128, 2335019.9876),
                 "C/1723 T1": (.99879, 130.028, 18.102, 331.38, 2350642.628),
                 "C/1742 C1": (.766, 113, 189, 328, 2357351.196),
                 "C/1743 X1": (.222, 47.1, 49.3, 151, 2358103.34), "C/1769 P1": (.122755, 40.7338, 178.293, 329.1226, 2367454.6204)})
STARS = {"Pleiades": (56.87, 24.105), "Schedar": (10.127, 56.537), "Aldebaran": (68.98, 16.509), "Alpheratz": (2.097, 29.09),
         "Mirach": (17.433, 35.62)}
COAST, MALACCA, SHIP = (11.9, 75.4), (2.2, 102.25), "Wapen van Middelburg"
CASES = [  # comet, date, hours, latitude and longitude, who, stars
    ("C/1664 W1", 1664, 12, 16, (1,), COAST, "Cannanore", ()),
    ("C/1664 W1", 1664, 12, 19, (3,), (32.75, 129.87), "Nagasaki", ()),
    ("C/1664 W1", 1664, 12, 20, (1.5,), (32.75, 129.87), "Nagasaki", ()),
    ("C/1664 W1", 1664, 12, 27, (3,), COAST, "Cannanore", ()),
    ("C/1664 W1", 1665, 1, 2, (21,), COAST, "Cannanore", ()),
    ("C/1664 W1", 1665, 1, 7, (19.5,), (21, 105.85), "Tonkin", ()),
    ("C/1664 W1", 1665, 1, 8, (19.5,), (21, 105.85), "Tonkin", ()),
    ("C/1664 W1", 1665, 2, 9, (21,), (9.97, 76.25), "Cochin", ()),
    ("C/1680 V1", 1681, 1, 7, (20,), (-1.3, 100.6), "Sillida", ()),
    ("C/1680 V1", 1681, 1, 8, (19,), MALACCA, "Malacca", ()),
    ("C/1680 V1", 1681, 1, 13, (19.5,), (1, 123), SHIP, ()),
    ("C/1680 V1", 1681, 1, 19, (19.67,), MALACCA, "Malacca", ("Alpheratz", "Mirach")),
    ("C/1680 V1", 1681, 1, 19, (19.5,), (1, 123), SHIP, ("Pleiades", "Schedar")),
    ("C/1680 V1", 1681, 1, 24, (19,), (-1.3, 100.6), "Sillida", ()),
    ("C/1680 V1", 1681, 2, 5, (19.5,), (1, 124), SHIP, ("Pleiades", "Aldebaran")),
    ("C/1723 T1", 1723, 10, 12, (4,), (-6.72, 108.57), "Cheribon", ()),
    ("C/1723 T1", 1723, 10, 15, (19,), (-6.72, 108.57), "Cheribon", ()),
    ("C/1723 T1", 1723, 10, 17, (20,), (-6.03, 106.15), "Bantam", ()),
    ("C/1742 C1", 1742, 3, 2, (1, 3, 5), (16.18, 81.13), "Masulipatnam", ()),
    ("C/1742 C1", 1742, 3, 2, (3, 5), (-2.9, 129.1), "Sawai on Seram", ()),
    ("C/1742 C1", 1742, 3, 4, (4, 5.5), (.79, 127.38), "Ternate", ()),
    ("C/1742 C1", 1742, 3, 4, (3, 5), (-7.64, 112.9), "Pasuruan", ()),
    ("C/1742 C1", 1742, 3, 6, (3, 5), (-2.9, 129.1), "Sawai on Seram", ()),
    ("C/1742 C1", 1742, 3, 8, (2, 5.5), (.79, 127.38), "Ternate", ()),
    ("C/1742 C1", 1742, 3, 12, (3, 5), (-7.64, 112.9), "Pasuruan", ()),
    ("C/1743 X1", 1744, 1, 11, (19, 21), (40.8, -14), "Crabbendijk", ()),
    ("C/1743 X1", 1744, 1, 13, (18, 20), (40, -13.5), "Crabbendijk", ()),
    ("C/1743 X1", 1744, 3, 6, (4, 5), (-24, -22.5), "Crabbendijk", ()),
    ("C/1743 X1", 1744, 3, 9, (4, 5), (-25.8, -21), "Crabbendijk", ()),
    ("C/1743 X1", 1744, 3, 17, (4, 5), (-33.5, -16), "Crabbendijk", ()),
    ("C/1743 X1", 1744, 3, 20, (4, 5), (-33.9, 18.4), "Cape of Good Hope", ()),
    ("C/1743 X1", 1744, 4, 10, (5, 19), (-28, -16), "Knappenhof", ()),
    ("C/1769 P1", 1769, 8, 27, (3, 5), (-25, 43), "slave ship off Madagascar", ()),
]

if __name__ == "__main__":
    for name, y, m, d, hours, (lat, lon), who, stars in CASES:
        for hour in hours:
            t = julian(y, m, d) + (hour - lon / 15) / 24
            ls, rs = sun(t)
            prec = (t - 2451545) / 36525 * 1.39697
            r, p = c.place(name, t)
            v = p[0] + rs * cos(radians(ls - prec)), p[1] + rs * sin(radians(ls - prec)), p[2]
            dist = sqrt(sum(k * k for k in v))
            lam, bet = degrees(atan2(v[1], v[0])), degrees(asin(v[2] / dist))
            e, l, b = map(radians, (23.478, lam + prec, bet))
            ra = degrees(atan2(sin(l) * cos(e) - tan(b) * sin(e), cos(l))) % 360
            dec = degrees(asin(sin(b) * cos(e) + cos(b) * sin(e) * sin(l)))
            print(f"{who}, {y}-{m:02}-{d:02} {hour} h, {name}: {r:.2f} au from the Sun, {dist:.2f} from the Earth, "
                  f"ecliptic {(lam + prec) % 360:.1f} {bet:+.1f}, equator {ra:.1f} {dec:+.1f}, "
                  + "altitude %.0f, azimuth %.0f; " % c.horizon(lam + prec, bet, t, lat, lon)
                  + "Sun at altitude %.0f, azimuth %.0f" % c.horizon(ls, 0, t, lat, lon)
                  + "".join(f"; {star} at {gap(s.equator(lam, bet), STARS[star]):.1f} degrees" for star in stars))
