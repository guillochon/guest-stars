"""Planets near the Moon, for four records of a star that touched or pierced it (154, 299, 642 and 1580).

For each record: every meeting of the Moon with a planet, within 5 degrees and with the Moon up in a dark sky, in the days around it.
Julian dates. Seen from the place of the record. Needs pyswisseph.

Run:   python research/moon_meetings.py        (about 5 seconds)
"""
import math

import swisseph as swe

F = swe.FLG_MOSEPH | swe.FLG_TOPOCTR | swe.FLG_EQUATORIAL
PLANETS = {"Mercury": swe.MERCURY, "Venus": swe.VENUS, "Mars": swe.MARS, "Jupiter": swe.JUPITER, "Saturn": swe.SATURN}
CASES = [("154, Goguryeo", (126.2, 41.1), (154, 1, 1), 32), ("299, Goguryeo", (126.2, 41.1), (299, 10, 8), 40),
         ("642, Asuka", (135.8, 34.5), (642, 8, 5), 8), ("1580, Kyoto", (135.8, 35.0), (1580, 7, 26), 1),
         ("1580, Hirosaki", (140.5, 40.6), (1580, 7, 26), 1)]


def separation(a, b):
    r = math.radians
    c = math.sin(r(a[1])) * math.sin(r(b[1])) + math.cos(r(a[1])) * math.cos(r(b[1])) * math.cos(r(a[0] - b[0]))
    return math.degrees(math.acos(min(1, c)))


def altitude(p, t, lon, lat):
    h = math.radians(swe.sidtime(t) * 15 + lon - p[0])
    r = math.radians
    return math.degrees(math.asin(math.sin(r(lat)) * math.sin(r(p[1])) + math.cos(r(lat)) * math.cos(r(p[1])) * math.cos(h)))


def main():
    for name, (lon, lat), d, days in CASES:
        print(name)
        swe.set_topo(lon, lat, 50)
        start = swe.julday(*d, 12, swe.JUL_CAL) - lon / 360
        for n in range(days):
            best = {}
            for k in range(0, 24 * 12):
                t = start + n + k / 288
                at = lambda b: swe.calc_ut(t, b, F)[0][:2]
                moon = at(swe.MOON)
                if altitude(moon, t, lon, lat) < 3 or altitude(at(swe.SUN), t, lon, lat) > -6:
                    continue
                for p, b in PLANETS.items():
                    s = separation(moon, at(b))
                    if s < 5 and s < best.get(p, (9,))[0]:
                        best[p] = (s, t)
            for p, (s, t) in best.items():
                y, m, q, h = swe.revjul(t + lon / 360, swe.JUL_CAL)
                size = swe.pheno_ut(t, swe.MOON, swe.FLG_MOSEPH)[3] / 2
                print(f"  {y}-{m:02d}-{q:02d} {int(h):02d}:{int(h % 1 * 60):02d}  {p:8s} {s:5.2f} deg from the Moon's center (radius {size:.2f}),"
                      f" magnitude {swe.pheno_ut(t, PLANETS[p], swe.FLG_MOSEPH)[4]:.1f}")


if __name__ == "__main__":
    main()
