"""The white band over Hobart on 8 June 1864 (Abbott, Proc. British Met. Soc. 2, pp. 274-275).

At 8:45 pm the band reached from alpha Capricorni to alpha Leonis over Sagittarius, Scorpius, Libra, Virgo and Jupiter.
Where did that path stand in the sky, and was it apart from the aurora low in the south?

Run: uv run --no-project --with pyswisseph python research/band_1864_hobart.py
"""
import math
import swisseph as swe

LAT, LON = -42.88, 147.33
# J2000 right ascension and declination in degrees
STARS = {
    "alpha Cap": (304.5, -12.5),
    "sigma Sgr": (283.8, -26.3),
    "alpha Sco": (247.4, -26.4),
    "alpha Lib": (222.7, -16.0),
    "alpha Vir": (201.3, -11.2),
    "alpha Leo": (152.1, 12.0),
}


def precess(ra, dec, year):
    """Rough precession from 2000 to a year; good to a few arcminutes over 140 years."""
    t = year - 2000.0
    r, d = math.radians(ra), math.radians(dec)
    return ra + t * (3.075 + 1.336 * math.sin(r) * math.tan(d)) * 15 / 3600, dec + t * 20.04 * math.cos(r) / 3600


def altaz(ra, dec, jd):
    """Altitude and azimuth (from north through east), in degrees, without refraction."""
    lst = swe.sidtime(jd) * 15 + LON
    h, d, p = math.radians(lst - ra), math.radians(dec), math.radians(LAT)
    alt = math.asin(math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(h))
    az = math.atan2(-math.cos(d) * math.sin(h), math.sin(d) * math.cos(p) - math.cos(d) * math.cos(h) * math.sin(p))
    return math.degrees(alt), math.degrees(az) % 360


def main():
    jd = swe.julday(1864, 6, 8, 20.75 - LON / 15)  # 8:45 pm local mean time
    for name, body in (("Sun", swe.SUN), ("Moon", swe.MOON), ("Jupiter", swe.JUPITER)):
        x = swe.calc_ut(jd, body, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)[0]
        print(f"{name:10s} altitude {altaz(x[0], x[1], jd)[0]:6.1f}  azimuth {altaz(x[0], x[1], jd)[1]:6.1f}")
    print(f"Moon lit {100 * swe.pheno_ut(jd, swe.MOON, swe.FLG_MOSEPH)[1]:.0f} percent")
    for name, (ra, dec) in STARS.items():
        alt, az = altaz(*precess(ra, dec, 1864.4), jd)
        print(f"{name:10s} altitude {alt:6.1f}  azimuth {az:6.1f}")


main()
