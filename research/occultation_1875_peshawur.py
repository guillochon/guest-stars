"""The Moon uncovered Venus for the steamer Peshawur on 3 May 1875 within about a minute of the time that was noted.
Nature 12, 88: last contact at 16h 15m 6s local mean time of 2 May (counted from noon, so 4:15 am on 3 May),
at 6d48'18" N, 77d3' E. Run: uv run --no-project --with pyswisseph python research/occultation_1875_peshawur.py"""
import math
import swisseph as swe
AU = 149597870.7  # km
LON, LAT = 77.05, 6.805
swe.set_topo(LON, LAT, 0)
F = swe.FLG_TOPOCTR | swe.FLG_MOSEPH
NOTED = swe.julday(1875, 5, 2, 12 + 16 + 15 / 60 + 6 / 3600 - LON / 15)


def edge(jd):
    """Distance (arcminutes) from the far edge of Venus to the edge of the Moon; negative while it is covered."""
    m, v = (swe.calc_ut(jd, b, F)[0] for b in (swe.MOON, swe.VENUS))
    d = math.hypot((m[0] - v[0]) * math.cos(math.radians(v[1])), m[1] - v[1]) * 60
    moon = math.degrees(math.asin(1737.4 / (m[2] * AU))) * 60
    venus = math.degrees(math.asin(6051.8 / (v[2] * AU))) * 60
    return d - moon - venus


lo, hi = NOTED - 20 / 1440, NOTED + 20 / 1440
for _ in range(50):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if edge(mid) < 0 else (lo, mid)
alt = swe.azalt(lo, swe.ECL2HOR, (LON, LAT, 0), 0, 10, swe.calc_ut(lo, swe.VENUS, F)[0][:3])[1]
print(f"Calculated last contact minus noted time: {(lo - NOTED) * 1440:+.1f} minutes; Venus {alt:.0f} degrees high")
print("Distance from the edge at 30 and 60 minutes before:", *(f"{edge(lo - k / 1440):.1f}'" for k in (30, 60)))
