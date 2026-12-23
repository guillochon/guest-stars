"""Was the "large yellow star" that stood between the Pleiades and the Hyades for over fifty days in 396 a planet?

Weishu 105 puts it before the 6th month (July-August) of 396 and again in the 11th (December 396 to January 397). This prints every
stretch of 390-397 in which a planet stood between Mao (Pleiades) and Bi (Hyades), far enough from the Sun to be seen.

Needs pyswisseph (see research/ephemeris.py).    Run:   python research/yellow_star_396.py
"""
import swisseph as swe

from ephemeris import jd, position

PLANETS = ("Mercury", "Venus", "Mars", "Jupiter", "Saturn")
MAO, HYADES_END = 37.0, 48.5  # ecliptic longitude in 396: a little west of Eta Tauri, a little east of Aldebaran


def day(J):
    y, m, d, _ = swe.revjul(J, swe.JUL_CAL)
    return f"{y}-{m:02}-{d:02}"


if __name__ == "__main__":
    for planet in PLANETS:
        run = []
        J, end = jd(390, 1, 1), jd(397, 3, 1)
        while J <= end + 1:
            lon, lat = position(planet, J)[:2]
            sun = position("Sun", J)[0]
            here = MAO <= lon <= HYADES_END and abs((lon - sun + 180) % 360 - 180) > 15 and J <= end
            if here:
                run.append(J)
            elif run:
                print(f"{planet:8}{day(run[0])} to {day(run[-1])}  {len(run):3} days")
                run = []
            J += 1
