"""Bright stars in European chronicles of 1569-1822 that were planets, and Venus at the supernova of 1604. Checks made 2026-12-23.

Needs pyswisseph. Run: python research/planets_1569_1822.py   (a second). Civil dates: Julian before 15 October 1582.
"""
import swisseph as swe
from annal_planets import angle
from ephemeris import FLAGS, jd

P = dict(Sun=swe.SUN, Mercury=swe.MERCURY, Venus=swe.VENUS, Mars=swe.MARS, Jupiter=swe.JUPITER, Saturn=swe.SATURN)


def show(title, y, m, d, hour, lon, *pairs):
    J = jd(y, m, d, hour, lon)
    pos = {k: swe.calc_ut(J, v, FLAGS)[0] for k, v in P.items()}
    print(title, y, m, d)
    for a, b in pairs:
        side = "east" if (pos[a][0] - pos[b][0]) % 360 < 180 else "west"
        print("  %s %.1f degrees %s of %s; magnitudes %.1f, %.1f" % (a, angle(pos[a], pos[b]), side, b,
              swe.pheno_ut(J, P[a], FLAGS)[4], swe.pheno_ut(J, P[b], FLAGS)[4]))


show("Bistritz, noon", 1569, 5, 11, 12, 24.5, ("Venus", "Sun"))
show("Schaessburg, dawn", 1635, 9, 6, 4.5, 24.8, ("Venus", "Jupiter"), ("Venus", "Sun"))
for m, d in ((2, 24), (3, 4)):
    show("Schaessburg, evening", 1643, m, d, 18.5, 24.8, ("Jupiter", "Saturn"), ("Mercury", "Jupiter"), ("Jupiter", "Sun"))
for d in (10, 15, 20):
    show("Cadiz, noon", 1822, 2, d, 12, -6.3, ("Venus", "Sun"))
show("Pondicherry, evening", 1744, 2, 11, 18, 79.8, ("Venus", "Sun"))
show("Belgrade, evening", 1685, 12, 18, 20, 20.5, ("Venus", "Sun"))
