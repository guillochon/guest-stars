"""Which shower did D. W. Barker see from the ship Superb on 28-29 July 1879?

Barker printed the paths of 17 meteors, from star to star, seen from 7 to 10 degrees south in the Atlantic (Monthly Notices 40 (1880),
pp. 364-365), "average from 0 to 4 A.M. 3 in a minute". If they come from one radiant, every path runs away from it on a great circle.
For each point of the sky this counts the paths that do, and compares the count for the Southern Delta Aquariids with chance.

Run: python research/aquariids_1879.py      (seconds)
"""
from math import acos, asin, atan2, cos, degrees, radians, sin
import random

# J2000 places of the beginning and the end (degrees); "tau Eridani" is taken as tau 4, a star "between" two others as their middle
PATHS = [("delta to beta Cephei", 337.3, 58.4, 322.2, 70.6), ("beta-gamma Trianguli to 16 Persei", 33.4, 34.4, 42.6, 38.3),
         ("iota Ceti to Mira", 4.9, -8.8, 34.8, -3.0), ("kappa Fornacis to delta Horologii", 35.6, -23.8, 62.7, -42.0),
         ("kappa Fornacis to eta Horologii", 35.6, -23.8, 39.4, -52.5), ("alpha Doradus to gamma Pictoris", 68.5, -55.0, 87.5, -56.2),
         ("52 Arietis through the Pleiades", 46.4, 25.3, 56.9, 24.1), ("alpha Reticuli to alpha Pictoris", 63.6, -62.5, 102.0, -61.9),
         ("epsilon-tau to nu-54 Eridani", 51.5, -15.6, 69.6, -11.5), ("nu Ceti to tau Eridani", 39.0, 5.6, 49.9, -21.8),
         ("1 Eridani to zeta Phoenicis", 41.3, -18.6, 17.1, -55.2), ("iota to upsilon Eridani", 40.2, -39.9, 66.5, -32.0),
         ("alpha Eridani to alpha Hydri", 24.4, -57.2, 29.7, -61.6), ("41 Arietis to south of the Pleiades", 42.5, 27.3, 56.9, 22.5),
         ("epsilon Sculptoris to alpha Eridani", 26.4, -25.1, 24.4, -57.2), ("delta Phoenicis to phi Eridani", 22.8, -49.1, 34.1, -51.5),
         ("gamma Phoenicis to kappa Eridani", 22.1, -43.3, 36.7, -47.7)]
SHOWERS = {"Southern Delta Aquariids": (339, -16), "Alpha Capricornids": (305, -10), "Piscis Austrinids": (341, -30), "Perseids, 28 July": (29, 54)}


def gap(a, b):
    (r, d), (e, f) = (map(radians, a), map(radians, b))
    return degrees(acos(max(-1, min(1, sin(d) * sin(f) + cos(d) * cos(f) * cos(r - e)))))


def bearing(a, b):
    (r, d), (e, f) = (map(radians, a), map(radians, b))
    return atan2(sin(e - r) * cos(f), cos(d) * sin(f) - sin(d) * cos(f) * cos(e - r))


def miss(path, rad):
    """Distance of the radiant from the path drawn backwards; None when the meteor runs toward it."""
    a, b = path[:2], path[2:]
    t = bearing(a, rad) - bearing(a, b)
    return degrees(asin(abs(sin(t)) * sin(radians(gap(a, rad))))) if cos(t) < 0 else None


def fits(paths, rad, limit=10):
    return sum(m is not None and m < limit for m in (miss(p, rad) for p in paths))


def main():
    paths = [p[1:] for p in PATHS]
    for n, r in SHOWERS.items():
        print(f"{n:26} {fits(paths, r):2} of {len(paths)} paths pass within 10 degrees, {fits(paths, r, 15)} within 15")
    for p in PATHS:
        m = miss(p[1:], SHOWERS["Southern Delta Aquariids"])
        print(f"   {p[0]:38}", "runs toward the radiant" if m is None else f"{m:4.0f}")
    grid = [(r, d) for d in range(-85, 86, 5) for r in range(0, 360, max(5, round(5 / cos(radians(d)))))]
    best = sorted(grid, key=lambda g: -fits(paths, g))[:8]
    print("best places on a grid:", [(g, fits(paths, g)) for g in best])
    random.seed(1)
    mean = sum(fits(paths, g) * cos(radians(g[1])) for g in grid) / sum(cos(radians(g[1])) for g in grid)
    have = fits(paths, SHOWERS["Southern Delta Aquariids"])
    n = hits = 0
    for _ in range(4000):  # the same beginnings and lengths in random directions
        q = []
        for a in paths:
            s, L, t = a[:2], radians(gap(a[:2], a[2:])), random.uniform(0, 6.28318)
            d = asin(sin(radians(s[1])) * cos(L) + cos(radians(s[1])) * sin(L) * cos(t))
            e = radians(s[0]) + atan2(sin(t) * sin(L) * cos(radians(s[1])), cos(L) - sin(radians(s[1])) * sin(d))
            q.append((*s, degrees(e), degrees(d)))
        n += 1
        hits += fits(q, SHOWERS["Southern Delta Aquariids"]) >= have
    print(f"mean over the sky {mean:.1f}; random directions give {have} or more in {hits} of {n} trials")


if __name__ == "__main__":
    main()
