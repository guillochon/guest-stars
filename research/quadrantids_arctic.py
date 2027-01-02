"""January meteors counted by wintering Arctic ships, against the peak of the Quadrantids (finding 316).

The modern shower peaks at solar longitude 283.16 degrees (J2000), for about 12 to 14 hours. For each count this
prints the longitude of the Sun (J2000) through the day, the height of the radiant and the age of the Moon.

Run: uv run --no-project --with pyswisseph python research/quadrantids_arctic.py
"""
from math import asin, cos, degrees, radians, sin

import swisseph as swe

PEAK, RADIANT = 283.16, (230.1, 48.5)
CASES = [("Assistance, Griffith Island: 16 in a quarter of an hour", 1851, 1, 2, 74.57, -95.4),
         ("Victory, Gulf of Boothia: a meteor as large as the Moon", 1832, 1, 2, 70.15, -91.5),
         ("Discovery, Discovery Bay: 8 in half an hour", 1876, 1, 2, 81.73, -64.75)]


def main():
    for name, y, m, d, lat, lon in CASES:
        print(name)
        for hour in (0, 6, 12, 18, 24):
            t = swe.julday(y, m, d, hour - lon / 15)
            sun = swe.calc_ut(t, swe.SUN, swe.FLG_MOSEPH | swe.FLG_J2000)[0][0]
            moon = (swe.calc_ut(t, swe.MOON, swe.FLG_MOSEPH)[0][0]
                    - swe.calc_ut(t, swe.SUN, swe.FLG_MOSEPH)[0][0]) % 360
            angle = radians(swe.sidtime(t) * 15 + lon - RADIANT[0])
            height = degrees(asin(sin(radians(RADIANT[1])) * sin(radians(lat))
                                  + cos(radians(RADIANT[1])) * cos(radians(lat)) * cos(angle)))
            print(f"  {d} Jan {y} {hour:2} h local: solar longitude {sun:.2f}, "
                  f"{(sun - PEAK) * 24 / 1.019:+.0f} h from the modern peak; radiant {height:.0f} degrees high; "
                  f"Moon {moon:.0f} degrees past new")


if __name__ == "__main__":
    main()
