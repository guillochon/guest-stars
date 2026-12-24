"""Distances from bright stars that readers of the Shanghai newspaper Shenbao measured to the comets of 1881 and 1882.

They are compared with the orbits of JPL Horizons (C/1881 K1 and C/1882 R1, nucleus A). Hours that the paper does not give are
assumed (9 pm in 1881, before dawn in 1882). Local mean time at Shanghai; star places are J2000, as are those asked of Horizons.

Run:   python research/shenbao_comets.py        (about 15 seconds; needs a connection)
"""
import datetime
import math
import re
import urllib.parse
import urllib.request

STARS = {"Polaris": (37.955, 89.264), "Dubhe": (165.932, 61.751), "Kochab": (222.676, 74.156), "Regulus": (152.093, 11.967),
         "Alphard": (141.897, -8.659), "Sirius": (101.287, -16.716)}
# observer, year, month, day, hour, measured distances in degrees
MEASURED = [("Wei", 1881, 7, 1, 21, {"Polaris": 20, "Dubhe": 27.33}),
            ("Dong", 1881, 7, 7, 20, {"Polaris": 12, "Dubhe": 22, "Kochab": 22.5}),
            ("Wei", 1881, 7, 7, 21, {"Polaris": 11.67, "Dubhe": 22.33}),
            ("Dong", 1881, 7, 10, 21, {"Polaris": 10, "Dubhe": 21, "Kochab": 19}),
            ("Dong", 1881, 7, 12, 21, {"Polaris": 9, "Dubhe": 20, "Kochab": 18.17}),
            ("Dong", 1881, 7, 13, 21, {"Polaris": 8.5, "Dubhe": 19.5, "Kochab": 17.67}),
            ("Dong", 1881, 7, 14, 21, {"Polaris": 8, "Dubhe": 19, "Kochab": 16}),
            ("Dong", 1881, 7, 17, 2, {"Polaris": 9.67, "Kochab": 14.33}),
            ("Wei", 1882, 10, 9, 4.8, {"Regulus": 23.5, "Moon": 14}),
            ("Dong", 1882, 10, 17, 4.8, {"Alphard": 14.17, "Regulus": 24.83, "Sirius": 53})]
COMET = {1881: "DES=C/1881 K1;CAP;", 1882: "DES=C/1882 R1-A;CAP;"}


def horizons(body, jd, site=False):
    p = dict(format="text", COMMAND=f"'{body}'", OBJ_DATA="'NO'", MAKE_EPHEM="'YES'", EPHEM_TYPE="'OBSERVER'", CENTER="'500@399'",
             TLIST=f"'{jd:.5f}'", QUANTITIES="'1'", ANG_FORMAT="'DEG'")
    if site:
        p.update(CENTER="'coord@399'", SITE_COORD="'121.47,31.23,0'", COORD_TYPE="'GEODETIC'")
    r = urllib.request.Request("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(p),
                               headers={"User-Agent": "research-script/1.0"})
    t = urllib.request.urlopen(r, timeout=60).read().decode()
    f = re.search(r"\$\$SOE\s*(.*?)\s*\$\$EOE", t, re.S).group(1).split()
    return float(f[-2]), float(f[-1])


def separation(a, b):
    r = math.radians
    return math.degrees(math.acos(math.sin(r(a[1])) * math.sin(r(b[1])) + math.cos(r(a[1])) * math.cos(r(b[1])) * math.cos(r(a[0] - b[0]))))


def main():
    off = {}
    for who, y, m, d, h, dist in MEASURED:
        jd = datetime.date(y, m, d).toordinal() + 1721424.5 + (h - 121.47 / 15) / 24
        c = horizons(COMET[y], jd)
        for s, v in dist.items():
            x = separation(c, horizons("301", jd, True) if s == "Moon" else STARS[s])
            off.setdefault(y, []).append(abs(v - x))
            print(f"{y}-{m:02d}-{d:02d} {who:5s} {s:8s} measured {v:5.1f}  computed {x:5.1f}  off {v - x:+.1f}")
    for y, v in off.items():
        print(y, f"largest error {max(v):.1f} deg; {sum(e <= 1 for e in v)} of {len(v)} within 1 deg")


if __name__ == "__main__":
    main()
