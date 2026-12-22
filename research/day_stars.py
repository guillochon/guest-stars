"""Which planet stood where the unnamed "stars" of FINDINGS nos. 45-49 were seen?

Longitudes of the date, latitudes, degrees east (+, evening) or west (-, morning) of the Sun, magnitudes and, where a place and an
hour are given, the height and compass bearing. Positions from planets_named.py (good to a fraction of a degree); dates Julian before
October 1582, Gregorian after. Run: python research/day_stars.py  (a few seconds)
"""
import math
from planets_named import jd as julian, pos


def jd(y, m, d):
    a = (14 - m) // 12
    Y, M = y + 4800 - a, m + 12 * a - 3
    greg = d + (153 * M + 2) // 5 + 365 * Y + Y // 4 - Y // 100 + Y // 400 - 32045
    return greg if (y, m, d) >= (1582, 10, 15) else julian(y, m, d)


def lonlat(p):
    return math.degrees(math.atan2(p[1], p[0])) % 360, math.degrees(math.atan2(p[2], math.hypot(p[0], p[1])))


def place(planet, J):
    """Longitude, latitude, elongation, magnitude, and the Sun's longitude, at Julian date J."""
    T = (J - 2451545) / 36525
    e, q = pos("Ea", T), pos(planet, T)
    g = [q[i] - e[i] for i in range(3)]
    prec = 1.3969713 * T + 0.000308 * T * T
    sun = (lonlat([-x for x in e])[0] + prec) % 360
    lon, lat = lonlat(g)
    lon = (lon + prec) % 360
    r, d, R = (math.dist(v, (0, 0, 0)) for v in (q, g, e))
    i = math.degrees(math.acos(max(-1, min(1, (r * r + d * d - R * R) / (2 * r * d)))))
    H = -4.4 + .0009 * i + .000239 * i * i - 6.5e-7 * i ** 3 if planet == "Ve" else -9.4
    return lon, lat, (lon - sun + 180) % 360 - 180, H + 5 * math.log10(r * d), sun


def altaz(lon, lat, sun, phi, hour):
    """Height and bearing at latitude phi, `hour` by the Sun."""
    e = math.radians(23.5)

    def eq(l, b):
        l, b = math.radians(l), math.radians(b)
        return (math.atan2(math.sin(l) * math.cos(e) - math.tan(b) * math.sin(e), math.cos(l)),
                math.asin(math.sin(b) * math.cos(e) + math.cos(b) * math.sin(e) * math.sin(l)))
    (ra, de), (rs, _) = eq(lon, lat), eq(sun, 0)
    h, p = rs + math.radians((hour - 12) * 15) - ra, math.radians(phi)
    alt = math.asin(math.sin(p) * math.sin(de) + math.cos(p) * math.cos(de) * math.cos(h))
    return math.degrees(alt), math.degrees(math.atan2(-math.sin(h), math.tan(de) * math.cos(p) - math.sin(p) * math.cos(h))) % 360


def line(label, planet, date, ut=12, phi=None, hour=None):
    lon, lat, el, mag, sun = place(planet, jd(*date) - .5 + ut / 24)
    s = f"{label:46} {planet} lon {lon:5.1f} lat {lat:+4.1f}  {el:+6.1f} from Sun  mag {mag:4.1f}"
    if phi is not None:
        s += "  height %.0f bearing %.0f" % altaz(lon, lat, sun, phi, hour)
    print(s)


def apart(J):
    a, b = place("Ve", J), place("Ju", J)
    r = math.radians
    c = math.sin(r(a[1])) * math.sin(r(b[1])) + math.cos(r(a[1])) * math.cos(r(b[1])) * math.cos(r(a[0] - b[0]))
    return math.degrees(math.acos(min(1, c))), abs(a[2])


if __name__ == "__main__":
    print("45. The yellow star of 437. Check: the Songshu has Jupiter at Praesepe (longitude then 105.6) on 27 Nov 436")
    line("436 Nov 27", "Ju", (436, 11, 27))
    for name, phi in (("Jiankang", 32), ("Pingcheng", 40)):
        for h in (13, 14, 15):
            line(f"437 Feb 26, {name}, {h} h", "Ju", (437, 2, 26), h - 8, phi, h)
    print("    Days when the histories say that Jupiter was seen by day")
    for t in ((386, 8, 5), (466, 7, 18), (505, 8, 8), (581, 5, 21)):
        line("%d-%02d-%02d" % t, "Ju", t, 6)
    days = range(julian(300, 1, 1), julian(600, 1, 1), 11)
    print("    share of days with Jupiter at 70-100 degrees: %.2f" % (sum(70 <= place("Ju", J)[0] <= 100 for J in days) / len(days)))

    print("46-47. Stars seen by day")
    line("1535 Nov 1, Milan, 15 h", "Ve", (1535, 11, 1), 14, 45.5, 15)
    line("1535 Oct 24, Milan, 15 h", "Ve", (1535, 10, 24), 14, 45.5, 15)
    line("1198 Jun 6, Cologne, 15 h", "Ve", (1198, 6, 6), 14.5, 50.9, 15)
    line("1179 Aug 1, Cologne, 12 h", "Ve", (1179, 8, 1), 11.5, 50.9, 12)
    line("1194 Apr 24, St Albans, 9 h", "Ve", (1194, 4, 24), 9, 51.8, 9)
    line("867 Aug 27, Kyoto", "Ve", (867, 8, 27), 3)
    line("702 Dec 28, Fujiwara", "Ve", (702, 12, 28), 3)
    line("1587 Aug 30, Kyoto, 9 h", "Ve", (1587, 8, 30), 0, 35, 9)
    days = range(julian(1060, 1, 1), julian(1560, 1, 1), 11)
    ok = [abs(p[2]) >= 30 and p[3] <= -4.15 for p in (place("Ve", J) for J in days)]
    print("    share of days with Venus this bright (-4.15) and 30 degrees or more from the Sun: %.2f" % (sum(ok) / len(ok)))

    print("48. Venus and Jupiter in July 1408")
    for d in range(11, 17):
        print("    July %d: %.1f degrees apart, %.0f from the Sun" % (d, *apart(julian(1408, 7, d) + .33)))
    days = range(julian(1300, 1, 1), julian(1600, 1, 1), 2)
    near = [s <= 1.2 and el > 15 for s, el in map(apart, days)]
    print("    share of days as close, clear of the Sun: %.4f" % (sum(near) / len(near)))

    print("49. Venus in 1533")
    hid = [d for d in range(365) if abs(place("Ve", julian(1533, 1, 1) + d)[2]) < 10]
    print("    within 10 degrees of the Sun from day %d to day %d of the year" % (hid[0] + 1, hid[-1] + 1))
