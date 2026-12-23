"""Bright planets on the dates of "new stars" reported in Dutch newspapers, 1650-1891.

Prints, for each report, the magnitude, elongation, altitude and azimuth of every
naked-eye planet above the horizon at the reported hour (local mean time).
Needs pyswisseph (Moshier ephemeris is enough).
"""
import math

import swisseph as swe

PLANETS = {"Mercury": 2, "Venus": 3, "Mars": 4, "Jupiter": 5, "Saturn": 6}
EPS = 23.47
# label, Gregorian date, local hour, longitude, latitude
REPORTS = [
    ("Prague, afternoon star", (1650, 12, 14), 14, 14.4, 50.1),
    ("London, star at midday (new style)", (1654, 3, 4), 13, -0.1, 51.5),
    ("London, star at midday (old style)", (1654, 3, 14), 13, -0.1, 51.5),
    ("Rome, new star in the east", (1660, 3, 1), 20, 12.5, 41.9),
    ("Regensburg, new star from 6 to 9", (1670, 2, 11), 18.5, 12.1, 49.0),
    ("Lisbon, star in the east", (1673, 8, 29), 4.5, -9.1, 38.7),
    ("Rome, new star, evening", (1678, 4, 20), 20, 12.5, 41.9),
    ("Rome, new star, dawn", (1678, 4, 20), 4.3, 12.5, 41.9),
    ("Tinos, new star, evening", (1684, 2, 28), 19, 25.2, 37.5),
    ("Rochefort, new star in Libra", (1868, 11, 20), 6, -1.0, 45.9),
    ("Orgeres, new star in Leo", (1891, 1, 11), 2, 1.7, 48.1),
]


def altaz(jd, planet, lon, lat):
    pos = swe.calc_ut(jd, planet)[0]
    ra, dec, _ = swe.cotrans((pos[0], pos[1], 1), -EPS)
    hour = math.radians(swe.sidtime(jd) * 15 + lon - ra)
    phi, dec = math.radians(lat), math.radians(dec)
    alt = math.asin(math.sin(phi) * math.sin(dec) + math.cos(phi) * math.cos(dec) * math.cos(hour))
    az = math.atan2(-math.cos(dec) * math.sin(hour),
                    math.sin(dec) * math.cos(phi) - math.cos(dec) * math.sin(phi) * math.cos(hour))
    return math.degrees(alt), math.degrees(az) % 360


for label, date, hour, lon, lat in REPORTS:
    jd = swe.julday(*date, hour - lon / 15, 1)
    print(f"{label}, {date}: Sun altitude {altaz(jd, 0, lon, lat)[0]:.0f}")
    for name, number in PLANETS.items():
        alt, az = altaz(jd, number, lon, lat)
        if alt > 0:
            elong, mag = swe.pheno_ut(jd, number)[2], swe.pheno_ut(jd, number)[4]
            print(f"   {name}: magnitude {mag:.1f}, {elong:.0f} deg from the Sun, altitude {alt:.0f}, azimuth {az:.0f}")
