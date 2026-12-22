"""The visits before last of the great comets: where data/visits.json comes from.

Each comet's orbit, from JPL Horizons 300 days before its observed perihelion, is integrated
backward with the eight planets to its previous perihelion. Horizons itself does not go back
beyond 1599 for these comets. Beyond 50 AU the comet follows a Kepler ellipse about the center of
mass of the solar system; planets follow Standish's approximate elements for 3000 BCE to 3000 CE.

The spread of dates comes from the uncertainty of 1/a, the comet's binding to the Sun:
JPL's formal error, or 5e-5 per AU where JPL gives none, with 2e-5 per AU added in quadrature for the
push of the comet's own jets, which these orbits leave out. That allowance is ours; for
Hale-Bopp it amounts to 33 years, about the gap between our date and the published 2215 BCE.

Checks made on 2026-12-21: from Yeomans & Kiang's elements for 240 BCE the integration puts Halley's
perihelion of 315 BCE 7 days from theirs; and it puts the last return of the great comet of
1861 (C/1861 J1) in Apr 1499, give or take 1.5 years, against the comet of 1500 that Hasegawa &
Nakano (1995) identify with it.

Needs scipy, numpy and psutil, which the package does not. Run: python research/previous_visits.py
"""
import json
import math
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import psutil
from scipy.integrate import solve_ivp

OUT = Path(__file__).resolve().parents[1] / "data" / "visits.json"
COMETS = {  # designation: name on the page
    "C/1769 P1": "Messier's comet of 1769", "C/1807 R1": "the great comet of 1807",
    "C/1811 F1": "the great comet of 1811", "C/1858 L1": "Donati's comet of 1858",
    "C/1861 J1": "the great comet of 1861",
    "C/1881 K1": "the great comet of 1881", "C/1969 Y1": "Comet Bennett of 1970",
    "C/1995 O1": "Comet Hale–Bopp of 1997", "C/2004 F4": "Comet Bradfield of 2004",
    "C/2020 F3": "Comet NEOWISE of 2020", "C/2025 A6": "Comet Lemmon of 2025"}
NO_SIGMA, JETS = 5e-5, 2e-5  # per AU
K2 = .01720209895 ** 2
# a, e, I, L, long. of perihelion, node; their rates per century; b, c, s, f; Sun/planet mass
P = np.array([
    (.38709843, .20563661, 7.00559432, 252.25166724, 77.45771895, 48.33961819, 0, .00002123, -.00590158, 149472.67486623, .15940013, -.12214182, 0, 0, 0, 0, 6023600),
    (.72332102, .00676399, 3.39777545, 181.9797085, 131.76755713, 76.67261496, -26e-8, -5107e-8, .00043494, 58517.8156026, .05679648, -.27274174, 0, 0, 0, 0, 408523.7),
    (1.00000018, .01673163, -.00054346, 100.46691572, 102.93005885, -5.11260389, -3e-8, -3661e-8, -.01337178, 35999.37306329, .3179526, -.24123856, 0, 0, 0, 0, 328900.56),
    (1.52371243, .09336511, 1.85181869, -4.56813164, -23.91744784, 49.71320984, 97e-8, 9149e-8, -.00724757, 19140.29934243, .45223625, -.26852431, 0, 0, 0, 0, 3098708),
    (5.20248019, .0485359, 1.29861416, 34.33479152, 14.27495244, 100.29282654, -2864e-8, 18026e-8, -.00322699, 3034.90371757, .18199196, .13024619, -.00012452, .0606406, -.35635438, 38.35125, 1047.3486),
    (9.54149883, .05550825, 2.49424102, 50.07571329, 92.86136063, 113.63998702, -3065e-8, -32044e-8, .00451969, 1222.11494724, .54179478, -.25015002, .00025899, -.13434469, .87320147, 38.35125, 3497.898),
    (19.18797948, .0468574, .77298127, 314.20276625, 172.43404441, 73.96250215, -20455e-8, -155e-7, -.00180155, 428.49512595, .09266985, .05739699, .00058331, -.97731848, .17689245, 7.67025, 22902.98),
    (30.06952752, .00895439, 1.7700552, 304.22289287, 46.68158724, 131.78635853, 6447e-8, 818e-8, .000224, 218.46515314, .01009938, -.00606302, -.00041348, .68346318, -.10162547, 7.67025, 19412.24)])
GM = K2 / P[:, 16]
MT = K2 + GM.sum()


def planets(t):
    """Heliocentric positions of the planets, in AU, on the J2000 ecliptic."""
    T = (t - 2451545) / 36525
    a, e, i, L, w, O = (P[:, k] + P[:, k + 6] * T if k < 2 else np.radians(P[:, k] + P[:, k + 6] * T) for k in range(6))
    f = np.radians(P[:, 15] * T)
    M = L - w + np.radians(P[:, 12] * T * T + P[:, 13] * np.cos(f) + P[:, 14] * np.sin(f))
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = M + e * np.sin(M)
    for _ in range(8):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    x, y, w = a * (np.cos(E) - e), a * np.sqrt(1 - e * e) * np.sin(E), w - O
    cw, sw, ci, si, cO, sO = np.cos(w), np.sin(w), np.cos(i), np.sin(i), np.cos(O), np.sin(O)
    return np.stack([(cw * cO - sw * sO * ci) * x + (-sw * cO - cw * sO * ci) * y,
                     (cw * sO + sw * cO * ci) * x + (-sw * sO + cw * cO * ci) * y, sw * si * x + cw * si * y], -1)


def rhs(t, y):
    p, r = planets(t), y[:3]
    d = p - r
    acc = -K2 * r / (r @ r) ** 1.5 + (GM[:, None] * (d / ((d * d).sum(1) ** 1.5)[:, None]
                                                    - p / ((p * p).sum(1) ** 1.5)[:, None])).sum(0)
    return np.concatenate([y[3:], acc])


def sun(t):
    """The Sun's position and velocity about the center of mass."""
    def f(t):
        return -(GM[:, None] * planets(t)).sum(0) / MT
    return f(t), f(t + .5) - f(t - .5)


def jump(t, y):
    """From an inbound comet to the same distance on its way out after the previous perihelion."""
    s, vs = sun(t)
    r, v = y[:3] + s, y[3:] + vs
    R = np.linalg.norm(r)
    a = -MT / 2 / (v @ v / 2 - MT / R)
    h, n = np.cross(r, v), math.sqrt(MT / a ** 3)
    ev = np.cross(v, h) / MT - r / R
    e = np.linalg.norm(ev)
    E = math.acos((1 - R / a) / e)
    u = ev / e
    w = np.cross(h / np.linalg.norm(h), u)
    t2 = t - (2 * math.pi - 2 * (E - e * math.sin(E))) / n
    b, k = a * math.sqrt(1 - e * e), n / (1 - e * math.cos(E))
    s, vs = sun(t2)
    return t2, np.concatenate([a * (math.cos(E) - e) * u + b * math.sin(E) * w - s,
                               -a * math.sin(E) * k * u + b * math.cos(E) * k * w - vs])


def previous(t, y, R=50.):
    """The date (JD) of the perihelion before the one that the comet at (t, y) is falling toward."""
    def far(t, y):
        return np.linalg.norm(y[:3]) - R

    def peri(t, y):
        return y[:3] @ y[3:]
    far.terminal = peri.terminal = True
    kw = {"method": "DOP853", "rtol": 1e-10, "atol": 1e-13}
    s = solve_ivp(rhs, (t, t - 80000), y, events=far, **kw)
    assert s.status == 1, "did not reach 50 AU"
    t, y = jump(s.t[-1], s.y[:, -1])
    s = solve_ivp(rhs, (t, t - 60000), y, events=peri, **kw)
    assert s.status == 1, "no perihelion"
    return s.t[-1]


def get(url, **q):
    for k in range(6):
        try:
            return urllib.request.urlopen(url + "?" + urllib.parse.urlencode(q), timeout=60).read().decode()
        except urllib.error.HTTPError as e:
            if e.code != 503:
                raise
            time.sleep(2 + 2 * k)
    raise RuntimeError("Horizons is busy")


def year(jd):
    """Fractional Julian-calendar year, with 1 BCE = 0."""
    return (jd - 1721057.5) / 365.25


def visit(des):
    psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS if psutil.WINDOWS else 10)
    d = json.loads(get("https://ssd-api.jpl.nasa.gov/sbdb.api", sstr=des, **{"full-prec": "true"}))
    el = {x["name"]: x for x in d["orbit"]["elements"]}
    tp, a = float(el["tp"]["value"]), float(el["q"]["value"]) / (1 - float(el["e"]["value"]))
    per = el.get("per") or {}
    formal = 2 / 3 * float(per["sigma"]) / float(per["value"]) / a if per.get("sigma") else None
    sigma = math.hypot(formal if formal is not None else NO_SIGMA, JETS)
    q = {"format": "text", "COMMAND": f"'DES={d['object']['spkid']};'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'",
         "EPHEM_TYPE": "'VECTORS'", "CENTER": "'500@10'", "START_TIME": f"'JD{tp - 300}'", "STOP_TIME": f"'JD{tp - 299}'",
         "STEP_SIZE": "'1d'", "OUT_UNITS": "'AU-D'", "VEC_TABLE": "'2'", "REF_PLANE": "'ECLIPTIC'"}
    txt = get("https://ssd.jpl.nasa.gov/api/horizons.api", **q)
    m = re.search(r"\$\$SOE\s*([\d.]+).*?" + r"\s*".join(rf"{c}\s*=\s*(\S+)" for c in ("X", "Y", "Z", "VX", "VY", "VZ")), txt, re.S)
    assert m, txt[-300:]
    t, y = float(m.group(1)), np.array([float(x) for x in m.groups()[1:]])
    out = []
    for k in (0, -1, 1):  # change 1/a at a fixed place and direction of motion
        z = y.copy()
        z[3:] *= math.sqrt(1 - K2 * k * sigma / (y[3:] @ y[3:]))
        out.append(year(previous(t, z)))
    mid, spread = out[0], (abs(out[1] - out[0]) + abs(out[2] - out[0])) / 2
    return {"designation": des, "name": COMETS[des], "seen": int(re.search(r"\d{4}", COMETS[des]).group()),
            "year": round(mid, 1), "sigma": round(spread, 1), "formal": formal is not None}


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        rows = sorted(ex.map(visit, COMETS), key=lambda r: r["year"])
    for r in rows:
        print(r)
    OUT.write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
