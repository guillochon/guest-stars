"""When Halley's comet could be seen by eye at its unrecorded returns, 1404 to 315 BCE.

Orbits: Yeomans & Kiang 1981, Table 4. Brightness: total magnitude 4 at 1 AU from Sun and Earth, falling as
the inverse fourth power of the distance to the Sun, 0.8 magnitude brighter after perihelion. "Seen" means
brighter than magnitude 4 and above 8 degrees at some moment with the Sun 9 degrees or more below the
horizon, from latitude 34 N. Dates are good to about a week, on top of the error of the
perihelion dates. Check: the same code gives the close pass of 837 at 0.05 AU, against a true 0.03.

Feeds HALLEY_SEEN in src/egs/timeline.py. Run: python research/halley_visibility.py
"""
import math

import numpy as np
from previous_visits import planets

# JD of perihelion; q (AU); e; i, node, argument of perihelion (degrees, B1950)
ORBITS = """1606620.02367 .5874295 .9673085 163.59479 28.83174 86.86997
1578866.86897 .5880489 .9672597 163.59935 28.61248 86.80007
1551414.73879 .5902897 .9671425 163.25878 26.86861 85.23459
1524318.32702 .5917786 .9669379 163.47958 25.13235 83.57805
1496638.00346 .5925521 .9668877 163.46465 24.68328 83.30446
1469421.77922 .5996958 .9660847 163.37513 23.86787 82.70312
1442954.03008 .6016488 .9659486 163.09997 21.67254 80.54155
1416202.80663 .5987312 .9663239 163.29189 19.55356 78.55501
1388819.72029 .5983184 .9663753 163.24715 18.95167 78.15720
1361622.06395 .6020087 .9660066 163.24486 18.33702 77.71511
1334960.16376 .6118822 .9648673 162.93440 17.03099 76.65305
1309149.34467 .6217410 .9635732 162.94390 15.24868 74.99543
1283983.73252 .6289955 .9625705 162.95968 14.66132 74.46894
1259263.89589 .6341965 .9619874 162.84413 14.02581 74.03320
1234416.00585 .6265826 .9630452 162.79898 13.08713 73.22376
1208900.18109 .6203761 .9641090 162.49446 11.71491 71.94040"""
K, EPS, LAT = .01720209895, math.radians(23.4392911), math.radians(34)
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def comet(dt, q, e, i, O, w):
    a = q / (1 - e)
    M = K / a ** 1.5 * dt
    E = np.sign(M) * np.minimum(np.abs(M / (1 - e)), (6 * np.abs(M)) ** (1 / 3))
    for _ in range(60):
        E = E - np.clip((E - e * np.sin(E) - M) / (1 - e * np.cos(E)), -.5, .5)
    x, y = a * (np.cos(E) - e), a * np.sqrt(1 - e * e) * np.sin(E)
    i, O, w = map(math.radians, (i, O + .6985, w))  # to J2000
    c, s = np.cos(w) * x - np.sin(w) * y, np.sin(w) * x + np.cos(w) * y
    return np.stack([np.cos(O) * c - np.sin(O) * np.cos(i) * s, np.sin(O) * c + np.cos(O) * np.cos(i) * s, np.sin(i) * s], -1)


def of_date(v, jd):
    """RA and declination, in radians, for the equator of the date (precession along the ecliptic only)."""
    p = math.radians(1.39697 * (jd - 2451545) / 36525)
    x, y = v[:, 0] * math.cos(p) - v[:, 1] * math.sin(p), v[:, 0] * math.sin(p) + v[:, 1] * math.cos(p)
    Y, Z = y * math.cos(EPS) - v[:, 2] * math.sin(EPS), y * math.sin(EPS) + v[:, 2] * math.cos(EPS)
    return np.arctan2(Y, x), np.arctan2(Z, np.hypot(x, Y))


def calendar(jd):
    b = int(jd + .5) + 1524
    c = int((b - 122.1) / 365.25)
    e = int((b - int(365.25 * c)) / 30.6001)
    m = e - 1 if e < 14 else e - 13
    y = c - 4716 if m > 2 else c - 4715
    return f"{b - int(365.25 * c) - int(30.6001 * e)} {MONTHS[m - 1]} {1 - y if y < 1 else y} {'BCE' if y < 1 else 'CE'}"


def report(line):
    T, *el = map(float, line.split())
    t = T + np.arange(-150, 200, 1.)
    c, earth = comet(t - T, *el), np.array([planets(x)[2] for x in t])
    g = c - earth
    D, r = np.linalg.norm(g, axis=1), np.linalg.norm(c, axis=1)
    mag = 4 + 5 * np.log10(D) + 10 * np.log10(r) - np.where(t > T, .8, 0)
    ra, dec = of_date(g, T)
    ras, des = of_date(-earth, T)
    dusk = np.arccos(np.clip((math.sin(math.radians(-9)) - math.sin(LAT) * np.sin(des)) / (math.cos(LAT) * np.cos(des)), -1, 1))
    hour = ras + dusk + np.linspace(0, 1, 13)[:, None] * (2 * np.pi - 2 * dusk) - ra
    alt = np.degrees(np.arcsin(math.sin(LAT) * np.sin(dec) + math.cos(LAT) * np.cos(dec) * np.cos(hour))).max(0)
    ok, k = (mag < 4) & (alt > 8), D.argmin()
    best = np.where(ok, mag, 99).argmin()
    print(f"{calendar(T):>12s} | nearest {D[k]:.2f} AU, {calendar(t[k])} | seen {calendar(t[ok][0])} to {calendar(t[ok][-1])}, "
          f"best {mag[best]:.1f} on {calendar(t[best])}")


if __name__ == "__main__":
    for row in ORBITS.splitlines():
        report(row)
