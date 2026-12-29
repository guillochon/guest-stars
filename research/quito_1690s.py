"""Two sky reports from the province of Quito in the 1690s (finding 272).

1. The figure in a cloud over Quito, 30 December 1696, 4:45 in the afternoon: where the Sun, the Moon, Venus and the
   place of SNR 0509-67.5 were.
2. The eclipses that the Aysuares of the Amazon blamed on Samuel Fritz (letter of 1696): which eclipses of the Sun
   were seen there from 1686 to July 1696, and how large the one of 23 August 1691 was along the river.

Run: uv run --no-project --with pyswisseph python -X utf8 research/quito_1690s.py
Positions are for the date's own equinox, except the remnant (J2000, moved here to 1696). Places on the river are
read from a modern map, to about half a degree.
"""
import math

import swisseph as swe

EQ = swe.FLG_MOSEPH | swe.FLG_EQUATORIAL
PLACES = [("San Joaquin", -71.8, -3.4), ("mouth of the Jutai", -66.9, -2.7), ("mouth of the Jurua", -65.8, -2.6),
          ("Tefe", -64.7, -3.35), ("Rio Negro mouth", -60.0, -3.1), ("Tupinambaranas", -56.8, -2.6),
          ("Quito", -78.5, -0.22)]


def precess(ra, dec, jd):
    """J2000 to the mean equinox of jd, by the general precession in right ascension and declination."""
    t = (jd - 2451545.0) / 365.25
    m, n = 3.075 / 3600 * 15, 20.04 / 3600
    r, d = math.radians(ra), math.radians(dec)
    return ra + t * (m + n * math.sin(r) * math.tan(d)), dec + t * n * math.cos(r)


def altaz(jd, ra, dec, lon, lat):
    h = math.radians(swe.sidtime(jd) * 15 + lon - ra)
    d, p = math.radians(dec), math.radians(lat)
    alt = math.asin(math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(h))
    az = math.atan2(-math.cos(d) * math.sin(h), math.sin(d) * math.cos(p) - math.cos(d) * math.cos(h) * math.sin(p))
    return math.degrees(alt), math.degrees(az) % 360


def eclipses(lon, lat, first, last):
    jd = swe.julday(first, 1, 1, 0)
    while True:
        _, times, attr = swe.sol_eclipse_when_loc(jd, (lon, lat, 50), swe.FLG_MOSEPH)
        y, m, d, h = swe.revjul(times[0])
        if y > last:
            return
        total = (times[3] - times[2]) * 1440 if times[2] else 0
        yield y, m, d, (h + lon / 15) % 24, attr[0], attr[5], total
        jd = times[0] + 5


if __name__ == "__main__":
    lon, lat = -78.5, -0.22
    jd = swe.julday(1696, 12, 30, 16.75 - lon / 15)
    print("Quito, 30 December 1696, 16:45 local time")
    for name, body in (("Sun", swe.SUN), ("Moon", swe.MOON), ("Venus", swe.VENUS)):
        x = swe.calc_ut(jd, body, EQ)[0]
        print("  %-9s altitude %5.1f azimuth %5.1f" % (name, *altaz(jd, x[0], x[1], lon, lat)))
    print("  %-9s altitude %5.1f azimuth %5.1f" % ("remnant", *altaz(jd, *precess(77.4, -67.52, jd), lon, lat)))
    print("Eclipses of the Sun at the mouth of the Jurua, 1686-1696")
    for y, m, d, h, mag, alt, total in eclipses(-65.8, -2.6, 1686, 1696):
        print("  %d-%02d-%02d %04.1f h magnitude %.2f altitude %2.0f totality %.1f min" % (y, m, d, h, mag, alt, total))
    print("23 August 1691 along the river")
    for name, lo, la in PLACES:
        for y, m, d, h, mag, alt, total in eclipses(lo, la, 1691, 1691):
            if m == 8:
                print("  %-19s %04.1f h magnitude %.3f totality %.1f min" % (name, h, mag, total))
