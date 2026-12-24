"""Three unnamed stars of 1340-1625 that were planets. Checks made 2026-12-23.

Needs pyswisseph. Run: python research/planets_1340_1625.py   (a few seconds). Civil dates, local mean time.
"""
import swisseph as swe
from annal_planets import angle, moon
from ephemeris import FLAGS, jd

print("\nVenus and Jupiter from Dadu (Beijing), July 1340, in the evening")
for d in range(21, 28):
    J = jd(1340, 7, d, 19.8, 116.4)
    a, b = (swe.calc_ut(J, p, FLAGS)[0] for p in (swe.VENUS, swe.JUPITER))
    alt = swe.azalt(J, swe.ECL2HOR, (116.4, 39.9, 0), 0, 10, a)[1]
    sun = swe.azalt(J, swe.ECL2HOR, (116.4, 39.9, 0), 0, 10, swe.calc_ut(J, swe.SUN, FLAGS)[0])[1]
    print("  %d July: %.2f degrees apart; Venus %.0f, Sun %.0f degrees high" % (d, angle(a, b), alt, sun))
moon("Venus and the Moon, Hangzhou, 18 May 1561", swe.VENUS, 1561, 5, 18, 120.15, 30.25, 17, 21)
moon("Venus and the Moon, Hangzhou, 16 June 1561", swe.VENUS, 1561, 6, 16, 120.15, 30.25, 18, 21.5)
moon("Venus and the Moon, Jiangxi, 29 August 1625", swe.VENUS, 1625, 8, 29, 118.0, 28.4, 2.5, 6.5)
