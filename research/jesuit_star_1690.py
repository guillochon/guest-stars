"""The guest star of autumn 1690: do the Peking bureau's measured place and Father Gerbillon's journal describe one star?

Bureau (Yau 1988, App. III no. 87): 29 Sep, 7-9 pm, east of the 3rd star of Ji (Epsilon Sgr); measured 3 deg 18' "from Ch'ou-kung",
34 deg 20' south; no motion on the 30th. Gerbillon (Du Halde 1735, vol. 4, pp. 237-238): found on 28 Sep, starlike and 4th magnitude
on the 30th, too hazy to measure on 1 Oct, clearly fainter on 4 Oct.

Ch'ou-kung (chou gong) is the 30-degree sign that begins at the winter solstice, right ascension 270 deg. Hoffmann & Vogt (2020)
read the count as from the lunar mansion Wei, got RA 250 and rejected the figure as corrupt.

Needs pyswisseph. Run: python research/jesuit_star_1690.py   (a few seconds; asks VizieR for the variable-star index)
"""
import math
import re
import urllib.parse
import urllib.request

import swisseph as swe
from ephemeris import BODIES, FLAGS, jd, magnitude, position

R = math.radians
PEKING = (116.4, 39.9)
RA, DEC = 270 + 3 + 18 / 60, -(34 + 20 / 60)                       # equator of date


def sep(a, b, c, d):
    return math.degrees(math.acos(min(1, math.sin(R(b)) * math.sin(R(d)) + math.cos(R(b)) * math.cos(R(d)) * math.cos(R(a - c)))))


def precess(ra, de, y0, y1):
    T, t, s = (y0 - 2000) / 100, (y1 - y0) / 100, math.pi / 648000
    a = 2306.2181 + 1.39656 * T
    z0, z = (a * t + 0.30188 * t * t + 0.017998 * t**3) * s, (a * t + 1.09468 * t * t + 0.018203 * t**3) * s
    th = ((2004.3109 - 0.8533 * T) * t - 0.42665 * t * t - 0.041833 * t**3) * s
    r, d = R(ra) + z0, R(de)
    x = math.cos(th) * math.cos(d) * math.cos(r) - math.sin(th) * math.sin(d)
    return (math.degrees(math.atan2(math.cos(d) * math.sin(r), x) + z) % 360,
            math.degrees(math.asin(math.sin(th) * math.cos(d) * math.cos(r) + math.cos(th) * math.sin(d))))


def day_name(J):
    n = int(math.floor(J + 0.5)) + 49
    return "甲乙丙丁戊己庚辛壬癸"[n % 10] + "子丑寅卯辰巳午未申酉戌亥"[n % 12]


J2000 = precess(RA, DEC, 1690.74, 2000)
print("Bureau's place: RA %.1f, dec %.1f of date = %.2f, %.2f (J2000)" % (RA, DEC, *J2000))
print("If the figures were along the ecliptic the star would never rise at Peking: dec about %.0f" % (DEC - 23.4))
for n, r, d in (("Epsilon (Ji 3)", 276.043, -34.385), ("Gamma (Ji 1)", 271.452, -30.424), ("Delta (Ji 2)", 275.249, -29.828),
                ("Eta (Ji 4)", 274.407, -36.762), ("Schiaparelli's guess", *precess(285, -20, 1850, 2000))):
    p = precess(r, d, 2000, 1690.74)
    print("  %-21s RA %.1f dec %.1f in 1690; %.1f deg from the measured place" % (n, *p, sep(RA, DEC, *p)))
for m, d in ((9, 28), (9, 29), (9, 30), (10, 1), (10, 4), (10, 23)):
    J = jd(1690, m, d, 19.5, PEKING[0])
    lst = (swe.sidtime(J) * 15 + PEKING[0]) % 360
    h = lambda ra, de: math.degrees(math.asin(math.sin(R(PEKING[1])) * math.sin(R(de)) + math.cos(R(PEKING[1])) * math.cos(R(de)) * math.cos(R(lst - ra))))
    eq = {b: swe.calc_ut(J, i, FLAGS | swe.FLG_EQUATORIAL)[0] for b, i in BODIES.items()}
    near = min((sep(RA, DEC, *eq[b][:2]), b) for b in BODIES if b not in ("Sun", "Moon"))
    lit = swe.pheno_ut(J, swe.MOON, FLAGS)[1]
    print("1690-%02d-%02d %s 19:30  star %.0f deg up (Pi Sgr %.0f), Sun %.0f; nearest planet %s %.0f deg; Moon %.0f%% lit, %.0f deg off, %.0f up" % (
        m, d, day_name(jd(1690, m, d)), h(RA, DEC), h(282.8, -21.5), h(*eq["Sun"][:2]), near[1], near[0], 100 * lit, sep(RA, DEC, *eq["Moon"][:2]), h(*eq["Moon"][:2])))


def vsx(kind):
    q = {"-source": "B/vsx/vsx", "-c": "%.4f %.4f" % J2000, "-c.rd": "5", "-out": "_r,Name,Type,max,min", "-out.max": "5000", "Type": kind}
    u = urllib.request.Request("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?" + urllib.parse.urlencode(q), headers={"User-Agent": "research-script/1.0"})
    rows = [l.split("\t") for l in urllib.request.urlopen(u, timeout=90).read().decode().splitlines() if l and l[0] != "#"][3:]
    return [[x.strip() for x in l] for l in rows if len(l) == 5 and not l[2].startswith("NSIN")]


cv = sorted({l[1]: l for k in ("UG*", "N*", "CV*", "ZAND*", "AM*") for l in vsx(k)}.values(), key=lambda l: float(l[0]))
n3 = sum(float(l[0]) < 3 for l in cv)
print("Known novae, dwarf novae and symbiotic stars: %d within 3 deg; expected by chance within 0.4 deg: %.1f" % (n3, n3 * (0.4 / 3)**2))
for l in cv[:16]:
    print("  %.2f deg  %-13s %-7s %s-%s" % (float(l[0]), *l[1:]))
