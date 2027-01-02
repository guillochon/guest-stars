"""Did the great meteor seen from the steamer Prometheus on 6 April 1888 graze the Earth?

Nature 38, 203: at 10.40 pm, 10d20' N, 62 E, it rose in the north by west, passed overhead and was last seen as a dull red ball
a few degrees above the horizon in the south by east, "the transit occupying about 30 seconds".
The script gives the length of such a path for several heights, the speed for 30 seconds, and the greatest speed that a body of the
solar system can have from that direction. Run: uv run --no-project --with pyswisseph python research/fireball_1888_prometheus.py
"""
from math import acos, asin, cos, degrees, radians, sin, sqrt

import swisseph as swe

LAT, LON, R = 10.333, 62.0, 6371.0
JD = swe.julday(1888, 4, 6, 22 + 40 / 60 - LON / 15)


def ground(e, h):
    """Central angle (degrees) from the ship to the point below a body at height h (km) seen at altitude e (degrees)."""
    return 90 - e - degrees(asin(R * cos(radians(e)) / (R + h)))


print("Path between the altitudes in the two directions (km), and speed for 30 seconds (km/s)")
for h in (50, 70, 90):
    print(f"  height {h} km:", "  ".join(f"{e} deg {2 * radians(ground(e, h)) * (R + h):5.0f} km {2 * radians(ground(e, h)) * (R + h) / 30:3.0f} km/s" for e in (2, 3, 5)))

# the direction it came from: level flight overhead from azimuth 348.75 (N by W)
az = radians(348.75)
dec = asin(cos(radians(LAT)) * cos(az))
ha = -acos(-sin(radians(LAT)) * sin(dec) / (cos(radians(LAT)) * cos(dec)))  # on the horizon
ha = abs(ha) if sin(az) < 0 else -abs(ha)
lst = (swe.sidtime(JD) * 15 + LON) % 360
ra = (lst - degrees(ha)) % 360
eps = swe.calc_ut(JD, swe.ECL_NUT)[0][0]
lon, lat = swe.cotrans((ra, degrees(dec), 1), -eps)[:2]
apex = (swe.calc_ut(JD, swe.SUN, swe.FLG_MOSEPH)[0][0] - 90) % 360
c = cos(radians(lat)) * cos(radians(lon - apex))
ve, vp = 29.8, 42.1
vg = ve * c + sqrt(vp ** 2 - ve ** 2 * (1 - c ** 2))
print(f"Radiant RA {ra:.0f}, Dec {degrees(dec):+.0f}; {degrees(acos(c)):.0f} degrees from the apex of the Earth's motion")
print(f"Fastest possible arrival on a closed orbit: {sqrt(vg ** 2 + 11.1 ** 2):.0f} km/s; slowest 11 km/s")
for h in (50, 70, 90):
    print(f"  at {h} km the path from 3 to 3 degrees takes at least {2 * radians(ground(3, h)) * (R + h) / sqrt(vg ** 2 + 11.1 ** 2):.0f} s")
# how far the path of a body that falls falls short: slope needed to start above 130 km at the first point
for h in (50, 70):
    g = ground(3, h)
    print(f"  a straight line {h} km above the ship is {(R + h) / cos(radians(g)) - R:.0f} km high at the ends of that path")
m = swe.azalt(JD, swe.ECL2HOR, (LON, LAT, 0), 0, 0, swe.calc_ut(JD, swe.MOON, swe.FLG_MOSEPH)[0][:3])
print(f"Moon {m[1]:.0f} degrees high, {swe.pheno_ut(JD, swe.MOON, swe.FLG_MOSEPH)[1]:.0%} lit")
