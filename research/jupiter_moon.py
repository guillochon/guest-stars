"""Jupiter and the Moon over Kyoto on 18 May 1437 and over Naha on 24 April 1744, and the planets of summer 1744.

Needs pyswisseph (Moshier mode). Times are local mean solar times.
"""
import math

import swisseph as swe


def gap(t, lon, lat):
    """Distance of Jupiter from the Moon's center, and the Moon's radius, in degrees, seen from the place."""
    swe.set_topo(lon, lat, 0)
    a, b = (swe.calc_ut(t, p, swe.FLG_MOSEPH | swe.FLG_TOPOCTR)[0] for p in (swe.MOON, swe.JUPITER))
    r = math.radians
    d = math.acos(math.sin(r(a[1])) * math.sin(r(b[1])) + math.cos(r(a[1])) * math.cos(r(b[1])) * math.cos(r(a[0] - b[0])))
    return math.degrees(d), math.degrees(math.asin(1737.4 / (a[2] * 149597870.7)))


for name, y, m, d, cal, lon, lat in (("Kyoto", 1437, 5, 18, swe.JUL_CAL, 135.77, 35.01), ("Naha", 1744, 4, 24, swe.GREG_CAL, 127.68, 26.21)):
    rows = [(18 + k / 60, *gap(swe.julday(y, m, d, 18 + k / 60 - lon / 15, cal), lon, lat)) for k in range(420)]
    hidden = [h for h, s, r in rows if s < r]
    print(name, y, "closest at %.2f h: %.3f degrees, Moon's radius %.3f" % min(rows, key=lambda q: q[1]),
          "hidden %.2f-%.2f h" % (hidden[0], hidden[-1]) if hidden else "not hidden")
for m, d in ((7, 10), (7, 25), (8, 7)):
    t = swe.julday(1744, m, d, 12)
    print(f"1744-{m}-{d}, longitudes (Scorpius is near 240-260):", {swe.get_planet_name(p): round(swe.calc_ut(t, p, swe.FLG_MOSEPH)[0][0]) for p in (0, 2, 3, 4, 5, 6)})
