"""Was the radiant of the Leonids rising when they crossed the whole sky over the liner Imperatrice-Eugenie on 13 November 1866?

Comptes rendus 63, 960-962: 45 miles north-east of Flores in the Azores, about 10 pm, the falling stars came from one point in the
direction N 59 E behind a band of cloud 10 degrees high. Those that passed the zenith crossed from horizon to horizon in six seconds.
Run: uv run --no-project --with pyswisseph python research/leonids_1866_azores.py
"""
from math import acos, asin, atan2, cos, degrees, radians, sin, tan

import swisseph as swe

LAT, LON = 39.45 + 0.75 * cos(radians(45)), -31.2 + 0.75 * sin(radians(45)) / cos(radians(40))
RA, DEC = 153.6, 21.9  # geocentric radiant of the storms, J2000 (IAU Leonids, 1999-2001)
V, VE = 70.7, 11.1  # geocentric speed, escape speed (km/s)


def precess(ra, dec, jd):
    t = (jd - 2451545) / 36525
    ze, z, th = (radians(a * t / 3600) for a in (2306.2181, 2306.2181, 2004.3109))
    a, d = radians(ra) + ze, radians(dec)
    return (degrees(atan2(cos(d) * sin(a), cos(th) * cos(d) * cos(a) - sin(th) * sin(d)) + z) % 360,
            degrees(asin(sin(th) * cos(d) * cos(a) + cos(th) * sin(d))))


def place(ut):
    jd = swe.julday(1866, 11, 14, ut)
    ra, dec = precess(RA, DEC, jd)
    h = radians(swe.sidtime(jd) * 15 + LON - ra)
    la, d = radians(LAT), radians(dec)
    alt = asin(sin(la) * sin(d) + cos(la) * cos(d) * cos(h))
    az = degrees(atan2(-cos(d) * sin(h), sin(d) * cos(la) - cos(d) * cos(h) * sin(la))) % 360
    # the pull of the Earth lifts the radiant toward the zenith
    vi = (V * V + VE * VE) ** 0.5
    zc = acos(sin(alt))
    lift = 2 * atan2((vi - V) * tan(zc / 2), vi + V)
    return degrees(alt), degrees(alt + lift), az


print(f"Ship at {LAT:.2f}, {LON:.2f}")
for k in range(0, 15):
    t = 21.5 + k * 0.25
    ut = t - LON / 15 - 24
    a, b, az = place(ut)
    print(f"{int(t):02d}:{int(t % 1 * 60):02d} ship's time ({ut:5.2f} UT)  radiant {a:6.1f} degrees high, {b:6.1f} with the pull of the Earth, azimuth {az:5.1f}")

R, H = 6371, 110
for e in (0, 5, 10):
    half = R * (acos(R * cos(radians(e)) / (R + H)) - radians(e))
    print(f"A flight {H} km up seen from {e} to {e} degrees: {2 * half:5.0f} km, {2 * half / (V * V + VE * VE) ** 0.5:4.0f} s")
for e in (30, 45):
    half = R * (acos(R * cos(radians(e)) / (R + H)) - radians(e))
    print(f"Within {90 - e} degrees of the zenith: {2 * half:5.0f} km, {2 * half / (V * V + VE * VE) ** 0.5:4.1f} s")
