"""Where was the fireball of 5 December 1896 over German East Africa, and is the fireball of Moshi the same?

Hans Maurer (Aus dem Archiv der Deutschen Seewarte 24 (1901), no. 3, p. 33) gives directions from three places for 1896, and prints
5 December 1895 for a fireball at Moshi "at the same time", half past six. The script crosses the directions, finds the height from
the 30 degrees at which the fireball burst over Dar es Salaam, and checks when the Sun set on the trail.

Run: uv run --no-project --with pyswisseph python research/fireball_1896_east_africa.py
"""
import math
from itertools import combinations

import swisseph as swe

R = 6371.0
SITES = {"Dar es Salaam": (-6.82, 39.29, 225), "Bagamoyo": (-6.44, 38.90, 225), "Pangani": (-5.43, 38.98, 202.5),
         "Moshi": (-3.35, 37.34, 180)}


def vec(lat, lon):
    la, lo = math.radians(lat), math.radians(lon)
    return (math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def unit(a):
    n = math.sqrt(sum(x * x for x in a))
    return tuple(x / n for x in a)


def plane(lat, lon, az):
    """Normal of the great circle that leaves a place in the direction az."""
    la, lo, z = math.radians(lat), math.radians(lon), math.radians(az)
    north = (-math.sin(la) * math.cos(lo), -math.sin(la) * math.sin(lo), math.cos(la))
    east = (-math.sin(lo), math.cos(lo), 0)
    return cross(vec(lat, lon), tuple(math.cos(z) * n + math.sin(z) * e for n, e in zip(north, east)))


def distance(a, b):
    """Kilometers along the ground between two places given as vectors."""
    return R * math.acos(max(-1, min(1, sum(x * y for x, y in zip(a, b)))))


def height(d, alt):
    """Height in kilometers of a point over the ground at distance d that is seen at altitude alt."""
    g, e = d / R, math.radians(alt)
    return R * (math.cos(e) / math.cos(e + g) - 1)


def main():
    dar = vec(*SITES["Dar es Salaam"][:2])
    for (a, pa), (b, pb) in combinations(SITES.items(), 2):
        if {a, b} == {"Dar es Salaam", "Bagamoyo"}:
            continue
        for off in (-11.25, 0, 11.25):
            x = unit(cross(plane(*pa), plane(pb[0], pb[1], pb[2] + off)))
            if sum(p * q for p, q in zip(x, dar)) < 0:
                x = tuple(-c for c in x)
            d = distance(x, dar)
            print(f"{a} x {b} ({pb[2] + off:.1f}): lat {math.degrees(math.asin(x[2])):.1f}, lon {math.degrees(math.atan2(x[1], x[0])):.1f}, "
                  f"{d:.0f} km from Dar es Salaam, height at 30 degrees {height(d, 30):.0f} km")
    lat, lon, _ = SITES["Dar es Salaam"]
    for minutes in (0, 15):
        ut = 18 + (35 + minutes) / 60 - lon / 15
        jd = swe.julday(1896, 12, 5, ut)
        s = swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)[0]
        h = math.radians(swe.sidtime(jd) * 15 + lon - s[0])
        alt = math.degrees(math.asin(math.sin(math.radians(lat)) * math.sin(math.radians(s[1]))
                                     + math.cos(math.radians(lat)) * math.cos(math.radians(s[1])) * math.cos(h)))
        print(f"{18}:{35 + minutes} at Dar es Salaam: Sun at {alt:.1f} degrees, sunlight above {R * (1 / math.cos(math.radians(alt)) - 1):.1f} km")


if __name__ == "__main__":
    main()
