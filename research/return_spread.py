"""How far the computed returns of the periodic comets may be off: where data/return_spread.json comes from.

The jets of a comet push it a little differently at each passage, and a change of the period stays with it. So the error of the
computed date grows with each return before the earliest one that is matched to a record. Each comet starts at that return, and 64
copies of it are integrated backward with the eight planets. Soon after the start and every perihelion each copy gets a random change of
1/a (its binding to the Sun). The spread is half the range that holds the middle 68% of the copies.

The size of the random change is ours: 3e-7 per AU. The published orbits of Halley's comet follow its returns from 837 to 1910 to within
days with one constant push of the jets, and a larger scatter would have shown (it adds up to about 6 days over 14 returns). For
Ikeya-Zhang the change is scaled so that the return of 459 is off by 2.5 years, for Hasegawa & Nakano (2003) allow "2 or 3 yr".

The spread does not grow evenly. A copy that meets a planet a little sooner or later leaves the others by years, and copies can come
together again for a return or two. The file holds the largest spread so far, so that a range never narrows on the way back.

Starting orbits: JPL Horizons for Halley (240 BCE), Swift-Tuttle (69 BCE) and Tempel-Tuttle (1366); Meyer et al. (2020), table 2, for
Pons-Brooks (245); Hasegawa & Nakano (2003), table 1, for Ikeya-Zhang (877).

Run: uv run --no-project --with scipy,numpy,psutil python research/return_spread.py
"""
import json
import math
import re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import psutil
from previous_visits import GM, K2, get, planets
from scipy.integrate import solve_ivp

OUT = Path(__file__).resolve().parents[1] / "data" / "return_spread.json"
JETS, COPIES = 3e-7, 64
SUN = K2 + GM[0]
# name: (Horizons record or elements (T, q, e, peri, node, i), JD of the starting perihelion, number of earlier returns)
COMETS = {"1P": ("DES=1P;CAP<1650000", 1633907.5, 16), "109P": ("90000981", 1696459.5, 11), "55P": ("90000622", 2220279.5, 15),
          "12P": ((.772882, .954562, 201.409, 254.157, 74.028), 1810801.966, 3),
          "153P": ((.5234004, .9907088, 35.12773, 93.38017, 28.00236), 2041427.2208, 2)}


def start(orbit, t):
    if isinstance(orbit, str):
        txt = get("https://ssd.jpl.nasa.gov/api/horizons.api", **{
            "format": "text", "COMMAND": f"'{orbit}'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'VECTORS'",
            "CENTER": "'500@10'", "START_TIME": f"'JD{t}'", "STOP_TIME": f"'JD{t + 1}'", "STEP_SIZE": "'1d'", "OUT_UNITS": "'AU-D'",
            "VEC_TABLE": "'2'", "REF_PLANE": "'ECLIPTIC'"})
        m = re.search(r"\$\$SOE.*?" + r"\s*".join(rf"{c}\s*=\s*(\S+)" for c in ("X", "Y", "Z", "VX", "VY", "VZ")), txt, re.S)
        return np.array([float(x) for x in m.groups()])
    q, e, w, O, i = orbit
    w, O, i = map(math.radians, (w, O, i))
    p = np.array([math.cos(w) * math.cos(O) - math.sin(w) * math.sin(O) * math.cos(i),
                  math.cos(w) * math.sin(O) + math.sin(w) * math.cos(O) * math.cos(i), math.sin(w) * math.sin(i)])
    s = np.array([-math.sin(w) * math.cos(O) - math.cos(w) * math.sin(O) * math.cos(i),
                  -math.sin(w) * math.sin(O) + math.cos(w) * math.cos(O) * math.cos(i), math.cos(w) * math.sin(i)])
    return np.concatenate([q * p, math.sqrt(K2 * (1 + e) / q) * s])


def pull(t, y):
    """The right-hand side for all copies at once; Mercury's mass is counted with the Sun's."""
    y = y.reshape(-1, 6)
    p, r = planets(t)[1:], y[:, :3]
    d = p - r[:, None]
    acc = -SUN * r / ((r * r).sum(1) ** 1.5)[:, None] - (GM[1:, None] * p / ((p * p).sum(1) ** 1.5)[:, None]).sum(0)
    acc += (GM[1:, None] * d / ((d * d).sum(2) ** 1.5)[..., None]).sum(1)
    return np.concatenate([y[:, 3:], acc], 1).ravel()


def peri(t, y):
    return y[:3] @ y[3:6]  # the first copy, which gets no random change


peri.terminal, peri.direction = True, -1


def spread(name, size=JETS):
    """Perihelion dates (JD) of the unchanged copy, and the spread of the others in years."""
    psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS if psutil.WINDOWS else 10)
    orbit, t, n = COMETS[name]
    past = {"153P": 15000, "109P": 15000, "1P": 9000}.get(name, 3500)  # days from the perihelion of the first copy to the random change, longer than the spread
    z = np.random.default_rng(1).normal(size=(COPIES // 2, n))
    kicks = np.vstack([np.zeros((1, n)), z, -z]) * size
    kw = {"method": "DOP853", "rtol": 1e-9, "atol": 1e-12}
    y = np.tile(start(orbit, t), (COPIES + 1, 1))
    s = solve_ivp(pull, (t, t - 60), y.ravel(), **kw)
    mid, dev = [], []
    for k in range(n):
        t, y = s.t[-1], s.y[:, -1].reshape(-1, 6).copy()
        y[:, 3:] *= np.sqrt(1 - K2 * kicks[:, k] / (y[:, 3:] ** 2).sum(1))[:, None]
        s = solve_ivp(pull, (t, t - 250000), y.ravel(), events=peri, dense_output=True, **kw)
        assert s.status == 1, "no perihelion"
        t0 = s.t[-1]
        if name == "153P" and k == n - 1:
            past = 65000  # its copies spread over more than a century; no change follows the last return
        s2 = solve_ivp(pull, (t0, t0 - past), s.y[:, -1], dense_output=True, **kw)
        grid = np.concatenate([np.arange(t0 + past, t0, -2.), np.arange(t0, t0 - past, -2.)])
        Y = np.stack([(s if g > t0 else s2).sol(g).reshape(-1, 6) for g in grid])
        rv = (Y[..., :3] * Y[..., 3:]).sum(2)
        when = []
        for c in range(1, COPIES + 1):
            hit = np.flatnonzero((rv[:-1, c] > 0) & (rv[1:, c] <= 0))
            if not len(hit):
                when.append(np.nan); continue
            i = int(hit[0])
            when.append(grid[i] + (grid[i + 1] - grid[i]) * rv[i, c] / (rv[i, c] - rv[i + 1, c]))
        lo, hi = np.nanpercentile(when, [16, 84])
        print(name, k + 1, "copies lost", int(np.isnan(when).sum()), flush=True)
        mid.append(t0)
        dev.append((hi - lo) / 2 / 365.25)
        s = s2
    return mid, dev


def job(name):
    size = JETS
    mid, dev = spread(name)
    if name == "153P":
        size *= 2.5 / dev[0]
        mid, dev = spread(name, size)
    return name, size, mid, dev


if __name__ == "__main__":
    out = {}
    with ProcessPoolExecutor(5) as ex:
        for name, size, mid, dev in ex.map(job, COMETS):
            out[name] = [round(float(x), 2) for x in np.maximum.accumulate(dev)]
            print(name, f"change of 1/a {size:.2g} per AU", flush=True)
            for m, d in zip(mid, dev):
                print(f"   year {(m - 1721057.5) / 365.25:9.2f} +/- {d * 365.25:7.1f} days", flush=True)
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
