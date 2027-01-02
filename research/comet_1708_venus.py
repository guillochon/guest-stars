"""The "comet" below the Moon of 23 February 1708 (Hasegawa no. 1013; Struyck 1753; Pingre 1784, p. 40-41) was Venus.

A Dutch navigator had observed 30 deg 24' north at noon, at an estimated longitude of 1 deg 47'. In the evening they
saw a comet below the Moon; an hour and a quarter later the Moon and the comet set together. It was not seen again,
though the sky was very clear. The longitude is counted east from a meridian that Pingre does not name; both the peak
of Tenerife (16.64 W) and Ferro (18 W) were in use, so the ship was at about 15 to 16 W.

Run: uv run -q --no-project --with pyswisseph python research/comet_1708_venus.py
"""
from math import hypot, cos, radians
import swisseph as s

F = s.FLG_MOSEPH | s.FLG_TOPOCTR
LAT = 30.4


def sky(day, hour, lon, lat=LAT):
    """Altitude and azimuth of Sun, Moon and Venus, and Venus from the Moon's center in degrees (along, across the ecliptic)."""
    t = s.julday(1708, 2, day, hour - lon / 15)
    s.set_topo(lon, lat, 0)
    out = {}
    for name, body in (("Sun", s.SUN), ("Moon", s.MOON), ("Venus", s.VENUS)):
        p = s.calc_ut(t, body, F)[0]
        a = s.azalt(t, s.ECL2HOR, (lon, lat, 0), 0, 10, p[:3])
        out[name] = p[0], p[1], (a[0] + 180) % 360, a[1]
    dx = ((out["Venus"][0] - out["Moon"][0] + 180) % 360 - 180) * cos(radians(out["Moon"][1]))
    dy = out["Venus"][1] - out["Moon"][1]
    return out, dx, dy, s.pheno_ut(t, s.MOON, F)[3] / 2, s.pheno_ut(t, s.VENUS, F)[4], s.pheno_ut(t, s.MOON, F)[1]


if __name__ == "__main__":
    for lon in (-15.0, -16.2):
        print(f"Longitude {lon}")
        for m in range(17 * 60, 20 * 60 + 11, 10):
            o, dx, dy, rad, mag, lit = sky(23, m / 60, lon)
            gap = hypot(dx, dy)
            print(f"  {m // 60}:{m % 60:02} Sun {o['Sun'][3]:+5.1f}  Moon alt {o['Moon'][3]:5.1f} az {o['Moon'][2]:5.1f} lit {lit:.2f}"
                  f"  Venus alt {o['Venus'][3]:5.1f} az {o['Venus'][2]:5.1f} mag {mag:.1f}  gap {gap:.2f} deg, Moon's radius {rad:.2f}"
                  + ("  behind the Moon" if gap < rad else ""))
    for day in (22, 24):
        o, dx, dy, *_ = sky(day, 18.6, -15.0)
        print(f"{day} February: gap {hypot(dx, dy):.1f} deg")
    print("When Venus came out from behind the Moon, and when it set, by the ship's longitude (local Sun time of the mean Sun):")
    for lon in (-12, -15, -18, -21, -24, -27):
        out = down = None
        for m in range(17 * 60, 20 * 60 + 30):
            o, dx, dy, rad, *_ = sky(23, m / 60, lon)
            if hypot(dx, dy) < rad:
                out = m + 1
            if down is None and o["Venus"][3] < 0:
                down = m
        print(f"  {-lon} W: out {out and '%d:%02d' % divmod(out, 60)}, sets {down // 60}:{down % 60:02}, {down - out if out else None} minutes")
