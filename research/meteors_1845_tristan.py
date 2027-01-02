"""Could the meteors that the whaler Laurens saw at Tristan da Cunha in November 1845 be Leonids?

Samuel Stafford's memoir puts the display between midnight and 2 a.m. in the night before the last day but one
before 13 November 1845, that is on 12 November, with the meteors coming from near the Southern Cross.
This script prints the height and direction of the radiants and of the Moon over the ship.

Run: uv run --no-project --with pyswisseph python research/meteors_1845_tristan.py
"""
import math
import swisseph as swe

LAT, LON = -37.1, -12.3
POINTS = {"Southern Cross": (12.5, -60.0), "Leonids": (10.2, 21.6), "Taurids": (3.7, 17.0),
          "Andromedids (Biela)": (1.7, 44.0), "alpha Centaurids": (14.0, -59.0), "Phoenicids": (1.0, -45.0)}


def altaz(jd, ra_h, dec):
    """Height and direction (from north through east) for a right ascension in hours and a declination."""
    lst = swe.sidtime(jd) * 15 + LON
    h = math.radians(lst - ra_h * 15)
    la, d = math.radians(LAT), math.radians(dec)
    alt = math.asin(math.sin(la) * math.sin(d) + math.cos(la) * math.cos(d) * math.cos(h))
    az = math.atan2(-math.cos(d) * math.sin(h), math.sin(d) * math.cos(la) - math.cos(d) * math.cos(h) * math.sin(la))
    return math.degrees(alt), math.degrees(az) % 360


def main():
    for day in (11, 12, 13):
        print(f"{day} November 1845, local time")
        for hour in (0, 1, 2, 3, 4):
            jd = swe.julday(1845, 11, day, hour - LON / 15)
            out = [f"{n} {altaz(jd, *p)[0]:.0f}/{altaz(jd, *p)[1]:.0f}" for n, p in POINTS.items()]
            m = swe.calc_ut(jd, swe.MOON, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)[0]
            lit = swe.pheno_ut(jd, swe.MOON, swe.FLG_MOSEPH)[1]
            a, z = altaz(jd, m[0] / 15, m[1])
            print(f"  {hour} h  " + "  ".join(out) + f"  Moon {a:.0f}/{z:.0f}, {lit * 100:.0f}% lit")


if __name__ == "__main__":
    main()
