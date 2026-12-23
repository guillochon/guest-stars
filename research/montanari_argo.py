"""How high did the bright stars of Argo's stern stand at Bologna when Montanari lost them (10 April 1668)?"""
import math
LAT, LON = 44.49, 11.34
STARS = {"zeta Puppis (2.2)": (120.896, -40.003), "pi Puppis (2.7)": (109.286, -37.097), "rho Puppis (2.8)": (121.886, -24.304),
         "gamma Velorum (1.8)": (122.383, -47.337), "eta Canis Majoris (2.4)": (111.024, -29.303)}
def precess(ra, de, yr):
    T = (yr - 2000) / 100; z = math.radians
    A = z((2306.2181 * T + .30188 * T * T) / 3600); Z = z((2306.2181 * T + 1.09468 * T * T) / 3600); H = z((2004.3109 * T - .42665 * T * T) / 3600)
    a, d = z(ra) + A, z(de)
    x = math.cos(d) * math.sin(a); y = math.cos(H) * math.cos(d) * math.cos(a) - math.sin(H) * math.sin(d); w = math.sin(H) * math.cos(d) * math.cos(a) + math.cos(H) * math.sin(d)
    return math.degrees(math.atan2(x, y) + Z) % 360, math.degrees(math.asin(w))
def jd(y, m, d):
    if m < 3: y, m = y - 1, m + 12
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + 2 - y // 100 + y // 400 - 1524.5
def sun(J):
    n = J - 2451545; g = math.radians(357.528 + .9856003 * n); L = math.radians(280.46 + .9856474 * n + 1.915 * math.sin(g) + .02 * math.sin(2 * g)); e = math.radians(23.48)
    return math.degrees(math.atan2(math.cos(e) * math.sin(L), math.cos(L))) % 360, math.degrees(math.asin(math.sin(e) * math.sin(L)))
def alt(J, ra, de):
    h = math.radians(280.46062 + 360.98564737 * (J - 2451545) + LON - ra); p, d = math.radians(LAT), math.radians(de)
    return math.degrees(math.asin(math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(h)))
for y, m, d in ((1664, 12, 20), (1668, 4, 10)):
    J0 = jd(y, m, d) + .5  # noon
    dark = next(J0 + k / 1440 for k in range(1440) if alt(J0 + k / 1440, *sun(J0 + k / 1440)) < -12)
    dawn = next(dark + k / 1440 for k in range(1, 1440) if alt(dark + k / 1440, *sun(dark + k / 1440)) > -12)
    print(y, m, d, "dark from", round((dark - J0) * 24 + 12 + LON / 15, 1), "h local")
    for n, (a, b) in STARS.items():
        r, e = precess(a, b, y)
        best = max(alt(dark + (dawn - dark) * k / 400, r, e) for k in range(401))
        print(f"  {n:26s} highest possible {90 - LAT + e:5.1f}, at dark {alt(dark, r, e):5.1f}, best in the dark {best:5.1f}")
