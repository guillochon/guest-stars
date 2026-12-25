"""The Korean comparisons of Kepler's supernova with Jupiter and Mars in November 1604, with the dimming by the air.

The Seonjo sillok (texts in Park et al. 2022, appendix) says "as large as Jupiter" on 7-13 November, "smaller than
Jupiter" on 14-19 November, "as large as Mars" on 20 and 23 November, and "smaller than Mars" on 24 and 26 November.
By then the star stood low in the dusk. For Seoul this prints the height of the star and of the two planets when
the Sun is 7, 9 and 11 degrees below the horizon, and the magnitude above the air that each comparison implies.

Run: python research/korea_1604.py   (needs pyswisseph)
"""
import math

import swisseph as swe

SEOUL, STAR, FLAGS = (126.98, 37.57, 0), (262.671, -21.489), swe.FLG_MOSEPH
K = (.2, .3, .4)  # magnitudes lost per air mass: clear, usual and hazy sky


def height(t, lon, lat):
    return swe.azalt(t, swe.ECL2HOR, SEOUL, 1013, 10, (lon, lat, 1))[2]  # apparent height


def air(h):
    return 1 / math.sin(math.radians(h + 244 / (165 + 47 * h ** 1.1)))  # Pickering 2002


def star(t):
    """Ecliptic place of the date: precess the J2000 place."""
    eps0 = 23.4393
    lon, lat, _ = swe.cotrans((*STAR, 1), eps0)
    years = (t - 2451545) / 365.25
    return lon + years * 50.29 / 3600, lat


def dusk(day, depth):
    t = swe.julday(1604, 11, day, 7.5)
    while height(t, *swe.calc_ut(t, swe.SUN, FLAGS)[0][:2]) > -depth:
        t += 1 / 1440
    return t


for day, name, planet in ((7, "Jupiter", swe.JUPITER), (13, "Jupiter", swe.JUPITER), (16, "Jupiter", swe.JUPITER),
                          (20, "Mars", swe.MARS), (23, "Mars", swe.MARS), (26, "Mars", swe.MARS)):
    for depth in (7, 9, 11):
        t = dusk(day, depth)
        h, p = height(t, *star(t)), height(t, *swe.calc_ut(t, planet, FLAGS)[0][:2])
        mag = swe.pheno_ut(t, planet, FLAGS)[4]
        if h < 1:
            print(f"Nov {day}, Sun -{depth}: star at {h:.1f} deg")
            continue
        true = [mag - k * (air(h) - air(p)) for k in K]
        print(f"Nov {day}, Sun -{depth}: star {h:4.1f} deg, {name} {p:4.1f} deg at mag {mag:.1f}; equal to it means "
              + ", ".join(f"{m:.1f}" for m in true))
