"""Which star did Kepler see beside the half Moon on the evening of 21 December 1602?

In the Optics (Ad Vitellionem paralipomena, 1604, ch. 6) he says that at half past five the Moon, ringed by a narrow halo with room for
one more Moon between it and the Moon's edge, had passed a small star in Pisces, which stood in the halo. He could find no star
there, "least of all one so bright", and asked whether it was something new. This prints how far every star of magnitude 6.5 or
brighter (Bright Star Catalogue) and every planet stood from the Moon as seen from Prague.

Needs pyswisseph (see research/ephemeris.py).    Run:   python research/kepler_star_1602.py
"""
import math

import swisseph as swe

from ephemeris import FLAGS, jd, position

PRAGUE = (14.42, 50.09)
# All stars to magnitude 6.5 within 3.8 degrees of 0h08m +5.5 (J2000), from VizieR V/50: name, magnitude, RA, Dec
STARS = [("omega Psc", 4.01, 359.828, 6.863), ("32 Psc", 5.63, 0.624, 8.486), ("35 Psc", 5.79, 3.745, 8.821),
         ("36 Psc", 6.11, 4.142, 8.240), ("26 Psc", 6.21, 358.783, 7.071), ("31 Psc", 6.32, 0.601, 8.957)]


def apart(l1, b1, l2, b2):
    l1, b1, l2, b2 = map(math.radians, (l1, b1, l2, b2))
    return math.degrees(math.acos(min(1, math.sin(b1) * math.sin(b2) + math.cos(b1) * math.cos(b2) * math.cos(l1 - l2))))


if __name__ == "__main__":
    J = jd(1602, 12, 21, 17.5, PRAGUE[0])
    moon = position("Moon", J, PRAGUE)
    size = 2 * math.degrees(math.asin(1737.4 / (moon[2] * 149597870.7)))
    print(f"Moon {moon[0]:.2f} {moon[1]:+.2f}, {size:.2f} degree wide; the halo as described has a radius of about {1.5 * size:.2f} degree")
    shift = (swe.julday(2000, 1, 1, 12) - J) / 36525 * 1.397  # precession in longitude; that of the latitude is under 0.05 degree
    for name, mag, ra, dec in STARS:
        lon, lat, _ = swe.cotrans((ra, dec, 1), 23.4393)
        now = min((apart(lon - shift, lat, *position("Moon", J - k / 48, PRAGUE)[:2]), k / 2) for k in range(13))
        print(f"{name:10} mag {mag:.1f}  {apart(lon - shift, lat, *moon[:2]):5.2f} degrees, at the least {now[0]:.2f} ({now[1]:.1f} hours before)")
    for body in (swe.MERCURY, swe.VENUS, swe.MARS, swe.JUPITER, swe.SATURN, swe.URANUS, swe.NEPTUNE):
        p = swe.calc_ut(J, body, FLAGS)[0]
        print(f"{swe.get_planet_name(body):10} {apart(p[0], p[1], *moon[:2]):6.1f} degrees")
