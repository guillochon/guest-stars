"""Were the meteors that Ross and Bell saw at Port Bowen on 12 December 1824 Geminids?

Parry's Journal of a Third Voyage gives five meteors in less than a quarter of an hour at a quarter past eleven
in the evening. The third went "from near beta Tauri" to the Pleiades; the fifth ran "from north to south" parallel to the horizon in
the east, 5 or 6 degrees up. The script prints where the radiants of December stood, and how far the path of the
third meteor, drawn backward, passes from each of them.

Run: uv run --no-project --with pyswisseph python research/geminids_1824_parry.py
"""
import math

import swisseph as swe

LAT, LON = 73.23, -88.9
# right ascension in hours and declination of each radiant on 12-13 December, and the stars that the record names
RADIANTS = {"Geminids": (7.47, 32.5), "Northern Taurids": (5.9, 24.5), "Southern chi Orionids": (5.47, 23.0),
            "sigma Hydrids": (8.47, 2.0), "December Monocerotids": (6.67, 8.0), "Ursids": (14.47, 75.0),
            "Andromedids": (1.65, 44.0)}
STARS = {"beta Tauri": (5.264, 28.45), "Pleiades": (3.62, 23.55)}


def vec(ra, dec):
    a, d = math.radians(ra * 15), math.radians(dec)
    return (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def altaz(jd, ra, dec):
    h, la, d = math.radians(swe.sidtime(jd) * 15 + LON - ra * 15), math.radians(LAT), math.radians(dec)
    alt = math.asin(math.sin(la) * math.sin(d) + math.cos(la) * math.cos(d) * math.cos(h))
    az = math.atan2(-math.cos(d) * math.sin(h), math.sin(d) * math.cos(la) - math.cos(d) * math.cos(h) * math.sin(la))
    return math.degrees(alt), math.degrees(az) % 360


def main():
    jd = swe.julday(1824, 12, 12, 23.3 - LON / 15)
    sun = swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH)[0][0]
    t = swe.julday(2000, 1, 1, 12)
    eps = 0.0139691 * (t - jd) / 365.2425
    print(f"12 December 1824, 23:18 local time: solar longitude {sun + eps:.1f} (J2000); the Geminids peak today at 262.2")
    b, p = vec(*STARS["beta Tauri"]), vec(*STARS["Pleiades"])
    n = cross(b, p)
    n = tuple(x / math.sqrt(dot(n, n)) for x in n)
    for name, rd in {**STARS, **RADIANTS}.items():
        r = vec(*rd)
        a, z = altaz(jd, *rd)
        off = abs(math.degrees(math.asin(dot(r, n))))
        behind = dot(cross(r, b), n) > 0
        print(f"{name:22} altitude {a:5.1f}, azimuth {z:5.1f}" + ("" if name in STARS else
              f"; {off:4.1f} degrees from the line of the third meteor, {'behind' if behind else 'ahead of'} its start"))
    m = swe.calc_ut(jd, swe.MOON, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)[0]
    print("Moon: altitude %.0f, azimuth %.0f, %.0f%% lit" % (*altaz(jd, m[0] / 15, m[1]), 100 * swe.pheno_ut(jd, swe.MOON, swe.FLG_MOSEPH)[1]))


if __name__ == "__main__":
    main()
