"""What the Moon hid over Kyoto and Edo in the entries of Ota Nanpo's list, and the planets behind three other records.

Needs pyswisseph (Moshier mode; star places from the catalog values below). Times are local mean solar times.
"""
import math

import swisseph as swe

EDO, KYOTO, FLAG = (139.75, 35.68), (135.77, 35.01), swe.FLG_MOSEPH | swe.FLG_TOPOCTR | swe.FLG_EQUATORIAL
# J2000 right ascension and declination in degrees, proper motion in arcseconds a year
STARS = {"Antares": (247.3519, -26.4320, -0.012, -0.023), "Aldebaran": (68.9802, 16.5093, 0.063, -0.189)}


def sep(a, b):
    r = math.radians
    c = math.sin(r(a[1])) * math.sin(r(b[1])) + math.cos(r(a[1])) * math.cos(r(b[1])) * math.cos(r(a[0] - b[0]))
    return math.degrees(math.acos(max(-1, min(1, c))))


def star(name, t):
    """Place at the date: proper motion and precession (Meeus, ch. 21), nutation and aberration left out (under 0.01 degrees)."""
    ra, de, pa, pd = STARS[name]
    n = (t - 2451545) / 365.25
    ra, de, T, r = ra + pa * n / 3600 / math.cos(math.radians(de)), de + pd * n / 3600, n / 100, math.radians
    ze, z, th = ((x * T + y * T * T + w * T ** 3) / 3600 for x, y, w in ((2306.2181, .30188, .017998), (2306.2181, 1.09468, .018203), (2004.3109, -.42665, -.041833)))
    a = math.cos(r(de)) * math.sin(r(ra + ze))
    b = math.cos(r(th)) * math.cos(r(de)) * math.cos(r(ra + ze)) - math.sin(r(th)) * math.sin(r(de))
    c = math.sin(r(th)) * math.cos(r(de)) * math.cos(r(ra + ze)) + math.cos(r(th)) * math.sin(r(de))
    return (math.degrees(math.atan2(a, b)) + z) % 360, math.degrees(math.asin(c))


def altitude(eq, t, lon, lat):
    h = math.radians(swe.sidtime(t) * 15 + lon - eq[0])
    d, f = math.radians(eq[1]), math.radians(lat)
    return math.degrees(math.asin(math.sin(d) * math.sin(f) + math.cos(d) * math.cos(f) * math.cos(h)))


def clock(h):
    return f"{int(h) % 24:02d}:{int(h % 1 * 60):02d}"


if __name__ == "__main__":
    for y, m, d, body in ((1637, 8, 27, "Antares"), (1737, 2, 3, swe.VENUS), (1737, 2, 9, "Aldebaran"), (1739, 12, 17, swe.SATURN),
                          (1770, 7, 5, swe.JUPITER), (1795, 8, 27, swe.JUPITER)):
        for place, (lon, lat) in (("Edo", EDO), ("Kyoto", KYOTO)):
            swe.set_topo(lon, lat, 0)
            rows = []
            for k in range(0, 600, 2):
                h = 17 + k / 60
                t = swe.julday(y, m, d, 0) + (h - lon / 15) / 24
                moon = swe.calc_ut(t, swe.MOON, FLAG)[0]
                b = star(body, t) if isinstance(body, str) else swe.calc_ut(t, body, FLAG)[0]
                sun = swe.calc_ut(t, swe.SUN, FLAG)[0]
                rows.append((h, sep(moon, b), math.degrees(math.asin(1737.4 / (moon[2] * 149597870.7))), altitude(b, t, lon, lat), altitude(sun, t, lon, lat)))
            best = min(rows, key=lambda q: q[1])
            hid = [q for q in rows if q[1] < q[2]]
            print(y, m, d, body if isinstance(body, str) else swe.get_planet_name(body), place, f"closest {best[1]:.2f} at {clock(best[0])}",
                  *(f"hidden {clock(q[0])} (altitude {q[3]:.0f}, Sun {q[4]:.0f})" for q in (hid[0], hid[-1])) if hid else ["not hidden"])
    for what, y, m, d, h, lon, lat in (("Kyoto, dusk", 1622, 9, 7, 19, *KYOTO), ("Osaka, 4 a.m.", 1797, 6, 10, 4, 135.5, 34.69), ("Vienna, noon", 1654, 6, 17, 12, 16.37, 48.21), ("Vienna, noon", 1654, 7, 9, 12, 16.37, 48.21), ("Grossenhain, noon", 1572, 8, 15, 12, 13.53, 51.29)):
        t = swe.julday(y, m, d, h - lon / 15, swe.JUL_CAL if y < 1582 else swe.GREG_CAL)
        swe.set_topo(lon, lat, 0)
        sun = swe.calc_ut(t, swe.SUN, FLAG)[0]
        print(what, y, m, d, {swe.get_planet_name(p): (f"alt {altitude(b, t, lon, lat):.0f}", f"mag {swe.pheno_ut(t, p, swe.FLG_MOSEPH)[4]:.1f}", f"{sep(b, sun):.0f} from the Sun")
                              for p in (swe.MERCURY, swe.VENUS, swe.MARS, swe.JUPITER, swe.SATURN) for b in [swe.calc_ut(t, p, FLAG)[0]]})
