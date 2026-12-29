"""Did anyone see the supernova that left SNR 0519-69.0 in the Large Magellanic Cloud (light arrived about 1280-1605)?

How bright it was and for how long, from where its place could be seen, which southern witnesses looked at that part of the
sky, and whether the light over Debre Berhan on 6 March (about 1454) could have been it.
Run: uv run --no-project --with pyswisseph python -X utf8 research/snr0519.py
Texts: Perruchon 1893 pp. 69-72; Vespucci (Markham 1894) p. 49; Corsali and Hues in Hues 1889 pp. 65-66.
"""
import math

import swisseph as swe

SN = (79.895, -69.035)                         # J2000
PEAK = -19.3 + 18.48 + 0.4                     # a normal Type Ia, the distance of the cloud, dust
WINDOW = (1280, 1605)
# days after peak and magnitudes below peak in V, a normal Type Ia
DECLINE = [(0, 0), (15, .65), (30, 1.7), (60, 2.8), (100, 3.5), (200, 5.0), (300, 6.4)]
STARS = {"beta Hydri": (6.44, -77.25), "gamma Hydri": (56.81, -74.24), "Canopus": (95.99, -52.70)}
# witness, first and last year of the look, faintest new star near the cloud that he should have noticed (our judgment)
LOOKS = [("Vespucci", 1501.6, 1502.6, 1), ("Corsali", 1515.5, 1516.0, 2), ("Pigafetta", 1520.8, 1521.2, 1), ("Hues", 1591.7, 1592.7, 1),
         ("Keyser and de Houtman", 1595.6, 1597.0, 3), ("de Houtman", 1599.5, 1602.0, 3)]
flags = swe.FLG_MOSEPH | swe.FLG_EQUATORIAL


def precess(ra, de, year):
    t = (year - 2000) / 100
    z1, z, th = (math.radians(x / 3600) for x in (2306.2181 * t + .30188 * t * t, 2306.2181 * t + 1.09468 * t * t, 2004.3109 * t - .42665 * t * t))
    a, d = math.radians(ra), math.radians(de)
    x = math.cos(th) * math.cos(d) * math.cos(a + z1) - math.sin(th) * math.sin(d)
    y = math.sin(th) * math.cos(d) * math.cos(a + z1) + math.cos(th) * math.sin(d)
    return math.degrees(math.atan2(math.cos(d) * math.sin(a + z1), x) + z) % 360, math.degrees(math.asin(y))


def altaz(ra, de, lat, lst):
    h, d, p = math.radians(lst - ra), math.radians(de), math.radians(lat)
    alt = math.asin(math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(h))
    az = math.atan2(-math.cos(d) * math.sin(h), math.sin(d) * math.cos(p) - math.cos(d) * math.cos(h) * math.sin(p))
    return math.degrees(alt), math.degrees(az) % 360


def days_above(mag):
    drop, last = mag - PEAK, 0
    for (d1, m1), (d2, m2) in zip(DECLINE, DECLINE[1:]):
        if m1 <= drop <= m2:
            return d1 + (d2 - d1) * (drop - m1) / (m2 - m1)
        last = d2
    return last


print(f"peak V {PEAK:.1f}; days after peak above mag 1, 2, 3, 5: " + ", ".join(f"{days_above(m):.0f}" for m in (1, 2, 3, 5)))
print("northern limit of visibility (rises):", round(90 + precess(*SN, 1454)[1], 1))
for year in (1501, 1515, 1592):
    print(year, "distance from the south pole:", {k: round(90 + precess(*v, year)[1], 1) for k, v in {"supernova": SN, **STARS}.items()})
covered = 0
for name, a, b, mag in LOOKS:
    span = b - a + (days_above(mag) + 15) / 365.25
    covered += span
    print(f"  {name}: excludes a peak in about {span:.1f} years")
print(f"covered at most {covered:.0f} of {WINDOW[1] - WINDOW[0]} years ({100 * covered / (WINDOW[1] - WINDOW[0]):.0f}%)")

LAT, LON = 9.68, 39.53                          # Debre Berhan
print("\nDebre Berhan, 6 March (Julian)")
for year in range(1453, 1458):
    sra, sde = precess(*SN, year)
    dark, out = [], ""
    for i in range(24 * 12):
        jd = swe.julday(year, 3, 6, 15 - LON / 15 + i / 12, swe.JUL_CAL)
        lst = (swe.sidtime(jd) * 15 + LON) % 360
        pos = {n: swe.calc_ut(jd, b, flags)[0][:2] for n, b in (("Sun", 0), ("Moon", 1), ("Venus", 3), ("Jupiter", 5))}
        if altaz(*pos["Sun"], LAT, lst)[0] > -9:
            continue
        local = (15 + i / 12) % 24
        dark.append((local, altaz(sra, sde, LAT, lst)[0]))
        if not out:
            out = "; ".join(f"{n} {altaz(*pos[n], LAT, lst)[0]:.0f} high" for n in ("Moon", "Venus", "Jupiter"))
            ill = swe.pheno_ut(jd, 1, swe.FLG_MOSEPH)[1]
    seen = [x for x in dark if x[1] > 4]
    print(f"  {year}: remnant's place above 4 deg from {seen[0][0]:.1f} h to {seen[-1][0]:.1f} h, at most {max(x[1] for x in seen):.0f} high; at nightfall {out}; Moon {100 * ill:.0f}% lit")
k, h = .15, 11
airmass = 1 / math.sin(math.radians(h + 244 / (165 + 47 * h ** 1.1)))
print(f"  peak seen 11 deg high: about magnitude {PEAK + k * (airmass - 1):.1f}")

# Marco Polo waited five months at Samudra in Sumatra, about 1292 (Conciliator, diff. 67, f. 94 of the 1526 edition: a star with a
# great tail under the southern pole, the same one that Abu Ma'shar's informant called large as a sack, faint like a piece of cloud).
SAM_LAT, SAM_LON = 5.1, 97.2
print("\nSamudra, Sumatra, 1292-93: highest place of the Large Cloud in a dark sky, by month")
sra, sde = precess(*SN, 1292)
print(f"  {90 + sde:.1f} deg from the south pole, which is itself {SAM_LAT:.0f} deg below the horizon there")
for m in range(16):
    best = -90
    for i in range(96):
        jd = swe.julday(1292 + m // 12, m % 12 + 1, 15, 12 - SAM_LON / 15 + i / 4, swe.JUL_CAL)
        lst = (swe.sidtime(jd) * 15 + SAM_LON) % 360
        if altaz(*swe.calc_ut(jd, 0, flags)[0][:2], SAM_LAT, lst)[0] < -12:
            best = max(best, altaz(sra, sde, SAM_LAT, lst)[0])
    print(f"  {1292 + m // 12}-{m % 12 + 1:02d}: {best:.0f}", end="")
print()

print("\nBright stars by day in the same books: Venus")
for name, y, m, d, hour, lat, lon in (("Bombay, sea fight (Couto; day assumed)", 1529, 2, 6, 15, 19, 72.8), ("San Dimas, Solomon Islands, noon on Easter Sunday", 1568, 4, 18, 12, -9, 160.1)):
    jd = swe.julday(y, m, d, hour - lon / 15, swe.JUL_CAL)
    lst = (swe.sidtime(jd) * 15 + lon) % 360
    ph = swe.pheno_ut(jd, 3, swe.FLG_MOSEPH)
    print(f"  {name}: {altaz(*swe.calc_ut(jd, 3, flags)[0][:2], lat, lst)[0]:.0f} high, magnitude {ph[4]:.1f}, {ph[2]:.0f} deg from the Sun")
