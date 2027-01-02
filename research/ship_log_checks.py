"""Checks on sights that ships' crews wrote down: the Moon, Venus and the turn of the Sun's disk.

1. Sarmiento de Gamboa, Strait of Magellan, 7 Feb 1580 (Julian): a round red thing "like a shield" rose in the SE by S
   and "became like a half moon". Where was the Moon?
2. Joao de Castro, island off Sinai, 30 Apr 1541 (Julian): a ray of fire ran from below the Moon to the horizon.
3. Anson's Centurion on the way to the Cape: the comet of 1744 was 26 deg 50' from Venus.
4. The Dutch on the way back from Edo, 10 and 11 May 1731: a dark ball on the Sun at sunset and after sunrise. By how much
   does the Sun's disk turn for an onlooker between the two?

Run: uv run --no-project --with pyswisseph python research/ship_log_checks.py
"""
from math import acos, asin, atan2, cos, degrees, radians, sin, sqrt, tan

import swisseph as sw

import comets_company_journals  # noqa: F401  (adds the orbit of C/1743 X1)
import comets_dutch_indies as orbits
from comet_timor_1682 import sun

F = sw.FLG_MOSEPH


def altaz(t, body, lat, lon):
    p = sw.calc_ut(t, body, F)[0]
    a = sw.azalt(t, sw.ECL2HOR, (lon, lat, 0), 0, 10, p[:3])
    return (a[0] + 180) % 360, a[1]


def moon(name, y, m, d, hours, lat, lon):
    print(name)
    for h in hours:
        t = sw.julday(y, m, d, h - lon / 15, sw.JUL_CAL)
        s, a = altaz(t, sw.SUN, lat, lon), altaz(t, sw.MOON, lat, lon)
        print("  %5.2f h  Sun alt %6.1f | Moon az %5.1f alt %6.1f, lit %.2f" % (h, s[1], *a, sw.pheno_ut(t, sw.MOON, F)[1]))


def comet(name, t):
    lon, dist = sun(t)
    pr = (t - 2451545) / 36525 * 1.39697
    _, p = orbits.place(name, t)
    v = p[0] + dist * cos(radians(lon - pr)), p[1] + dist * sin(radians(lon - pr)), p[2]
    return degrees(atan2(v[1], v[0])) + pr, degrees(asin(v[2] / sqrt(sum(k * k for k in v))))


def apart(a, b, c, d):
    a, b, c, d = map(radians, (a, b, c, d))
    return degrees(acos(sin(b) * sin(d) + cos(b) * cos(d) * cos(a - c)))


def centurion():
    print("Centurion, 1744 (new calendar): comet to Venus; the journal gives 26 deg 50'")
    for d in range(4, 23):
        t = sw.julday(1744, 3, d, 4.75 - 45 / 15)
        print("  %2d Mar  %.1f" % (d, apart(*comet("C/1743 X1", t), *sw.calc_ut(t, sw.VENUS, F)[0][:2])))


def parallactic(t, lat, lon):
    """Angle at the Sun from the direction of the zenith to celestial north, in degrees (west positive)."""
    ra, dec = sw.calc_ut(t, sw.SUN, F | sw.FLG_EQUATORIAL)[0][:2]
    h = radians(sw.sidtime(t) * 15 + lon - ra)
    return degrees(atan2(sin(h), tan(radians(lat)) * cos(radians(dec)) - sin(radians(dec)) * cos(h)))


def japan():
    lat, lon = 34.4, 133.4
    print("Inland Sea of Japan, 1731")
    for d, h in ((10, 18.4), (11, 5.9)):
        t = sw.julday(1731, 5, d, h - lon / 15)
        az, alt = altaz(t, sw.SUN, lat, lon)
        print("  %d May %.1f h  Sun az %.0f alt %.1f, parallactic angle %.0f" % (d, h, az, alt, parallactic(t, lat, lon)))


if __name__ == "__main__":
    moon("Sarmiento, Puerto Angosto, 7 Feb 1580", 1580, 2, 7, (19.45, 20.5, 21, 21.25, 21.5, 22), -53.22, -73.36)
    moon("Castro, island near Shadwan, 30 Apr 1541", 1541, 4, 30, (18.5, 19, 19.5, 20), 27.1, 34.0)
    centurion()
    japan()
