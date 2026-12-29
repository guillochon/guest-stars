"""Do the comets of Ringrose (1680) and Kaempfer (1686) match known ones, and which eclipse darkened Congo for Zucchelli?

Positions on parabolic orbits as in comets_southern.py: C/1680 V1 from the Pacific off Peru, C/1686 R1 from the hot springs near
Gamron (Bandar Abbas). Then every eclipse of the Sun seen at Soyo at the mouth of the Congo between 1699 and 1703.

The eclipses need pyswisseph and are left out without it. Run: python research/comets_voyages.py
"""
from math import asin, atan2, cos, degrees, radians, sin, sqrt

import comets_dutch_indies as c
import comets_southern as s
from comet_timor_1682 import julian, sun

SEA, GAMRON, SOYO = (-23.3, -80), (27.3, 56.2), (-6.13, 12.37)


def show(name, y, m, d, hour, place):
    lat, lon = place
    t = julian(y, m, d) + (hour - lon / 15) / 24
    ls, rs = sun(t)
    prec = (t - 2451545) / 36525 * 1.39697
    r, p = c.place(name, t)
    v = p[0] + rs * cos(radians(ls - prec)), p[1] + rs * sin(radians(ls - prec)), p[2]
    dist = sqrt(sum(k * k for k in v))
    lam, bet = degrees(atan2(v[1], v[0])) + prec, degrees(asin(v[2] / dist))
    ra, de = s.equator(lam, bet)
    print(f"{name} {y}-{m:02}-{d:02} {hour} h: RA {ra:.1f} Dec {de:.1f}, altitude %.0f, azimuth %.0f;" % c.horizon(lam, bet, t, lat, lon),
          "Sun at altitude %.0f, azimuth %.0f" % c.horizon(ls, 0, t, lat, lon))


if __name__ == "__main__":
    for hour in (3.5, 4, 4.5):
        show("C/1680 V1", 1680, 11, 29, hour, SEA)
    # Alpha and Beta Librae for the equinox of the date
    from lmc_1700 import precess
    print("Alpha and Beta Librae:", ["%.1f %.1f" % precess(*p, 1680.9) for p in ((222.72, -16.04), (229.25, -9.38))])
    for day in (16, 22):
        for hour in (4, 4.5, 5):
            show("C/1686 R1", 1686, 8, day, hour, GAMRON)
    try:
        import swisseph as swe
    except ImportError:
        raise SystemExit("no pyswisseph: eclipses not computed")
    lat, lon = SOYO
    t = swe.julday(1699, 1, 1)
    while True:
        kind, times, size = swe.sol_eclipse_when_loc(t, (lon, lat, 0), swe.FLG_MOSEPH)
        y, m, d, h = swe.revjul(times[0], 1)
        if y > 1703:
            break
        print(f"eclipse of the Sun at Soyo, {y}-{m:02}-{d:02}, greatest at {(h + lon / 15) % 24:.1f} h, {100 * size[2]:.0f} percent covered")
        t = times[0] + 5
