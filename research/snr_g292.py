"""When and where the supernova that left G292.0+1.8 could be seen (finding 276).

    uv run --no-project --with pyswisseph python research/snr_g292.py

The knots of the remnant date the explosion to 982 BCE, give or take 60 years (Winkler et al. 2009); the X-ray
expansion allows about 2100 to 500 BCE (Aslanidou et al. 2026). Precession is that of Vondrák et al. (2011) in Swiss Ephemeris.
"""
import math

import swisseph as swe

RA, DEC = 171.15, -59.27
PLACES = {"Thebes": (25.7, 32.6), "Babylon": (32.5, 44.4), "Luoyang / Chengzhou": (34.7, 112.4), "Anyang": (36.1, 114.3),
          "Kurukshetra": (30.0, 76.8), "Chang'an": (34.3, 108.9), "Nineveh": (36.4, 43.2), "Knossos": (35.3, 25.2)}
# the determinative stars of the lodges near it (J2000)
LODGES = {"Zhang (upsilon1 Hya)": (147.87, -14.85), "Yi (alpha Crt)": (164.94, -18.30), "Zhen (gamma Crv)": (183.95, -17.54),
          "Jiao (alpha Vir)": (201.30, -11.16)}


def of_date(ra, dec, year):
    """Equatorial place of date, by precession alone, through the ecliptic of J2000."""
    e = math.radians(23.4392911)
    a, d = math.radians(ra), math.radians(dec)
    x, y, z = math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)
    y, z = y * math.cos(e) + z * math.sin(e), -y * math.sin(e) + z * math.cos(e)
    jd = swe.julday(year, 1, 1, 12, swe.JUL_CAL)
    # the J2000 ecliptic frame's axes of date come from the Sun's and pole's mean elements (Vondrák et al. 2011, eq. 8 and 10)
    return _vondrak((x, y, z), (jd - 2451545.0) / 36525)


def _vondrak(v, t):
    """Long-term precession: the matrix from the J2000 ecliptic to the equator and equinox of date."""
    as2r, eps0 = math.pi / 648000, 84381.406 * math.pi / 648000
    pqpol = ((5851.607687, -0.1189000, -0.00028913, 0.000000101), (-1600.886300, 1.1689818, -0.00000020, -0.000000437))
    pqper = ((708.15, -5486.751211, -684.661560, 667.666730, -5523.863691), (2309.0, -17.127623, 2446.283880, -2354.886252, -549.747450),
             (1620.0, -617.517403, 399.671049, -428.152441, -310.998056), (492.2, 413.442940, -356.652376, 376.202861, 421.535876),
             (1183.0, 78.614193, -186.387003, 184.778874, -36.776172), (622.0, -180.732815, -316.800070, 335.321713, -145.278396),
             (882.0, -87.676083, 198.296701, -185.138669, -34.744450), (547.0, 46.140315, 101.135679, -120.972830, 22.885731))
    xypol = ((5453.282155, 0.4252841, -0.00037173, -0.000000152), (-73750.930350, -0.7675452, -0.00018725, 0.000000231))
    xyper = ((256.75, -819.940624, 75004.344875, 81491.287984, 1558.515853), (708.15, -8444.676815, 624.033993, 787.163481, 7774.939698),
             (274.2, 2600.009459, 1251.136893, 1251.296102, -2219.534038), (241.45, 2755.175630, -1102.212834, -1257.950837, -2523.969396),
             (2309.0, -167.659835, -2660.664980, -2966.799730, 247.850422), (492.2, 871.855056, 699.291817, 639.744522, -846.485643),
             (396.1, 44.769698, 153.167220, 131.600209, -1393.124055), (288.9, -512.313065, -950.865637, -445.040117, 368.526116),
             (231.1, -819.415595, 499.754645, 584.522874, 749.045012), (1610.0, -538.071099, -145.188210, -89.756563, 444.704518),
             (620.0, -189.793622, 558.116553, 524.429630, 235.934465), (157.87, -402.922932, -23.923029, -13.549067, 374.049623),
             (220.3, 179.516345, -165.405086, -210.157124, -171.330180), (1200.0, -9.814756, 9.344131, -44.919798, -22.899655))

    def series(pol, per):
        out = [sum(c * t ** k for k, c in enumerate(p)) for p in pol]
        for period, c1, c2, s1, s2 in per:
            w = 2 * math.pi * t / period
            out[0] += math.cos(w) * c1 + math.sin(w) * s1
            out[1] += math.cos(w) * c2 + math.sin(w) * s2
        return out[0] * as2r, out[1] * as2r

    p, q = series(pqpol, pqper)
    w = math.sqrt(max(1 - p * p - q * q, 0))
    s, c = math.sin(eps0), math.cos(eps0)
    ecl = (p, -q * c - w * s, -q * s + w * c)
    x, y = series(xypol, xyper)
    equ = (x, y, math.sqrt(max(1 - x * x - y * y, 0)))
    cross = lambda a, b: (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    eqx = cross(equ, ecl)
    n = math.sqrt(sum(i * i for i in eqx))
    eqx = tuple(i / n for i in eqx)
    m = (eqx, cross(equ, eqx), equ)
    # v is in the J2000 ecliptic frame; the series are in the J2000 equator
    ve = (v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c)
    a = [sum(r[i] * ve[i] for i in range(3)) for r in m]
    return math.degrees(math.atan2(a[1], a[0])) % 360, math.degrees(math.asin(a[2]))


def altitude(ra, dec, lat, lst):
    h, d, p = (math.radians(i) for i in (lst - ra, dec, lat))
    return math.degrees(math.asin(math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(h)))


def season(year, lat, lon, low=3):
    """The dates (Julian calendar) on which the place stands above `low` degrees with the Sun 9 degrees or more down."""
    ra, dec = of_date(RA, DEC, year)
    seen = []
    for day in range(365):
        jd0 = swe.julday(year, 1, 1, 0, swe.JUL_CAL) + day - lon / 360
        best = -99, None
        for k in range(0, 1440, 10):
            jd = jd0 + k / 1440
            s = swe.calc_ut(jd, 0, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)[0]
            lst = (swe.sidtime(jd) * 15 + lon) % 360
            if altitude(s[0], s[1], lat, lst) < -9:
                best = max(best, (altitude(ra, dec, lat, lst), k / 60))
        seen.append((best[0] > low, jd0, best))
    return seen


if __name__ == "__main__":
    print("check, Thuban (alpha Dra) in 2787 BCE stood near the pole: dec %.2f" % of_date(211.097, 64.376, -2786)[1])
    print("check, vernal point of J2000 at J2000: %.4f %.4f" % of_date(10.0, -20.0, 2000))
    for y in (-2099, -1499, -1045, -981, -921, -499, -199, 1, 185, 400):
        ra, dec = of_date(RA, DEC, y)
        tops = ", ".join(f"{n} {90 - la + dec:.0f}" for n, (la, _) in PLACES.items())
        lod = sorted((((ra - of_date(*c, y)[0]) % 360), n) for n, c in LODGES.items())[0]
        print(f"{f'{1 - y} BCE' if y < 1 else f'{y} CE'}: RA {ra:.1f} dec {dec:.1f}; {lod[0]:.1f} deg into {lod[1]}; highest: {tops}")
    # peak brightness: stripped-envelope or type II supernova, 6.2 kpc (Gaensler & Wallace 2003), A_V about 1.9
    dm = 5 * math.log10(6200 / 10)
    print("peak V for M_V -16, -17.5, -18.5:", [round(m + dm + 1.9, 1) for m in (-16, -17.5, -18.5)])
    for n in ("Thebes", "Babylon", "Luoyang / Chengzhou"):
        s = season(-981, *PLACES[n])
        flips = [(swe.revjul(b[1], swe.JUL_CAL)[1:3], "in" if b[0] else "out") for a, b in zip(s, s[1:]) if a[0] != b[0]]
        ev = next((swe.revjul(j, swe.JUL_CAL)[1:3] for ok, j, (al, h) in s if ok and al > 0.97 * max(q[2][0] for q in s)), None)
        print(n, "seen at night:", flips, "first near its highest:", ev)
    # records that might fit: was the place up at night in that season, and how high?
    TESTS = (("fire in the sky, 26 Simanu", -1019, "Babylon", (6, 15), (7, 25)), ("guest star southwest of Hu, 107 CE", 107, "Luoyang / Chengzhou", (8, 25), (10, 5)),
             ("guohuang star, about 181 CE (all year)", 181, "Luoyang / Chengzhou", (1, 1), (12, 31)))
    for name, y, place, a, b in TESTS:
        best = max((q[2][0], swe.revjul(q[1], swe.JUL_CAL)[1:3]) for q in season(y, *PLACES[place]) if a <= swe.revjul(q[1], swe.JUL_CAL)[1:3] <= b)
        print(name, "at", place, "- highest in a dark sky: %.0f degrees, on" % best[0], best[1])
    # loss of light near the horizon, 0.25 magnitudes per air mass (Kasten & Young 1989), at Chang'an in the Han dynasty
    for y in (-199, 1):
        al = 90 - 34.3 + of_date(RA, DEC, y)[1]
        am = 1 / (math.sin(math.radians(al)) + 0.50572 * (al + 6.07995) ** -1.6364)
        print(f"Chang'an, {1 - y if y < 1 else y}: highest {al:.1f} degrees, loses {0.25 * am:.1f} magnitudes")
