"""Smallest arc of the zodiac holding the five naked-eye planets, from JPL Horizons, for given windows.

The years are astronomical (-1952 is 1953 BCE) and the dates Julian. Longitudes are of the date.
Run: python research/planet_gatherings.py
"""
import concurrent.futures as cf
import re
import time
import urllib.parse as p
import urllib.request as u


def jd(y, m, d):
    if m <= 2:
        y -= 1
        m += 12
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d - 1524.5


def cal(j):
    z = int(j + .5)
    b = z + 1524
    c = int((b - 122.1) / 365.25)
    d = int(365.25 * c)
    e = int((b - d) / 30.6001)
    m = e - 1 if e < 14 else e - 13
    return (c - 4716 if m > 2 else c - 4715, m, b - d - int(30.6001 * e))


# name: astronomical year, month, day (Julian calendar), days, step
W = {"1953": (-1952, 2, 10, 35, 1), "1576": (-1575, 11, 20, 45, 1), "1059": (-1058, 5, 10, 40, 1),
     "205": (-204, 5, 5, 50, 1), "185": (-184, 3, 10, 40, 1), "QiHuan": (-684, 1, 1, 15700, 5), "750": (750, 7, 1, 150, 1), "768": (768, 6, 1, 130, 1),
     "967": (967, 3, 1, 100, 1), "1186": (1186, 7, 20, 90, 1), "1524": (1524, 1, 10, 70, 1),
     "1624": (1624, 7, 1, 100, 1), "1725": (1725, 1, 20, 90, 1), "1861": (1861, 8, 1, 70, 1)}
B = {"Me": "199", "Ve": "299", "Ma": "4", "Ju": "5", "Sa": "6", "Su": "10"}


def g(a):
    k, b = a
    y, m, d, n, st = W[k]
    j = jd(y, m, d)
    q = {"format": "text", "COMMAND": f"'{B[b]}'", "OBJ_DATA": "'NO'", "EPHEM_TYPE": "'OBSERVER'",
         "CENTER": "'500@399'", "START_TIME": f"'JD {j}'", "STOP_TIME": f"'JD {j + n}'",
         "STEP_SIZE": f"'{st} d'", "QUANTITIES": "'31'", "CSV_FORMAT": "'YES'", "CAL_FORMAT": "'JD'"}
    err = ""
    for t in range(5):
        try:
            w = u.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?" + p.urlencode(q), timeout=40).read().decode()
            r = re.search(r"\$\$SOE\n(.*?)\$\$EOE", w, re.S)
            if r:
                rows = [x.split(",") for x in r[1].strip().split("\n")]
                return a, [(float(x[0]), float(x[3])) for x in rows]
            return a, w[-300:]
        except Exception as e:
            err = str(e)
            time.sleep(2 + t)
    return a, err


D = dict(cf.ThreadPoolExecutor(2).map(g, [(k, b) for k in W for b in B]))
for k in W:
    bad = [b for b in B if isinstance(D[k, b], str)]
    if bad:
        print(k, bad, D[k, bad[0]][:200])
        continue
    best = []
    for i in range(len(D[k, "Me"])):
        L = [D[k, b][i][1] for b in ("Me", "Ve", "Ma", "Ju", "Sa")]
        S = sorted(L)
        gap = max((S[(n + 1) % 5] - S[n]) % 360 for n in range(5))
        best.append((360 - gap, i, [round(x) for x in L], round(D[k, "Su"][i][1])))
    print("##", k)
    seen = []
    for b in sorted(best):
        if all(abs(b[1] - q) > 40 for q in seen):
            seen.append(b[1])
            print("  span", round(b[0], 1), cal(D[k, "Me"][b[1]][0]), "Me Ve Ma Ju Sa", b[2], "Sun", b[3])
        if len(seen) >= (5 if k == "QiHuan" else 2):
            break
