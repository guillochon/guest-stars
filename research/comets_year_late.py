"""Were the "comets" of July 1458 and January 1473 those of June 1457 and January 1472, entered a year late?

Places in the sky from the orbits that JPL's Small-Body Database gives (both by Celoria, from Toscanelli's drawings of 1457
and 1472): parabolas, no planets' pull. Longitudes and declinations are for the equinox of the date, days are Julian.
See finding 279.

Needs: pip install pyswisseph
Run:   python research/comets_year_late.py        (about a second)
"""
import math

import swisseph as swe

K = 0.01720209895
ORBITS = {  # q (AU), inclination, node, argument of perihelion (J2000), day of perihelion
    "C/1457 L1": (0.76991, 7.335, 187.551, 183.281, 2253446.605),
    "C/1471 Y1": (0.48589, 170.866, 292.873, 245.728, 2258765.939),
}


def place(orbit, jd):
    """Longitude, latitude, right ascension, declination, elongation (+ evening, - morning)."""
    q, i, node, w, t = orbit
    i, node, w = map(math.radians, (i, node, w))
    m = 1.5 * K * (jd - t) / math.sqrt(2 * q ** 3)
    y = (m + math.sqrt(m * m + 1)) ** (1 / 3)
    v = 2 * math.atan(y - 1 / y)
    r, u = q * (1 + math.tan(v / 2) ** 2), w + v
    comet = (r * (math.cos(node) * math.cos(u) - math.sin(node) * math.sin(u) * math.cos(i)),
             r * (math.sin(node) * math.cos(u) + math.cos(node) * math.sin(u) * math.cos(i)), r * math.sin(u) * math.sin(i))
    sun = swe.calc(jd, swe.SUN, swe.FLG_MOSEPH | swe.FLG_J2000 | swe.FLG_XYZ | swe.FLG_NONUT)[0]
    a, b, c = (p + s for p, s in zip(comet, sun))
    lon = (math.degrees(math.atan2(b, a)) - (2451545 - jd) / 365.25 * 50.29 / 3600) % 360
    lat = math.degrees(math.asin(c / math.dist((0, 0, 0), (a, b, c))))
    ra, dec, _ = swe.cotrans((lon, lat, 1), -23.5)
    return lon, lat, ra, dec, (lon - swe.calc(jd, swe.SUN, swe.FLG_MOSEPH)[0][0] + 180) % 360 - 180


if __name__ == "__main__":
    for name, days in (("C/1457 L1", [(1457, 6, 15), (1457, 6, 25)] + [(1457, 7, d) for d in range(1, 32, 2)]),
                       ("C/1471 Y1", [(1472, 1, d) for d in (6, 17, 20, 21, 22, 23, 24, 25, 27, 31)] + [(1472, 2, 8), (1472, 2, 18), (1472, 3, 1)])):
        print(name)
        for d in days:
            lon, lat, ra, dec, el = place(ORBITS[name], swe.julday(*d, 18, swe.JUL_CAL))
            print("  %d-%02d-%02d  longitude %5.1f (%s) latitude %5.1f | RA %5.1f Dec %+5.1f | %s" % (
                *d, lon, "Ari Tau Gem Can Leo Vir Lib Sco Sgr Cap Aqr Psc".split()[int(lon // 30)], lat, ra, dec, "evening" if el > 0 else "morning"))
