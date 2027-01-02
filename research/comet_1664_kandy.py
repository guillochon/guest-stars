"""Does Robert Knox's comet date the rebellion against the king of Kandy to 31 December 1664 (new calendar)?

Knox, a prisoner in Ceylon, gives the night of 21 December 1664, in the old calendar that the English used. He writes that the
star was then "right over our heads", that its tail had stood away toward the west before, and that it stood toward the east
"the very night after". The orbit of C/1664 W1 (JPL Small-Body Database, parabolic) gives the height of the comet at
Nilambe near Kandy and the direction of its tail, which is taken as pointing straight away from the Sun.

Run: python research/comet_1664_kandy.py
"""
from math import acos, asin, atan2, cos, degrees, radians, sin, sqrt

import comets_company_journals as j  # noqa: F401  (adds the orbit)
import comets_dutch_indies as c
from comet_timor_1682 import julian, sun

LAT, LON = 7.2, 80.65
NAME = "C/1664 W1"


TAIL = .15  # length of tail in au, only to find its direction


def look(t):
    """Comet: height, azimuth, distance; direction of the tail in the sky, in degrees from north through east; angle Sun-Earth-comet."""
    ls, rs = sun(t)
    prec = (t - 2451545) / 36525 * 1.39697
    r, p = c.place(NAME, t)
    out = []
    for f in (1, 1 + TAIL / r):
        v = f * p[0] + rs * cos(radians(ls - prec)), f * p[1] + rs * sin(radians(ls - prec)), f * p[2]
        d = sqrt(sum(k * k for k in v))
        lam, bet = degrees(atan2(v[1], v[0])) + prec, degrees(asin(v[2] / d))
        out.append((*c.horizon(lam, bet, t, LAT, LON), d, lam, bet))
    (h, a, d, lam, bet), (h2, a2, *_) = out
    # direction from the head to a point on the tail, on the horizon frame: components toward east, north and up
    u = [(cos(radians(y)) * sin(radians(z)), cos(radians(y)) * cos(radians(z)), sin(radians(y))) for y, z in ((h, a), (h2, a2))]
    e, n, k = (u[1][i] - u[0][i] for i in range(3))
    elong = degrees(acos(cos(radians(bet)) * cos(radians(lam - ls))))
    gap = degrees(acos(min(1, sum(x * y for x, y in zip(*u)))))
    return h, a, d, e, n, k, elong, gap


if __name__ == "__main__":
    print("local mean time at Nilambe; new calendar (old calendar 10 days less)")
    for day in range(18, 37):
        for hour in ((0,) if day not in (20, 21, 22, 31, 32, 33) else (0, 2, 4)):
            t = julian(1664, 12, 1) + day - 1 + (hour - LON / 15) / 24
            h, a, d, e, n, k, elong, gap = look(t)
            m, dd = (12, day) if day < 32 else (1, day - 31)
            side = ("east" if e > 0 else "west") + (", north" if n > 0 else ", south")
            print(f"{m:2}-{dd:02} {hour} h: height {h:5.0f}, azimuth {a:4.0f}, {d:.2f} au, {elong:4.0f} deg from the Sun, "
                  f"tail {gap:4.1f} deg for {TAIL} au, toward {side} (E {e:+.2f}, N {n:+.2f}, up {k:+.2f})")
    best = [(max((look(julian(1664, 12, 1) + day - 1 + (x / 4 - LON / 15) / 24)[0], x / 4) for x in range(96)), day) for day in range(24, 36)]
    print("highest:", "; ".join(f"{d if d < 32 else d - 31} {'Dec' if d < 32 else 'Jan'} {h:.0f} deg at {x % 24:.1f} h" for (h, x), d in best))
