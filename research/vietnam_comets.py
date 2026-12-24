"""Where the known comets stood, seen from Hue, on the days that Vietnamese annals give (1681 to 1885).

The day names of the annals (jiayin, gengwu ...) fix the dates. Places come from JPL Horizons, for local mean time at Hue.

Run:   python research/vietnam_comets.py        (about 10 seconds; needs a connection)
"""
import datetime
import re
import urllib.parse
import urllib.request

SITE = (107.58, 16.47)
STEMS, BRANCHES = "jia yi bing ding wu ji geng xin ren gui".split(), "zi chou yin mao chen si wu wei shen you xu hai".split()
CASES = [("great comet of 1680", "DES=C/1680 V1;CAP;", (1680, 11, 5), 5.0), ("great comet of 1680", "DES=C/1680 V1;CAP;", (1681, 1, 4), 19.0),
         ("great comet of 1680", "DES=C/1680 V1;CAP;", (1681, 4, 18), 20.0), ("C/1689 X1", "DES=C/1689 X1;CAP;", (1689, 12, 8), 5.0),
         ("comet of 1701", "DES=C/1701 U1;CAP;", (1701, 10, 31), 5.0),
         ("comet of 1723", "DES=C/1723 T1;CAP;", (1723, 10, 16), 19.0), ("comet of 1723", "DES=C/1723 T1;CAP;", (1723, 10, 25), 19.0),
         ("great comet of 1882", "DES=C/1882 R1-A;CAP;", (1883, 2, 3), 20.0),
         ("Pons-Brooks", "DES=12P;CAP<1890;", (1884, 1, 25), 18.7),
         ("Barnard", "DES=C/1885 X2;CAP;", (1885, 12, 25), 5.0), ("Fabry", "DES=C/1885 X1;CAP;", (1885, 12, 25), 5.0),
         ("Brooks", "DES=C/1885 Y1;CAP;", (1885, 12, 25), 5.0), ("Venus", "299", (1885, 12, 25), 18.5)]


def horizons(body, jd, what):
    p = dict(format="text", COMMAND=f"'{body}'", OBJ_DATA="'NO'", MAKE_EPHEM="'YES'", EPHEM_TYPE="'OBSERVER'", CENTER="'coord@399'",
             SITE_COORD=f"'{SITE[0]},{SITE[1]},0'", COORD_TYPE="'GEODETIC'", TLIST=f"'{jd:.5f}'", QUANTITIES=f"'{what}'", ANG_FORMAT="'DEG'")
    r = urllib.request.Request("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(p),
                               headers={"User-Agent": "research-script/1.0"})
    t = urllib.request.urlopen(r, timeout=60).read().decode()
    m = re.search(r"\$\$SOE\s*(.*?)\s*\$\$EOE", t, re.S)
    return [float(x) for x in re.findall(r"-?\d+\.\d+", m.group(1).split(":", 1)[1])] if m else t[-600:]


def main():
    for name, body, d, h in CASES:
        n = datetime.date(*d).toordinal() + 1721425  # Julian day number
        jd = n - 0.5 + (h - SITE[0] / 15) / 24
        ra, az, sun = (horizons(body, jd, q) for q in ("1", "4", "23"))
        if isinstance(ra, str):
            print(name, d, ra)
            continue
        a, dec = ra[-2:]
        print(f"{d[0]}-{d[1]:02d}-{d[2]:02d} {STEMS[(n - 1) % 10]}{BRANCHES[(n + 1) % 12]:5s} {h:4.1f}h {name:20s} "
              f"RA {a / 15:5.2f}h dec {dec:+5.1f}  azimuth {az[-2]:5.1f} altitude {az[-1]:5.1f}  from the Sun {sun[-1]:5.1f}")


if __name__ == "__main__":
    main()
