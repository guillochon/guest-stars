"""The supernova of 1572 in Persian and Mexican texts, and the eclipse behind the star at Mao in 1054. Checks of 23 December 2026.

Needs pyswisseph. Run: python research/sn1572_persia_mexico.py   (a few seconds)
"""
import math

import swisseph as swe
from ephemeris import FLAGS, elongation, jd, magnitude, position

DAYS = "Mon Tue Wed Thu Fri Sat Sun".split()


def islamic(y, m, d):
    """Julian day number at noon of a day of the tabular Islamic calendar."""
    return d + math.ceil(29.5 * (m - 1)) + (y - 1) * 354 + (3 + 11 * y) // 30 + 1948439


def of_date(ra, dec, J):
    """A star's J2000 place, precessed to the date."""
    r, d, e = [math.radians(x) for x in (ra, dec, 23.4392911)]
    lon = math.atan2(math.sin(r) * math.cos(e) + math.tan(d) * math.sin(e), math.cos(r))
    lat = math.asin(math.sin(d) * math.cos(e) - math.cos(d) * math.sin(e) * math.sin(r))
    T = (J - 2451545) / 36525
    lon, e = lon + math.radians(5029.0966 * T / 3600), math.radians(23.4392911 - .0130042 * T)
    return (math.degrees(math.atan2(math.sin(lon) * math.cos(e) - math.tan(lat) * math.sin(e), math.cos(lon))) % 360,
            math.degrees(math.asin(math.sin(lat) * math.cos(e) + math.cos(lat) * math.sin(e) * math.sin(lon))))


print("Islamic dates")
for (y, m, d), greg in [((980, 4, 26), 0), ((980, 7, 1), 0), ((980, 8, 1), 0), ((985, 8, 24), 0), ((1001, 11, 7), 1), ((1001, 11, 10), 1)]:
    J = islamic(y, m, d)
    print("  %d/%d/%d = %d-%02d-%02d %s" % (y, m, d, *swe.revjul(J, greg)[:3], DAYS[int(J + .5) % 7]))
print("The Sun enters Sagittarius (240 degrees), noon at Qazvin:", [(d, round(position("Sun", jd(1572, 11, d, 12, 50))[0], 2)) for d in (11, 12)])
J = jd(1572, 11, 20, 5, 50)
print("Venus, 20 Nov 1572: mag %.1f, %.0f degrees from the Sun" % (magnitude("Venus", J), elongation("Venus", J)))
SN = (6.33, 64.14)
print("The supernova stood %.1f degrees from the pole" % (90 - of_date(*SN, J)[1]))

lat, lon = 19.12, -98.77
print("From Amecameca, hour: height and azimuth of the supernova")
for day in (8, 20):
    for h in (18.5, 19.5, 20.2, 22, 24, 26):
        J = jd(1572, 11, day, h, lon)
        ra, dec = of_date(*SN, J)
        H, p, q = math.radians(swe.sidtime(J) * 15 + lon - ra), math.radians(lat), math.radians(dec)
        alt = math.asin(math.sin(p) * math.sin(q) + math.cos(p) * math.cos(q) * math.cos(H))
        az = math.atan2(-math.cos(q) * math.sin(H), math.sin(q) * math.cos(p) - math.cos(q) * math.sin(p) * math.cos(H))
        print("  Nov %d %4.1f h: %2.0f, %3.0f" % (day, h, math.degrees(alt), math.degrees(az) % 360))
a, b, dl = math.radians(lat), math.radians(19.51), math.radians(-98.88 - lon)
print("Texcoco lies at azimuth %.0f" % (math.degrees(math.atan2(math.sin(dl) * math.cos(b), math.cos(a) * math.sin(b) - math.sin(a) * math.cos(b) * math.cos(dl))) % 360))

g = (114.35, 34.8, 70)  # Kaifeng
print("Eclipses at Kaifeng")
for y, m, d in [(1053, 11, 13), (1054, 5, 10)]:
    _, t, at = swe.sol_eclipse_when_loc(jd(y, m, d, 0, g[0]) - 1, g, FLAGS)
    J = t[0]
    print("  %s: %.2f of the Sun's diameter; Sun at RA %.1f; Mao from %.1f to %.1f (17 Tauri to Epsilon Tauri)" % (
        swe.revjul(J, 0)[:3], at[0], swe.calc_ut(J, swe.SUN, FLAGS | swe.FLG_EQUATORIAL)[0][0], of_date(56.219, 24.113, J)[0], of_date(67.154, 19.180, J)[0]))
