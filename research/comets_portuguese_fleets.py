"""Three sky signs over Portuguese fleets against the East Asian records of the same days (Julian calendar throughout).

1. Couto, Decada 4, book 5, ch. 5: off Bombay in the night before Ash Wednesday (10 February 1529) a white, shining sign like a broad
   sword ran from northwest to southeast, its point toward Diu. China, 24 and 26 January 1529: a long pale light from Kui and Lou
   past Zi and Shen (Andromeda and Aries to Orion). Where did those stars stand over Bombay, hour by hour?
2. Barros, Decada 1, book 5, ch. 2: between Brazil and the Cape of Good Hope a great comet with a ray, seen from 12 May 1500 for eight
   days on the side of the Cape (east). China: from 8 May 1500 above Leibizhen, then between Yingshi and Dongbi.
3. Barros, Decada 2, book 8, ch. 2: a red cross on the side of the sunset, southern Red Sea, May 1513. Where was the Southern Cross?

Run: uv run -q --no-project --with pyswisseph python research/comets_portuguese_fleets.py
"""
from math import asin, atan2, cos, degrees, radians, sin

import swisseph as s

STARS = {"beta And (Kui)": (17.433, 35.621), "beta Ari (Lou)": (28.660, 20.808), "alpha Ari (Lou)": (31.793, 23.462), "lambda Ori (Zi)": (83.784, 9.934),
         "epsilon Ori (Shen)": (84.053, -1.202), "zeta Cap (Leibizhen)": (321.667, -22.411), "sigma Aqr (Leibizhen)": (337.66, -10.678),
         "delta Aqr (Leibizhen)": (343.66, -15.82),
         "alpha Peg (Yingshi)": (346.190, 15.205), "gamma Peg (Dongbi)": (3.309, 15.184), "alpha Cru": (186.650, -63.099), "gamma Cru": (187.791, -57.113)}


def of_date(ra, de, t):
    T = (t - 2451545) / 36525
    z = radians((2306.2181 * T + .30188 * T * T) / 3600)
    zz = radians((2306.2181 * T + 1.09468 * T * T) / 3600)
    th = radians((2004.3109 * T - .42665 * T * T) / 3600)
    a, d = radians(ra), radians(de)
    x = cos(d) * sin(a + z)
    y = cos(th) * cos(d) * cos(a + z) - sin(th) * sin(d)
    return degrees(atan2(x, y) + zz) % 360, degrees(asin(sin(th) * cos(d) * cos(a + z) + cos(th) * sin(d)))


def horizon(ra, de, t, lat, lon):
    h = radians(s.sidtime(t) * 15 + lon - ra)
    d, p = radians(de), radians(lat)
    alt = asin(sin(p) * sin(d) + cos(p) * cos(d) * cos(h))
    return degrees(alt), degrees(atan2(-cos(d) * sin(h), sin(d) * cos(p) - cos(d) * cos(h) * sin(p))) % 360


def show(y, m, d, hours, lat, lon, names, title):
    print(title)
    for h in hours:
        t = s.julday(y, m, d, h - lon / 15, s.JUL_CAL)
        sun = s.calc_ut(t, 0, s.FLG_MOSEPH | s.FLG_EQUATORIAL)[0]
        moon = s.calc_ut(t, 1, s.FLG_MOSEPH | s.FLG_EQUATORIAL)[0]
        line = "  ".join("%s %.0f/%.0f" % (n, *horizon(*of_date(*STARS[n], t), t, lat, lon)) for n in names)
        print(" %04.1f h (height/azimuth): %s  Sun %.0f/%.0f Moon %.0f/%.0f" % (h, line, *horizon(sun[0], sun[1], t, lat, lon), *horizon(moon[0], moon[1], t, lat, lon)))


if __name__ == "__main__":
    kui = [n for n in STARS if "Kui" in n or "Lou" in n or "Zi" in n or "Shen" in n]
    show(1529, 2, 9, (18.5, 19, 20, 21, 22, 23), 18.9, 72.8, kui, "Bombay, 9 February 1529 (eve of Ash Wednesday)")
    show(1500, 5, 13, (0, 1, 2, 4, 5, 6), -30, -25, [n for n in STARS if "Leib" in n or "Ying" in n or "Dongbi" in n], "South Atlantic, 30 S 25 W, night of 12-13 May 1500")
    show(1513, 5, 20, (18.5, 19, 20, 21, 22, 24), 15.1, 42.2, ["alpha Cru", "gamma Cru"], "Southern Red Sea, 20 May 1513")
