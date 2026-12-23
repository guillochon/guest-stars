"""Were the "stars" that observers logged once and nobody saw again really asteroids or planets?

Eighteen stars of 1612-1894 stand in the lists of possible novae because one observer measured them and later ones found
nothing there: Scheiner's star in Leo, the star that Hevelius saw the Moon cover in 1678, two of Flamsteed's, one of Lalande's,
two of Bessel's, the stars missing from the sky of the Bonn survey (1853-56), and so on. This asks JPL Horizons where the planets
Uranus and Neptune and every asteroid that can reach about magnitude 10.6 stood on those nights, and lists each that was within
WIDE degrees of the star and no more than 1.5 magnitudes fainter than the observer made it.

Dates are Gregorian; Flamsteed's Julian dates are moved on by ten days. Positions are J2000, those of old catalogs moved from their
own year. Horizons takes one request at a time, so this runs one after another: about 150 requests, a little over a minute.
One control, the star of 10 May 1795 that Lalande logged and that was Neptune, shows that the test finds what is there.

Run:   python research/vanished_stars.py
"""
import json
import math
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import date

WIDE = 3.0
FAINTEST = 10.6  # of an asteroid at its very best, from its H and its perihelion
AGENT = {"User-Agent": "python-urllib"}


def jd(y, m, d):
    return date(y, m, d).toordinal() + 1721424.5


def precess(ra, dec, year):
    """Right ascension and declination of `year` to J2000, in degrees (rigorous IAU 1976 angles, run backward)."""
    t = (year - 2000) / 100
    z1, z2, th = ((2306.2181 * t + .30188 * t * t) / 3600, (2306.2181 * t + 1.09468 * t * t) / 3600,
                  (2004.3109 * t - .42665 * t * t) / 3600)
    # J2000 -> year uses (z1, z2, th); the inverse swaps the first two and changes every sign
    a, d, s = math.radians(ra - z2), math.radians(dec), math.radians(-th)
    A = math.cos(d) * math.sin(a)
    B = math.cos(s) * math.cos(d) * math.cos(a) - math.sin(s) * math.sin(d)
    C = math.sin(s) * math.cos(d) * math.cos(a) + math.cos(s) * math.sin(d)
    return (math.degrees(math.atan2(A, B)) - z1) % 360, math.degrees(math.asin(C))


def hm(h, m, s, dg, mn, sc=0, south=False):
    return 15 * (h + m / 60 + s / 3600), (-1 if south else 1) * (dg + mn / 60 + sc / 3600)


# name, date, J2000 position, magnitude
STARS = [
    ("Scheiner's star in Leo", (1612, 3, 30), hm(9, 37.3, 0, 15, 15), 4),
    ("Hevelius's star behind the Moon (V529 Ori)", (1678, 3, 28), hm(5, 58.4, 0, 20, 15), 6),
    ("Flamsteed, B.F. 2441", (1691, 5, 16), precess(*hm(17, 43, 14, 17, 5, 52, True), 1690), 6),
    ("Flamsteed, B.F. 756", (1696, 2, 1), precess(*hm(5, 20, 0, 56, 22), 1690), 5.5),
    ("d'Agelet's star (WY Sge, known to be a nova)", (1783, 7, 27), hm(19, 32.7, 0, 17, 45), 6),
    ("Lalande 36910", (1793, 7, 10), precess(*hm(19, 20, 59.7, 20, 55, 34, True), 1800), 8),
    ("Bessel in Scorpius", (1824, 6, 28), precess(*hm(16, 13, 59, 14, 33.6, 0, True), 1855), 9),
    ("Bessel in Lyra", (1828, 8, 18), precess(*hm(18, 23, 42, 27, 57, 37), 1825), 9),
    ("Bonn survey in Triangulum", (1853, 9, 30), hm(3, 19.1, 0, 35, 29), 9.5),
    ("Bonn survey, SZ Per", (1853, 11, 30), hm(3, 47.1, 0, 34, 20), 9.5),
    ("Bonn survey, SU Ari", (1854, 9, 4), hm(2, 48.5, 0, 17, 21), 9.5),
    ("U Leo", (1855, 1, 18), hm(10, 24.1, 0, 14, 1), 10.5),
    ("Bonn survey, VZ Gem", (1856, 3, 31), hm(8, 7.7, 0, 30, 51), 8.7),
    ("Baxendell's star (T Boo)", (1860, 4, 9), hm(14, 14.2, 0, 19, 4), 9.7),
    ("Schwab's star (AB Boo)", (1877, 5, 30), hm(14, 7, 0, 20, 45), 4.5),
    ("V360 Her", (1892, 7, 8), hm(17, 0.7, 0, 24, 25), 6.3),
    ("Barnard's star by Venus", (1892, 8, 13), hm(6, 58.7, 0, 17, 2), 7),
    ("CONTROL: Lalande's star, really Neptune", (1795, 5, 10), precess(*hm(14, 12, 1, 11, 21, 0, True), 1800), 8),
    ("Plate star in Ophiuchus", (1893, 7, 1), hm(16, 13.5, 0, 5, 19, 0, True), 11.5),
    ("Shackleton's star in Orion", (1894, 2, 24), hm(5, 58.8, 0, 20, 12), 6.5),
]


def get(url, tries=5):
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60).read().decode()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def bodies():
    """[(Horizons name, label)]: every numbered asteroid whose best magnitude, at a perihelic opposition, is under FAINTEST."""
    q = {"fields": "spkid,full_name,H,q", "sb-kind": "a", "sb-cdata": json.dumps({"AND": ["H|LT|9.2", "q|LT|3.0"]})}
    out = []
    for _, name, H, peri in json.loads(get("https://ssd-api.jpl.nasa.gov/sbdb_query.api?" + urllib.parse.urlencode(q)))["data"]:
        best = float(H) + 5 * math.log10(float(peri) * max(float(peri) - 1, .05))
        if best < FAINTEST:
            out.append((best, name.split()[0] + ";", " ".join(name.split()[:2])))
    return [("799", "Uranus"), ("8", "Neptune")] + [(c, n) for _, c, n in sorted(out)]


def track(code, days):
    """{JD: (ra, dec, magnitude)} from the center of the Earth, J2000."""
    q = {"format": "text", "COMMAND": f"'{code}'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'OBSERVER'",
         "CENTER": "'500@399'", "TLIST": " ".join(f"'{d}'" for d in days), "QUANTITIES": "'1,9'", "ANG_FORMAT": "'DEG'",
         "CSV_FORMAT": "'YES'", "CAL_FORMAT": "'JD'"}
    t = get("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q))
    if "$$SOE" not in t:
        return {}
    out = {}
    for line in t.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines():
        f = [x.strip() for x in line.split(",")]
        out[float(f[0])] = (float(f[3]), float(f[4]), float(f[5]) if re.match(r"-?\d", f[5]) else 99.0)
    return out


def sep(a, b):
    (r1, d1), (r2, d2) = [tuple(map(math.radians, p)) for p in (a, b)]
    return math.degrees(math.acos(min(1, math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(r1 - r2))))


if __name__ == "__main__":
    days = [jd(*d) + .4 for _, d, _, _ in STARS]  # evening in Europe
    hits, seen = {}, 0
    todo = bodies()
    for code, label in todo:
        got = track(code, days)
        if label == "Neptune":  # Horizons has its own body for too short a span; the system center is as good, but has no brightness
            got = {k: (r, d, 7.9) for k, (r, d, _) in got.items()}
        seen += bool(got)
        for J, (name, _, pos, mag) in zip(days, STARS):
            for K, (ra, dec, m) in got.items():
                if abs(K - J) < .01 and sep((ra, dec), pos) < WIDE and m < mag + 1.5:
                    hits.setdefault(name, []).append((round(sep((ra, dec), pos), 2), label, m, round(ra, 2), round(dec, 2)))
    print(f"{seen} of {len(todo)} bodies answered")
    for name, d, pos, mag in STARS:
        print(f"{'-'.join(map(str, d)):11}{name:46}{pos[0]:8.2f}{pos[1]:+7.2f}  mag {mag:4}  ", sorted(hits.get(name, [])) or "nothing near")
