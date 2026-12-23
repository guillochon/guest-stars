"""Where the ten comets of Hasegawa (2002, PASJ 54, 1091, Table 2) stood, from his parabolic orbits (J2000.0, Julian dates before 1582).

Prints the place in the sky and the distance from the Sun on the dates of the records in data/timeline.csv, to see which row each
orbit belongs to. Two-body motion and a low-precision Sun: good to about a degree unless the comet is very near the Earth.
The table reached us as flattened text; check() confirms the columns with his own latitudes of perihelion.
"""
import math

D = math.pi / 180
# year: perihelion (month, day), q (AU), argument, node, inclination, latitude of perihelion as printed
ORBITS = {
    126: ((5, 3), 0.27, 295, 33, 27, -24), 839: ((1, 30), 0.29, 275, 122, 101, -78),
    893: ((4, 12), 0.79, 39, 148, 7, 5), 1005: ((9, 12), 0.89, 110, 242, 15, 15),
    1266: ((1, 26), 0.72, 5, 166, 162, 2), 1273: ((3, 10), 0.70, 8, 143, 6, 1),
    1362: ((7, 6), 1.09, 86, 17, 150, 29), 1430: ((12, 10), 0.97, 218, 242, 15, -9),
    1495: ((2, 26), 0.38, 108, 231, 48, 45), 1554: ((7, 24), 0.71, 191, 147, 17, -3),
}
DATES = {
    126: [(3, 13), (3, 23)], 839: [(2, 7), (3, 12), (4, 14)], 893: [(5, 6), (5, 20), (6, 1)], 1005: [(10, 4), (10, 14)],
    1266: [(1, 10), (1, 18), (1, 22), (1, 26), (1, 30), (2, 5), (2, 12)], 1273: [(2, 17), (4, 9), (4, 20), (4, 30)],
    1362: [(3, 5), (4, 25), (6, 29), (8, 2)], 1430: [(9, 9), (11, 14), (11, 22)], 1495: [(1, 7), (3, 20)],
    1554: [(6, 23), (7, 11), (7, 19)],
}


def jd(y, m, d):
    if m < 3:
        y, m = y - 1, m + 12
    return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d - 1524.5


def check():
    for y, (_, _, w, _, i, lat) in ORBITS.items():
        b = math.asin(math.sin(w * D) * math.sin(i * D)) / D
        assert abs(b - lat) < 2, (y, b, lat)


def sun(t):
    n = t - 2451545
    g = (357.528 + 0.9856003 * n) * D
    lon = 280.460 + 0.9856474 * n + 1.915 * math.sin(g) + 0.02 * math.sin(2 * g) - 1.397 * n / 36525
    return lon % 360, 1.00014 - 0.01671 * math.cos(g)


def place(y, t):
    peri, q, w, node, inc, _ = ORBITS[y]
    b = 0.01720209895 * 1.5 / math.sqrt(2) * (t - jd(y, *peri)) / q ** 1.5
    c = (b + math.sqrt(b * b + 1)) ** (1 / 3)
    s = c - 1 / c
    r, u, o, i = q * (1 + s * s), 2 * math.atan(s) + w * D, node * D, inc * D
    lon, dist = sun(t)
    x = r * (math.cos(o) * math.cos(u) - math.sin(o) * math.sin(u) * math.cos(i)) + dist * math.cos(lon * D)
    yy = r * (math.sin(o) * math.cos(u) + math.cos(o) * math.sin(u) * math.cos(i)) + dist * math.sin(lon * D)
    z = r * math.sin(u) * math.sin(i)
    delta = math.sqrt(x * x + yy * yy + z * z)
    el, eb, e = math.atan2(yy, x), math.asin(z / delta), 23.439 * D
    ra = math.atan2(math.sin(el) * math.cos(e) - math.tan(eb) * math.sin(e), math.cos(el)) / D % 360 / 15
    dec = math.asin(math.sin(eb) * math.cos(e) + math.cos(eb) * math.sin(e) * math.sin(el)) / D
    return ra, dec, (el / D - lon + 180) % 360 - 180, delta


if __name__ == "__main__":
    check()
    for y, days in DATES.items():
        for d in days:
            print("%d %2d/%2d  RA %4.1fh  dec %+3.0f  %+4.0f deg in longitude from the Sun  %.2f AU" % (y, *d, *place(y, jd(y, *d))))
