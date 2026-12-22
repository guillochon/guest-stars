"""Where the planets and the Moon stood on the days of our planet claims, from the Swiss Ephemeris.

This checks every planet position quoted in FINDINGS.md with a standard package (pyswisseph). It uses the package's built-in
Moshier ephemeris, which needs no data files and agrees with JPL's DE441 to far better than 0.01 degree for the planets here.
Positions are for the centre of the Earth, except heights and Moon distances marked "seen from". Dates are Julian before
15 October 1582, Gregorian after; hours are local mean solar time. Years are astronomical (0 = 1 BCE).

Needs: pip install pyswisseph   (or  pip install -e .[ephemeris])
Run:   python research/ephemeris.py        (about a second)
"""
import math

import swisseph as swe

FLAGS = swe.FLG_MOSEPH
BODIES = {"Sun": swe.SUN, "Moon": swe.MOON, "Mercury": swe.MERCURY, "Venus": swe.VENUS, "Mars": swe.MARS, "Jupiter": swe.JUPITER,
          "Saturn": swe.SATURN}


def jd(y, m, d, hour=12.0, lon=0.0):
    """Julian date at `hour` local mean time at east longitude `lon`."""
    cal = swe.GREG_CAL if (y, m, d) >= (1582, 10, 15) else swe.JUL_CAL
    return swe.julday(y, m, d, hour - lon / 15, cal)


def position(body, J, seen_from=None):
    """Longitude and latitude of date; geocentric, or seen from (east longitude, latitude)."""
    if seen_from:
        swe.set_topo(*seen_from, 50)
    p = swe.calc_ut(J, BODIES[body], FLAGS | (swe.FLG_TOPOCTR if seen_from else 0))[0]
    return p[0], p[1], p[2]


def elongation(body, J):
    """Degrees from the Sun along the zodiac: + evening, - morning."""
    return (position(body, J)[0] - position("Sun", J)[0] + 180) % 360 - 180


def magnitude(body, J):
    return swe.pheno_ut(J, BODIES[body], FLAGS)[4]


def separation(a, b, J, seen_from=None):
    (l1, b1, _), (l2, b2, _) = position(a, J, seen_from), position(b, J, seen_from)
    l1, b1, l2, b2 = map(math.radians, (l1, b1, l2, b2))
    return math.degrees(math.acos(min(1, math.sin(b1) * math.sin(b2) + math.cos(b1) * math.cos(b2) * math.cos(l1 - l2))))


def height(body, J, seen_from):
    """Height and compass bearing, without refraction."""
    p = position(body, J, seen_from)
    az, alt, _ = swe.azalt(J, swe.ECL2HOR, (*seen_from, 50), 0, 10, p)
    return alt, (az + 180) % 360


def closest(a, b, J, seen_from, hours=3):
    """(smallest separation, its Julian date) within `hours` of J, from the ground."""
    return min((separation(a, b, J + k / 1440, seen_from), J + k / 1440) for k in range(-60 * hours, 60 * hours + 1))


def clock(J, lon):
    h = ((J + 0.5) % 1 * 24 + lon / 15) % 24
    return "%02d:%02d" % divmod(round(h * 60) % 1440, 60)


# finding, label, (year, month, day, hour), (east longitude, latitude), planet, other body or None
CLAIMS = [
    (1, "Tycho's Saturn, 20 December 1590", (1590, 12, 20, 21), (12.7, 55.9), "Saturn", None),
    (11, "Guest star of 1399: Saturn", (1399, 1, 5, 5.5), (126.98, 37.6), "Saturn", "Moon"),
    (12, "Guest star of 1527: Jupiter", (1527, 4, 5, 20), (126.98, 37.6), "Jupiter", "Moon"),
    (13, "Evening star of March 626", (626, 3, 26, 18.5), (28.95, 41.0), "Venus", None),
    (39, "Vysehrad 1136: Jupiter passes Venus", (1136, 8, 20, 4), (14.4, 50.1), "Jupiter", "Venus"),
    (39, "Vysehrad, mid-September 1136", (1136, 9, 15, 4), (14.4, 50.1), "Jupiter", "Venus"),
    (41, "Venus not seen by day, 117", (117, 3, 11, 12), (112.5, 34.7), "Venus", None),
    (45, "Yellow star of 437: Jupiter", (437, 2, 26, 15), (118.8, 32.0), "Jupiter", None),
    (46, "Cardano's star, Milan 1535", (1535, 11, 1, 15), (9.2, 45.5), "Venus", None),
    (47, "Cologne 1198", (1198, 6, 6, 15), (6.96, 50.9), "Venus", None),
    (47, "Japan 1587, Venus and Jupiter", (1587, 8, 30, 10), (135.8, 35.0), "Venus", "Jupiter"),
    (47, "Japan 1587, Venus and Moon", (1587, 8, 30, 10), (135.8, 35.0), "Venus", "Moon"),
    (47, "Japan 867", (867, 8, 27, 15), (135.8, 35.0), "Venus", None),
    (47, "Cologne 1179, Venus and Moon", (1179, 8, 1, 12), (6.96, 50.9), "Venus", "Moon"),
    (47, "England 1194", (1194, 4, 24, 9), (-1.5, 52.0), "Venus", None),
    (48, "Japan 13 July 1408, before dawn", (1408, 7, 13, 3.5), (135.8, 35.0), "Venus", "Jupiter"),
    (48, "Japan 14 July 1408, before dawn", (1408, 7, 14, 3.5), (135.8, 35.0), "Venus", "Jupiter"),
    (51, "Christmas Eve 1167", (1167, 12, 24, 17.5), (-1.51, 48.6), "Venus", "Jupiter"),
    (51, "the same three days later", (1167, 12, 27, 17.5), (-1.51, 48.6), "Venus", "Jupiter"),
    (51, "the same a week later", (1167, 12, 31, 17.5), (-1.51, 48.6), "Venus", "Jupiter"),
    (52, "Monte Cassino 1086", (1086, 2, 17, 18.27), (13.81, 41.49), "Venus", "Moon"),
    (52, "the same star put in May 1057", (1057, 5, 20, 20), (13.81, 41.49), "Venus", "Moon"),
    (53, "Rohr 984", (984, 6, 29, 10), (10.5, 50.6), "Venus", "Moon"),
    (53, "Quedlinburg 29 March 1008", (1008, 3, 29, 13), (11.1, 51.8), "Venus", None),
    (53, "Quedlinburg 8 April 1008", (1008, 4, 8, 13), (11.1, 51.8), "Venus", None),
    (53, "Magdeburg 1014", (1014, 12, 7, 10), (11.6, 52.1), "Venus", None),
    (53, "Laon or Auxerre 1180", (1180, 12, 21, 13), (3.6, 47.8), "Venus", "Moon"),
    (53, "Bavaria 1275 (names Venus)", (1275, 7, 21, 9), (11.7, 48.4), "Venus", "Moon"),
    (53, "Faenza 1280", (1280, 1, 14, 15.5), (11.9, 44.3), "Venus", None),
    (53, "Rome 1491", (1491, 6, 3, 11), (12.5, 41.9), "Venus", "Moon"),
    (53, "Szigetvar 1566 (names Venus)", (1566, 9, 6, 12), (17.8, 46.05), "Venus", None),
    (54, "Gdansk 1529", (1529, 3, 12, 19.4), (18.65, 54.35), "Venus", "Moon"),
    (55, "Prague 2 April 1283", (1283, 4, 2, 18.75), (14.4, 50.1), "Venus", "Moon"),
    (55, "Prague 5 April 1283", (1283, 4, 5, 18.75), (14.4, 50.1), "Venus", "Moon"),
    (55, "Constantinople, 18 April 1283", (1283, 4, 18, 12), (28.98, 41.0), "Venus", None),
    (55, "the same: Saturn", (1283, 4, 18, 12), (28.98, 41.0), "Saturn", None),
    (56, "Silla, 5 January 868", (868, 1, 5, 5.8), (129.2, 35.85), "Venus", "Saturn"),
    (57, "Venus in the evening, July 1222", (1222, 7, 15, 20), (6.96, 50.9), "Venus", None),
    (57, "Venus, 10 September 1222", (1222, 9, 10, 19), (6.96, 50.9), "Venus", None),
    (58, "England, 9 November 1198", (1198, 11, 9, 9), (0.7, 51.9), "Venus", None),
    (62, "Thang Long, 13 October 1284", (1284, 10, 13, 16), (105.8, 21.0), "Venus", "Moon"),
    (62, "Thang Long, 14 October 1284", (1284, 10, 14, 16), (105.8, 21.0), "Venus", "Moon"),
    (62, "Rostock 1556", (1556, 3, 12, 19), (12.1, 54.1), "Venus", "Moon"),
    (71, "Bologna, 10 January 1403", (1403, 1, 10, 17.5), (11.3, 44.5), "Venus", None),
    (71, "Bologna, 17 February 1403", (1403, 2, 17, 18.3), (11.3, 44.5), "Venus", None),
    (71, "Turin, 10 June 1566", (1566, 6, 10, 10), (7.7, 45.0), "Venus", None),
]

if __name__ == "__main__":
    for no, label, when, place, body, other in CLAIMS:
        J = jd(*when, lon=place[0])
        alt, az = height(body, J, place)
        s = (f"{no:3} {label:36} {body:7} {elongation(body, J):+6.1f} from Sun  mag {magnitude(body, J):4.1f}  height {alt:3.0f}"
             f" bearing {az:3.0f}  Sun {height('Sun', J, place)[0]:3.0f}")
        if other:
            s += f"  {separation(body, other, J, place):5.2f} from {other}"
        print(s)
    days = [jd(950, 1, 1) + 3.7 * k for k in range(59000)]
    good = sum(abs(elongation("Venus", J)) >= 25 and magnitude("Venus", J) <= -4.2 for J in days)
    print(f"\n53 Share of days from 950 to 1548 with Venus 25 degrees or more from the Sun and at -4.2 or brighter: {good / len(days):.3f}")
    for name, year in (("1 May 1185, Anchin", 1185), ("1 May 1184, Anchin", 1184)):
        place = (3.2, 50.4)
        J = swe.sol_eclipse_when_loc(jd(year, 4, 30, lon=place[0]), (*place, 50), FLAGS)[1][0]
        size = swe.sol_eclipse_how(J, (*place, 50), FLAGS)[1][0]
        print(f"59 Next solar eclipse after {name}: {swe.revjul(J, swe.JUL_CAL)[:3]} at {clock(J, place[0])}, size {size:.2f}")
    for year in (1214, 1215):
        J = swe.lun_eclipse_when(jd(year, 3, 1), FLAGS)[1][0]
        print(f"61 Next lunar eclipse after 1 March {year}: {swe.revjul(J, swe.JUL_CAL)[:3]}")
    print("\nClosest approach of the Moon's centre to Venus, seen from the ground (the Moon's own radius is about 0.26)")
    for no, label, when, place, body, other in CLAIMS:
        if other == "Moon":
            c, J = closest(body, other, jd(*when, lon=place[0]), place)
            print(f"{no:3} {label:36} {c:5.2f} at {clock(J, place[0])}, height {height(body, J, place)[0]:3.0f}")
