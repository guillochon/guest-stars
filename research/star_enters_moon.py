"""Three Japanese notes of a star that entered the Moon, 3 October 1426, 18 May 1561 and 24 May 1563, tested against the planets.

Prints when the Moon's edge passed the planet as seen from Kyoto, with the heights of Moon and Sun. Needs pyswisseph.
"""
import math
import swisseph as swe
LON, LAT = 135.75, 35.0
swe.set_topo(LON, LAT, 50)


def altitude(j, lon, lat):
    ra, de, _ = swe.cotrans((lon, lat, 1), -swe.calc_ut(j, swe.ECL_NUT)[0][0])
    h, p, d = map(math.radians, (swe.sidtime(j) * 15 + LON - ra, LAT, de))
    return math.degrees(math.asin(math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(h)))


for (y, m, d), name, planet in (((1426, 10, 3), "Venus", 3), ((1561, 5, 18), "Venus", 3), ((1563, 5, 24), "Jupiter", 5)):
    print(f"\n{y}-{m}-{d}: {name}, local time at Kyoto")
    inside = None
    for i in range(15 * 60, 22 * 60):
        j = swe.julday(y, m, d, i / 60 - LON / 15, 0)
        mo = swe.calc_ut(j, 1, swe.FLG_TOPOCTR)[0]
        pl = swe.calc_ut(j, planet, swe.FLG_TOPOCTR)[0]
        su = swe.calc_ut(j, 0)[0]
        dl = ((pl[0] - mo[0] + 180) % 360 - 180) * math.cos(math.radians(mo[1]))
        sep = math.hypot(dl, pl[1] - mo[1])
        now = sep < math.degrees(math.asin(1737.4 / (mo[2] * 149597870.7)))
        if inside is not None and now != inside or i % 60 == 0:
            note = "" if now == inside or inside is None else ("  <- goes behind" if now else "  <- comes out")
            print(f"  {i // 60:02d}:{i % 60:02d} separation {sep:.2f}, planet {'behind the Moon' if now else 'free'}, "
                  f"Moon {altitude(j, mo[0], mo[1]):.0f} high, Sun {altitude(j, su[0], su[1]):.0f}{note}")
        inside = now
