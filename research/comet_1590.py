"""Finding 284: where the comet of 1590 stood in the sky of Yunnan before Tycho Brahe found it on 5 March.

Hind's orbit of C/1590 E1 (JPL Small-Body Database) rests on Tycho's measurements of 5 to 16 March. A random walk collects orbits
that stay within a quarter of a degree of it on four of those days, and the table gives the spread of their places in February.

Run: PYTHONPATH=src uv run --no-project --with pyswisseph python research/comet_1590.py
"""
import math, random

import swisseph as swe

from moon_and_sun import F, altaz, day, night, of_date, phase

HIND = (2301834.027, .56773, 150.451, 171.342, 307.671)  # perihelion time and distance, inclination, node, argument (J2000)
KUNMING = 25.0, 102.7


def place(j, orbit):
    """Right ascension and declination (J2000) and distance from the Sun in the sky, for a parabola."""
    t, q, *angles = orbit
    i, node, w = map(math.radians, angles)
    m = 3 * 0.01720209895 / math.sqrt(2) / q ** 1.5 * (j - t)
    y = (m / 2 + math.sqrt(m * m / 4 + 1)) ** (1 / 3)
    s = y - 1 / y
    r, u = q * (1 + s * s), w + 2 * math.atan(s)
    c = (r * (math.cos(node) * math.cos(u) - math.sin(node) * math.sin(u) * math.cos(i)),
         r * (math.sin(node) * math.cos(u) + math.cos(node) * math.sin(u) * math.cos(i)), r * math.sin(u) * math.sin(i))
    sun = swe.calc_ut(j, swe.SUN, F | swe.FLG_XYZ | swe.FLG_J2000)[0][:3]
    g = [a + b for a, b in zip(c, sun)]
    d = math.dist(g, (0, 0, 0))
    ra, dec, _ = swe.cotrans((math.degrees(math.atan2(g[1], g[0])) % 360, math.degrees(math.asin(g[2] / d)), 1), -23.4393)
    return ra, dec, math.degrees(math.acos(sum(a * b for a, b in zip(g, sun)) / d / math.dist(sun, (0, 0, 0))))


def apart(a, b):
    r1, d1, r2, d2 = map(math.radians, (*a[:2], *b[:2]))
    return math.degrees(math.acos(min(1, math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(r1 - r2))))


if __name__ == "__main__":
    random.seed(1)
    seen = [day(1590, 3, d, 19) for d in (5, 8, 12, 16)]
    goal = [place(j, HIND) for j in seen]
    orbits = [HIND]
    for _ in range(60000):
        new = tuple(c + random.gauss(0, s) for c, s in zip(orbits[-1], (.15, .004, .3, .3, .4)))
        if new[1] > .1 and all(apart(place(j, new), p) < .25 for j, p in zip(seen, goal)):
            orbits.append(new)
    print(len(orbits), "orbits")
    for m, d in ((2, 1), (2, 5), (2, 10), (2, 15), (2, 20), (2, 24), (2, 27), (3, 3), (3, 5)):
        rows = []
        for o in orbits[::max(1, len(orbits) // 150)]:
            ra, dec, sun = place(day(1590, m, d, -1), o)
            dark = night(day(1590, m, d) - 1, *KUNMING)
            sky = [altaz(t, *KUNMING, *of_date(ra, dec, day(1590, m, d))) for t in dark]
            rows.append((*sky[-1], sky[0][0], sun))
        lo, hi = map(min, zip(*rows)), map(max, zip(*rows))
        print(f"{m}/{d}", *(f"{n} {a:.0f} to {b:.0f}" for n, a, b in zip(("dawn height", "bearing", "| dusk height", "| from the Sun"), lo, hi)), f"| Moon {phase(day(1590, m, d)):.0f} d")
