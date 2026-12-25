"""Was the "star in the Sun" of Strom (2002, A&A 387, L17, table 1) Venus? 2026-12-25.
Also two stars by day outside China: the birth of Charles II (London, 29 May 1630 old style) and Broughty Ferry in 1882.

The test is that of finding 53 (research/day_stars.py): Venus at least 25 degrees from the Sun and at magnitude -4.15 or brighter.
Needs pyswisseph. Run: python research/strom_venus.py   (a few seconds). Noon, local mean time of the province.
"""
from math import comb

import swisseph as swe

F = swe.FLG_MOSEPH
DAYS = {"1625 Sep 2": (1625, 9, 2, 120), "1630 Aug 5": (1630, 8, 5, 117), "1647 Jul 28": (1647, 7, 28, 117),
        "1665 Aug 27": (1665, 8, 27, 114), "1839 Aug 14": (1839, 8, 14, 113), "1865 Jul 18": (1865, 7, 18, 119),
        "London, 1630 Jun 8": (1630, 6, 8, 0), "Broughty Ferry, 1882 Dec 21": (1882, 12, 21, -3)}
MONTHS = {"15 Mar-Apr": ((15, 3, 10), (15, 4, 7)), "1539": ((1539, 7, 15), (1539, 8, 13)), "1564": ((1564, 8, 7), (1564, 9, 4)),
          "1643": ((1643, 6, 16), (1643, 7, 15)), "1644": ((1644, 3, 9), (1644, 4, 6)), "1792": ((1792, 4, 21), (1792, 5, 20))}


def venus(jd):
    p = swe.pheno_ut(jd, swe.VENUS, F)
    side = (swe.calc_ut(jd, swe.VENUS, F)[0][0] - swe.calc_ut(jd, swe.SUN, F)[0][0]) % 360 < 180
    return p[2], p[4], "east" if side else "west"


def jul(y, m, d, h=12.0):
    return swe.julday(y, m, d, h, swe.GREG_CAL if (y, m, d) > (1582, 10, 14) else swe.JUL_CAL)


ok = []
for k, (y, m, d, lon) in DAYS.items():
    e, v, s = venus(jul(y, m, d, 12 - lon / 15))
    hit = e >= 25 and v <= -4.15
    ok += [hit] if lon > 0 else []  # only Strom's Chinese records
    print("%-28s Venus %5.2f, %4.1f deg %s of the Sun  %s" % (k, v, e, s, "passes" if hit else "fails"))
for h in (8, 10, 12, 14):
    j = jul(1630, 6, 8, h)
    az, alt, _ = swe.azalt(j, swe.ECL2HOR, (-0.1, 51.5, 0), 1010, 10, swe.calc_ut(j, swe.VENUS, F)[0][:3])
    print("London, 8 June 1630, %2d h: Venus %.0f deg high at azimuth %.0f" % (h, alt, (az + 180) % 360))
for k, (a, b) in MONTHS.items():
    (e1, v1, s), (e2, v2, _) = venus(jul(*a)), venus(jul(*b))
    print("%-28s Venus %5.2f to %5.2f, %4.1f to %4.1f deg %s" % (k, v1, v2, e1, e2, s))
for a, b, months in ((1600, 1900, range(1, 13)), (1600, 1900, (7, 8, 9))):
    n = [(e >= 25 and v <= -4.15) for j in range(int(jul(a, 1, 1)), int(jul(b, 1, 1)), 3) if swe.revjul(j)[1] in months for e, v, _ in [venus(j)]]
    p, k, N = sum(n) / len(n), sum(ok), len(ok)
    print("%d-%d, months %s: the test holds on %.0f%% of days; %d of %d by chance %.1f%%" % (
        a, b, list(months), 100 * p, k, N, 100 * sum(comb(N, i) * p**i * (1 - p) ** (N - i) for i in range(k, N + 1))))
