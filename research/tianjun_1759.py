"""The guest star that the Yeongjo sillok puts above Tianjun on 19 December 1759: comet, planet or Mira?

Parabolic orbits (MPC, ecliptic J2000, from the Las Cumbres NEOexchange pages) for the two comets seen that
winter, C/1760 A1 and C/1760 B1; planets and Sun from Swiss Ephemeris (needs pyswisseph). Prints, for each
Korean date (evening or late night in Seoul), where the comets stood, and Mira's phase from the GCVS elements.
"""
import math
import swisseph as swe

COMETS = {  # T, q, incl, node, peri
    "C/1760 A1": ((1759, 12, 17.341), 0.96576, 175.126, 83.553, 301.727),
    "C/1760 B1": ((1759, 11, 27.502), 0.80139, 79.084, 143.007, 273.928),
}
C1702 = ((1702, 3, 14.1), 0.6468, 4.375, 193.294, 309.637)  # C/1702 H1
STARS = {"alpha Cet": (45.57, 4.09), "delta Cet": (39.87, 0.33), "75 Cet": (38.04, -1.03), "66 Cet": (33.20, -2.39),
         "Mira": (34.84, -2.98), "Sirius": (101.29, -16.72), "Regulus": (152.09, 11.97), "eta Leo": (151.83, 16.76)}
DATES = [((1759, 12, 19, 11), "Tianjun, faint"), ((1760, 1, 8, 13), "Jing, above Sirius"),
         ((1760, 1, 9, 13), "Shen, at Yujing (Rigel); NPD 98"), ((1760, 1, 12, 11), "Wei, below Tianlin"),
         ((1760, 1, 14, 11), "Wei, inside Tianjun"), ((1760, 1, 18, 11), "Tianjun, north of its 2nd star, fading"),
         ((1760, 1, 21, 11), "Tianjun, faint"), ((1760, 2, 9, 12), "on Xuanyuan 2"), ((1760, 2, 17, 12), "on Xuanyuan 10"),
         ((1760, 2, 19, 12), "on Xuanyuan 10, faint")]
EPS = math.radians(23.4392911)


def earth(jd):
    lon, lat, r = swe.calc_ut(jd, swe.SUN, swe.FLG_MOSEPH | swe.FLG_J2000 | swe.FLG_NONUT)[0][:3]
    lo, la = math.radians(lon + 180), math.radians(-lat)
    return [r * math.cos(la) * math.cos(lo), r * math.cos(la) * math.sin(lo), r * math.sin(la)]


def comet(jd, el):
    (y, m, d), q, i, node, w = el
    t0 = swe.julday(y, m, int(d), (d % 1) * 24, swe.GREG_CAL)
    b = 3 * 0.01720209895 / math.sqrt(2) * (jd - t0) / q ** 1.5
    g = (b / 2 + math.sqrt(b * b / 4 + 1)) ** (1 / 3)
    s = g - 1 / g
    v, r = 2 * math.atan(s), q * (1 + s * s)
    i, n, u = math.radians(i), math.radians(node), math.radians(w) + v
    p = [r * (math.cos(n) * math.cos(u) - math.sin(n) * math.sin(u) * math.cos(i)),
         r * (math.sin(n) * math.cos(u) + math.cos(n) * math.sin(u) * math.cos(i)), r * math.sin(u) * math.sin(i)]
    e = earth(jd)
    x, y, z = (p[k] - e[k] for k in range(3))
    delta = math.sqrt(x * x + y * y + z * z)
    y, z = y * math.cos(EPS) - z * math.sin(EPS), y * math.sin(EPS) + z * math.cos(EPS)
    sun = math.sqrt(sum(c * c for c in e))
    elong = math.degrees(math.acos((sun ** 2 + delta ** 2 - r ** 2) / (2 * sun * delta)))
    return math.degrees(math.atan2(y, x)) % 360, math.degrees(math.asin(z / delta)), r, delta, elong


def sep(a, b):
    a, b = [tuple(map(math.radians, c[:2])) for c in (a, b)]
    return math.degrees(math.acos(min(1, math.sin(a[1]) * math.sin(b[1]) + math.cos(a[1]) * math.cos(b[1]) * math.cos(a[0] - b[0]))))


for (y, m, d, h), text in DATES:
    jd = swe.julday(y, m, d, h, swe.GREG_CAL)
    print(f"{y}-{m:02}-{d:02}  {text}   (Mira's phase {((jd - 2444839) / 331.96) % 1:.2f})")
    for name, el in COMETS.items():
        c = comet(jd, el)
        near = sorted((sep(c, s), k) for k, s in STARS.items())[:2]
        print(f"   {name} RA {c[0]:5.1f} Dec {c[1]:5.1f}  r {c[2]:.2f} dist {c[3]:.2f} elong {c[4]:3.0f}  near", ", ".join(f"{k} {v:.0f}" for v, k in near))
jd = swe.julday(1759, 12, 19, 11, swe.GREG_CAL)
fl = swe.FLG_MOSEPH | swe.FLG_J2000 | swe.FLG_NONUT | swe.FLG_EQUATORIAL
for p in range(1, 8):
    c = swe.calc_ut(jd, p, fl)[0]
    print(swe.get_planet_name(p), f"{c[0]:.0f} {c[1]:.0f}, {sep(c, STARS['delta Cet']):.0f} deg from delta Ceti")
print("C/1702 H1 against the guest star of the Sukjong sillok (22 Apr in Nu; 23 Apr 10 deg into Dou, NPD 49; last seen 3 May)")
for d in (22, 23, 24, 26, 30, 33):
    c = comet(swe.julday(1702, 4, d, 18, swe.GREG_CAL), C1702)
    print(f"   Apr {d}: RA {c[0]:.1f} Dec {c[1]:.1f}, {c[3]:.3f} au away, elongation {c[4]:.0f}")
