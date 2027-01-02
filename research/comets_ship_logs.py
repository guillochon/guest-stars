"""Do the comets in ships' logs of 1742-1861 stand where known comets stood?

Positions on parabolic orbits (JPL Small-Body Database; Halley's comet of 1759 from Yeomans and Kiang 1981) in local mean
time, for the logs in CLIWOC 2.1 and the reports in the Nautical Magazine. Where a log gives distances from stars, the distances
on the orbit are printed beside them.

Run: python research/comets_ship_logs.py
"""
from math import acos, asin, atan2, cos, degrees, radians, sin, sqrt

import comets_dutch_indies as c
import comets_southern as s
from comet_timor_1682 import julian, sun

c.ORBITS.update({"Halley 1759": (.58447, 162.37, 57.23, 110.69, 2363592.56),
                 "C/1742 C1": (.766, 113, 189, 328, 2357351.196),
                 "C/1769 P1": (.122755, 40.7338, 178.293, 329.1226, 2367454.6204),
                 "C/1773 T1": (1.12689, 61.22, 124.236, 314.117, 2368883.607),
                 "C/1807 R1": (.646, 63.2, 269, 4.1, 2381313.739),
                 "C/1819 N1": (.341514, 80.7517, 276.2349, 13.4158, 2385613.7181),
                 "C/1825 N1": (1.24, 146, 218, 257, 2387971.685),
                 "C/1826 U1": (.0269, 90.6, 238, 280, 2388314.407),
                 "C/1830 F1": (.921424, 21.257, 208.7642, 5.7962, 2389552.2951),
                 "C/1843 D1": (.005527, 144.3548, 3.5272, 82.639, 2394259.411),
                 "C/1845 L1": (.401, 131, 340, 75.8, 2395088.683),
                 "C/1853 G1": (.908693, 122.1955, 43.0218, 199.2335, 2397983.8263),
                 "C/1853 L1": (.306834, 61.5008, 142.5664, 170.4413, 2398098.7069),
                 "C/1858 L1": (0.578, 117, 167, 129, 2399952.964),
                 "C/1860 M1": (.292885, 79.3233, 86.6271, 76.8841, 2400578.061),
                 "C/1861 J1": (.822384, 85.4424, 280.9099, 330.0841, 2400938.5068)})
# right ascension and declination, J2000
STARS = {"Sirius": (101.287, -16.716), "Pollux": (116.329, 28.026), "Achernar": (24.429, -57.237), "Canopus": (95.988, -52.696),
         "Eta Carinae": (161.265, -59.684), "Rigel": (78.634, -8.202), "Bellatrix": (81.283, 6.35), "Dubhe": (165.932, 61.751),
         "Pi Ceti": (41.031, -13.859), "Pleiades": (56.87, 24.1), "Orion's Belt": (84.053, -1.202), "Aldebaran": (68.98, 16.509),
         "Polaris": (37.955, 89.264), "Alkaid": (206.885, 49.313), "Vega": (279.235, 38.784), "Altair": (297.696, 8.868), "Alphecca": (233.672, 26.715)}
CASES = [  # comet, date, hours, latitude, longitude, ship, stars
    ("C/1742 C1", 1742, 2, 27, (0, 5), 64.9, 170.5, "Laptev on the Anadyr", ()),  # as if the date were Gregorian
    ("C/1742 C1", 1742, 3, 10, (0, 5), 64.9, 170.5, "Laptev on the Anadyr", ()),  # Laptev's 27 February is Julian
    ("Halley 1759", 1759, 3, 28, (3, 4, 5), -40.1, 22.3, "Noordbeveland", ()),
    ("Halley 1759", 1759, 4, 4, (3, 4, 5), 28.5, -23.9, "Haarlemmerhout", ()),
    ("Halley 1759", 1759, 4, 14, (3, 4), 5.8, -55.2, "Suriname, before sailing", ()),
    ("Halley 1759", 1759, 4, 23, (18.5, 21, 24), -38.4, 62.7, "Noordbeveland", ()),
    ("Halley 1759", 1759, 4, 27, (20, 23), 25.5, -54, "Suriname", ()),
    ("C/1769 P1", 1769, 8, 24, (21,), -11.8, -27.7, "El Gallego", ()),
    ("C/1769 P1", 1769, 8, 27, (0, 2), 32, -70, "El Rey", ()),
    ("C/1769 P1", 1769, 9, 4, (2, 4), 6.3, -10.8, "Castor", ()),
    ("C/1769 P1", 1769, 9, 12, (3, 5), 39, -49, "El Rey", ()),
    ("C/1769 P1", 1769, 8, 30, (4.5,), -3.87, 83.4, "Stavorinus, Indian Ocean", ("Bellatrix", "Aldebaran")),
    ("C/1769 P1", 1769, 9, 14, (4,), 15, 84, "Stavorinus, Bay of Bengal", ()),
    ("C/1769 P1", 1769, 11, 3, (18.5,), 22, 88, "Stavorinus, Bengal", ()),
    ("C/1773 T1", 1773, 8, 11, (18.5,), -34.35, 59, "Kerguelen's ships", ()),
    ("C/1807 R1", 1807, 9, 23, (19, 20), -20.16, 57.5, "Marquis Wellesley, held at Mauritius", ()),
    ("C/1819 N1", 1819, 7, 4, (21, 24), 43.6, -21.5, "Maria Reigersbergen", ()),
    ("C/1825 N1", 1825, 8, 29, (1, 3), 34, -165, "Predpriyatie", ("Aldebaran",)),  # as if the date were Gregorian
    ("C/1825 N1", 1825, 9, 10, (1, 3), 34, -165, "Predpriyatie", ("Aldebaran",)),  # Kotzebue's 29 August is Julian
    ("C/1825 N1", 1825, 9, 15, (0, 3, 5), 20.87, -156.68, "Lahaina", ("Aldebaran",)),
    ("C/1825 N1", 1825, 9, 24, (0, 3), 33, 158.5, "Thetis", ("Aldebaran", "Pleiades", "Rigel")),
    ("C/1825 N1", 1825, 10, 4, (22,), -39.5, -76, "Blossom", ("Pi Ceti",)),
    ("C/1826 U1", 1826, 12, 1, (17, 19), 65.2, -123, "Franklin's party, Great Bear Lake", ("Alkaid", "Vega", "Altair", "Alphecca")),
    ("C/1830 F1", 1830, 3, 25, (22, 4), -50, -78, "Adelaide and Adventure", ()),
    ("C/1843 D1", 1843, 3, 2, (18.7, 20), -10.5, -13.3, "Walvisch", ()),
    ("C/1843 D1", 1843, 3, 10, (21,), -69, -15, "Erebus", ("Rigel",)),
    ("C/1843 D1", 1843, 2, 9, (18.7,), 3, 106.3, "Brooke off the Anambas Islands", ()),  # the date as printed
    ("C/1843 D1", 1843, 3, 9, (18.7, 19.5), 3, 106.3, "Brooke off the Anambas Islands", ()),  # a month later
    ("C/1845 L1", 1845, 6, 6, (2, 3), 42, -55, "Panama", ()),  # the longitude is a guess
    ("C/1845 L1", 1845, 8, 13, (4,), 16.9, -25, "Jamestown", ()),
    ("C/1853 G1", 1853, 4, 29, (19,), -56.9, -70, "Houqua", ()),
    ("C/1853 G1", 1853, 4, 30, (20,), -52, -82, "Paragon", ()),
    ("C/1853 G1", 1853, 5, 1, (20,), -56, -66.4, "Surprise", ("Orion's Belt",)),
    ("C/1853 G1", 1853, 5, 3, (20,), -57.5, -65.9, "Surprise", ("Orion's Belt",)),
    ("C/1853 G1", 1853, 4, 30, (18.25,), -42, -58, "Rattlesnake", ("Sirius", "Pollux")),
    ("C/1853 G1", 1853, 5, 3, (19,), -19.5, 111.75, "Serpent", ("Orion's Belt",)),
    ("C/1853 L1", 1853, 8, 22, (20,), 41.3, -63.4, "Amsterdam", ()),
    ("C/1853 L1", 1853, 9, 13, (4.75,), -29.05, 168, "Norfolk Island", ()),
    ("C/1858 L1", 1858, 10, 7, (19,), -6.5, 161, "Novara", ()),
    ("C/1860 M1", 1860, 6, 23, (21,), 34.9, 33.6, "Claymore, off Larnaca", ()),
    ("C/1860 M1", 1860, 7, 6, (18, 19), -31.5, 155, "King Lear", ()),
    ("C/1860 M1", 1860, 7, 11, (18, 19), -22, 157, "King Lear", ()),
    ("C/1861 J1", 1861, 5, 30, (5,), -25.53, -22.88, "Rival", ()),
    ("C/1861 J1", 1861, 6, 3, (3, 5), -50, -165, "Niger", ()),
    ("C/1861 J1", 1861, 6, 8, (5,), -40, 10, "Saladin", ("Canopus", "Achernar")),
    ("C/1861 J1", 1861, 6, 22, (5,), -38, 62, "Saladin", ("Canopus", "Achernar")),
    ("C/1861 J1", 1861, 6, 27, (5,), -30, 77, "Saladin", ("Aldebaran", "Bellatrix")),
    ("C/1861 J1", 1861, 7, 5, (18.5,), -5, 83, "Saladin", ("Dubhe",)),
    ("C/1861 J1", 1861, 6, 10, (18.5,), -52, -150, "Niger", ("Achernar", "Canopus", "Eta Carinae")),
    ("C/1861 J1", 1861, 7, 2, (3, 4, 20, 21), 23.68, 58.25, "Seeb, in Oman", ()),
]


def gap(a, b):
    (r, d), (e, f) = [tuple(map(radians, p)) for p in (a, b)]
    return degrees(acos(min(1, sin(d) * sin(f) + cos(d) * cos(f) * cos(r - e))))


if __name__ == "__main__":
    for name, y, m, d, hours, lat, lon, ship, stars in CASES:
        for hour in hours:
            t = julian(y, m, d) + (hour - lon / 15) / 24
            ls, rs = sun(t)
            prec = (t - 2451545) / 36525 * 1.39697
            r, p = c.place(name, t)
            v = p[0] + rs * cos(radians(ls - prec)), p[1] + rs * sin(radians(ls - prec)), p[2]
            dist = sqrt(sum(k * k for k in v))
            lam, bet = degrees(atan2(v[1], v[0])), degrees(asin(v[2] / dist))
            radec = s.equator(lam, bet)
            text = f"{ship}, {y}-{m:02}-{d:02} {hour} h, {name}: {r:.2f} au from the Sun, {dist:.2f} from the Earth, RA %.0f Dec %.0f, " % radec
            text += "altitude %.0f, azimuth %.0f; " % c.horizon(lam + prec, bet, t, lat, lon)
            text += "Sun at altitude %.0f, azimuth %.0f" % c.horizon(ls, 0, t, lat, lon)
            print(text + "".join(f"; {star} at {gap(radec, STARS[star]):.1f} degrees" for star in stars))
