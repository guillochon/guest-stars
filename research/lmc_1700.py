"""Did anyone see the supernova that left SNR 0509-67.5 in the Large Magellanic Cloud (light arrived about 1610-1725)?

How bright it was, from where it could be seen, whether the star lists of De Houtman (1603) and Halley (1679) hold a star at its
place, and where it stood for the southern records in the register that could be tried.
Star lists: Verbunt & van Gent 2011, VizieR J/A+A/530/A93; only the entries nearest the place are copied here.
"""
import math

SN = (77.38, -67.521)                 # J2000
OBLIQUITY = 23.48                     # about 1650
PEAK_ABS, MODULUS, DUST = -19.4, 18.5, 0.25   # a bright Type Ia, the distance of the cloud, the dust in front of it
# De Houtman: place for 1600 as he gives it, his magnitude, modern star and magnitude
HOUTMAN = [("Dor", 87 + 33 / 60, -(65 + 12 / 60), 3, "Delta Dor (HIP 27100)", 4.3), ("Dor", 85 + 20 / 60, -(61 + 54 / 60), 3, "Beta Dor (HIP 26069)", 3.8),
           ("Hyi", 62.5, -74.0, 4, "Gamma Hyi", 3.3)]
# Halley: ecliptic place for 1678
HALLEY = [("Dor", 342 + 28.5 / 60, -(85 + 28 / 60), 6, "Theta Dor (HIP 24372)", 4.8), ("Dor", 23 + 16 / 60, -(88 + 15 / 60), 5, "HIP 27100", 4.3),
          ("Dor", 47 + 52 / 60, -(85 + 6 / 60), 4, "HIP 26069", 3.8)]
# place, latitude, day (Gregorian), hours of local time to print
RECORDS = [("Manila", 14.59, (1603, 4, 6), (19, 20)), ("Hue", 16.47, (1670, 10, 31), (19, 22, 1, 4)), ("Callao", -12.05, (1681, 9, 21), (18, 19)),
           ("Kupang", -10.16, (1682, 12, 12), (2.5,)), ("Cuzco", -13.53, (1700, 8, 14), (18, 21, 24))]


def rad(*v):
    return [math.radians(x) for x in v]


def sep(a, b, c, d):
    a, b, c, d = rad(a, b, c, d)
    return math.degrees(math.acos(math.sin(b) * math.sin(d) + math.cos(b) * math.cos(d) * math.cos(a - c)))


def precess(ra, de, year):
    t = (year - 2000) / 100
    z1, z, th = rad((2306.2181 * t + .30188 * t * t) / 3600, (2306.2181 * t + 1.09468 * t * t) / 3600, (2004.3109 * t - .42665 * t * t) / 3600)
    a, d = rad(ra, de)
    x = math.cos(th) * math.cos(d) * math.cos(a + z1) - math.sin(th) * math.sin(d)
    y = math.sin(th) * math.cos(d) * math.cos(a + z1) + math.cos(th) * math.sin(d)
    return math.degrees(math.atan2(math.cos(d) * math.sin(a + z1), x) + z) % 360, math.degrees(math.asin(y))


def ecliptic(ra, de):
    a, d, e = rad(ra, de, OBLIQUITY)
    return (math.degrees(math.atan2(math.sin(a) * math.cos(e) + math.tan(d) * math.sin(e), math.cos(a))) % 360,
            math.degrees(math.asin(math.sin(d) * math.cos(e) - math.cos(d) * math.sin(e) * math.sin(a))))


def altaz(ra, de, lat, lst):
    h, p, d = rad(lst - ra, lat, de)
    alt = math.asin(math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(h))
    az = math.atan2(-math.cos(d) * math.sin(h), math.sin(d) * math.cos(p) - math.cos(d) * math.cos(h) * math.sin(p))
    return math.degrees(alt), math.degrees(az) % 360


def sun_ra(y, m, d):
    a = (14 - m) // 12
    yy, mm = y + 4800 - a, m + 12 * a - 3
    n = d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045 - 2451545
    lam = math.radians(280.46 + .9856474 * n + 1.915 * math.sin(math.radians(357.528 + .9856003 * n)))
    return math.degrees(math.atan2(math.cos(math.radians(23.45)) * math.sin(lam), math.cos(lam))) % 360


if __name__ == "__main__":
    print(f"peak near magnitude {PEAK_ABS + MODULUS + DUST:.1f}")
    ra, de = precess(*SN, 1695)
    print(f"place in 1695: {ra:.1f}, {de:.1f}; never rises north of latitude {90 + de:.1f}")
    s = precess(*SN, 1600)
    for c, a, d, m, star, v in HOUTMAN:
        print(f"De Houtman: {star} ({c}, his magnitude {m}, now {v}) is {sep(*s, a, d):.1f} degrees away")
    s = ecliptic(*precess(*SN, 1678))
    for c, a, d, m, star, v in HALLEY:
        print(f"Halley: {star} ({c}, his magnitude {m}, now {v}) is {sep(*s, a, d):.1f} degrees away")
    for name, lat, day, hours in RECORDS:
        ra, de = precess(*SN, day[0])
        out = [f"{h % 24:g}h alt {x:.0f} az {z:.0f}" for h in hours for x, z in [altaz(ra, de, lat, sun_ra(*day) + (h - 12) * 15)]]
        print(f"{name} {day}: highest {90 - abs(lat - de):.0f}; " + ", ".join(out))
