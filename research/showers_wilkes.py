"""Which meteor showers were counted from the ships of the Wilkes expedition, 1838-39, from HMS Beagle's boats and from HMS Erebus?

Wilkes, Narrative 1 (1845), pp. 38, 323, 449, and Meteorology (1851), pp. 30, 44, 186-187; Stokes 1846, vol. 2, pp. 70-71, 96;
Ross 1847, vol. 2, pp. 51-52.
For each watch this prints the longitude of the Sun (J2000), the height of the modern radiant, the rate that the count
means for a radiant overhead, and the height and phase of the Moon. Times are local mean times.
Radiants (J2000) near the date: Orionids 94, +16; Leonids 153, +22; Perseids 46, +57.5; Northern Taurids 53, +21;
Southern Taurids 47, +14; Southern Delta Aquariids 348, -14. Modern peaks: Orionids 208, Leonids 235.3 (234 in the 1830s), Perseids 140.0.

Run: uv run --no-project --with pyswisseph python research/showers_wilkes.py
"""
from math import radians, sin

import swisseph as swe

from showers_over_warships import altaz, moon

WATCHES = [  # ship, date, hours, longitude, latitude, showers, meteors, hours watched
    ("Vincennes", 1838, 10, 18, (2, 3, 4, 5), -20.6, 6.7, {"Orionids": (94, 16)}, 30, .5),
    ("Vincennes", 1838, 11, 13, (0, 2, 3, 4, 5, 21, 22), -24.2, -5.8, {"Leonids": (153, 22)}, 0, 1),
    ("Vincennes", 1838, 11, 14, (0, 1, 2, 3, 4, 5), -25.5, -7.5, {"Leonids": (153, 22)}, 0, 1),
    ("Vincennes", 1839, 8, 8, (2, 23), -125.6, -18.1, {"Perseids": (43, 57)}, 0, 1),
    ("Vincennes", 1839, 8, 9, (0.5, 2, 3, 4), -127.3, -18.2, {"Perseids": (44, 57)}, 170, 3.5),
    ("Vincennes", 1839, 8, 10, (1, 2, 3, 4), -130, -18.2, {"Perseids": (45, 57.5)}, 105, 3),
    ("Beagle's boats", 1839, 11, 8, (20, 22, 24), 130.5, -15.5,
     {"Northern Taurids": (53, 21), "Southern Taurids": (47, 14)}, 0, 1),
    ("HMS Erebus", 1841, 8, 9, (20.33, 22, 23, 24), 165.3, -33.7,
     {"Perseids": (44, 57.5), "Southern Delta Aquariids": (348, -14)}, 15, 1),
]

if __name__ == "__main__":
    for ship, y, m, d, hours, lon, lat, showers, count, length in WATCHES:
        for h in hours:
            t = swe.julday(y, m, d, h - lon / 15)
            sun = swe.calc_ut(t, swe.SUN, swe.FLG_MOSEPH | swe.FLG_J2000 | swe.FLG_NONUT)[0][0]
            text = f"{ship} {y}-{m}-{d} {h} h: Sun {sun:.2f}"
            for name, (ra, dec) in showers.items():
                alt, az = altaz(y, m, d, h, lon, lat, ra, dec)
                text += f"; {name} {alt} high, azimuth {az}"
                if count and alt > 0:
                    text += f", {count / length:.0f} an hour = {count / length / sin(radians(alt)):.0f} overhead"
            print(text + "; Moon %s, lit %s" % moon(y, m, d, h, lon, lat))
