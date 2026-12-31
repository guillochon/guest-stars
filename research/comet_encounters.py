"""Do the planets come close enough to scatter the comets that the page follows? (finding 278)

Each comet is integrated with the eight planets from the orbits of its own returns (JPL Horizons, one for each return where it has
them; Meyer et al. 2020 for Pons-Brooks in 245; Hasegawa & Nakano 2003 for Ikeya-Zhang in 877), and every close pass is listed, in AU
and in Hill radii of the planet (0.355 AU for Jupiter). A period is that of the orbit about the center of mass, at the far end of the orbit.

The long-period comets of data/visits.json are followed to 50 AU on both sides of the visit that was seen, then through the visit
before it, for trial orbits spread over two standard deviations of its date: 33 for each, and 352 for Hale-Bopp.

Left out: the push of the comets' own jets. So a run of many returns drifts from the true dates (Ikeya-Zhang by years), and the
passes are only as good as the dates. For Ikeya-Zhang in 1273 the orbit is changed until it arrives on the recorded date. Planets follow Standish's approximate elements. De Cheseaux's comet (C/1743 X1) is not
integrated, for JPL has only a parabola; for it, as for the others, the least distance between the orbits is given.

Needs scipy, numpy and psutil. Run: python research/comet_encounters.py   (some minutes on 12 cores, at low priority)
"""
import json
import math
import os
import re
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import psutil  # noqa: E402
from previous_visits import GM, K2, MT, OUT, P, get, jump, planets, rhs, sun, year  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402
from scipy.optimize import brentq  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402

CACHE = Path(tempfile.gettempdir()) / "comet_encounters.json"
NAMES = "Mercury Venus Earth Mars Jupiter Saturn Uranus Neptune".split()
HILL = P[:, 0] * np.cbrt(1 / P[:, 16] / 3)
KW = {"method": "DOP853", "rtol": 1e-10, "atol": 1e-13, "dense_output": True}
LINKED = ["1P", "109P", "55P", "12P", "153P"]
SHORT = ["2P", "8P", "13P", "4P", "54P", "5D", "27P", "6P", "17P", "122P"]  # seen by eye before 1900: 60 years each way
MEYER_245 = {"q": .772882, "e": .954562, "w": 201.409, "O": 254.157, "i": 74.028, "tp": 1810801.966, "epoch": 1810801.966}
HN_877 = {"q": .5234004, "e": .9907088, "w": 35.12773, "O": 93.38017, "i": 28.00236, "tp": 2041427.2208, "epoch": 2041427.2208}

FEB_1273 = 2186056.5   # 5 February 1273: Hasegawa & Nakano 2003


def horizons(command):
    time.sleep(1)
    return get("https://ssd.jpl.nasa.gov/api/horizons.api", format="text", COMMAND=f"'{command}'", OBJ_DATA="'YES'", MAKE_EPHEM="'NO'")


def elements(txt):
    return {k: float(re.search(rf"\b{x}=\s*([-\d.E+]+)", txt).group(1))
            for k, x in {"epoch": "EPOCH", "e": "EC", "q": "QR", "tp": "TP", "O": "OM", "w": "W", "i": "IN"}.items()}


def orbits():
    if CACHE.exists():
        return json.loads(CACHE.read_text())
    out = {}
    for des in LINKED + SHORT + ["D/1770 L1", "C/1743 X1"] + [v["designation"] for v in json.loads(OUT.read_text(encoding="utf-8"))]:
        txt = horizons(f"DES={des};")
        rec = [(int(a), int(b)) for a, b in re.findall(r"^\s+(9\d{7})\s+(-?\d+)\s", txt, re.M)]
        if rec and des not in LINKED:
            rec = [r for r in rec if r[1] >= 1600][:1]
        out[des] = [elements(horizons(f"{r};")) for r, _ in rec] if rec else [elements(txt)]
    CACHE.write_text(json.dumps(out))
    return out


def state(d):
    q, e = d["q"], d["e"]
    w, O, i = (math.radians(d[k]) for k in ("w", "O", "i"))
    p = np.array([math.cos(w) * math.cos(O) - math.sin(w) * math.sin(O) * math.cos(i),
                  math.cos(w) * math.sin(O) + math.sin(w) * math.cos(O) * math.cos(i), math.sin(w) * math.sin(i)])
    s = np.array([-math.sin(w) * math.cos(O) - math.cos(w) * math.sin(O) * math.cos(i),
                  -math.sin(w) * math.sin(O) + math.cos(w) * math.cos(O) * math.cos(i), math.cos(w) * math.sin(i)])
    a = q / (1 - e)
    n = math.sqrt(K2 / a ** 3)
    M = ((d["epoch"] - d["tp"]) * n + math.pi) % (2 * math.pi) - math.pi
    E = brentq(lambda E: E - e * math.sin(E) - M, -3.3, 3.3, xtol=1e-15)
    b, k = a * math.sqrt(1 - e * e), n / (1 - e * math.cos(E))
    return np.concatenate([a * (math.cos(E) - e) * p + b * math.sin(E) * s, -a * math.sin(E) * k * p + b * math.cos(E) * k * s])


def at(t):
    """planets() for an array of times: times x planets x 3."""
    T = ((np.asarray(t) - 2451545) / 36525)[:, None]
    a, e = (P[:, k] + P[:, k + 6] * T for k in (0, 1))
    i, L, w, O = (np.radians(P[:, k] + P[:, k + 6] * T) for k in (2, 3, 4, 5))
    f = np.radians(P[:, 15] * T)
    M = L - w + np.radians(P[:, 12] * T * T + P[:, 13] * np.cos(f) + P[:, 14] * np.sin(f))
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = M + e * np.sin(M)
    for _ in range(6):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    x, y, w = a * (np.cos(E) - e), a * np.sqrt(1 - e * e) * np.sin(E), w - O
    cw, sw, ci, si, cO, sO = np.cos(w), np.sin(w), np.cos(i), np.sin(i), np.cos(O), np.sin(O)
    return np.stack([(cw * cO - sw * sO * ci) * x + (-sw * cO - cw * sO * ci) * y,
                     (cw * sO + sw * cO * ci) * x + (-sw * sO + cw * cO * ci) * y, sw * si * x + cw * si * y], -1)


def binding(t, y):
    """1/a about the center of mass, per AU; negative when the comet is not bound."""
    s, vs = sun(t)
    v = y[3:] + vs
    return 2 / np.linalg.norm(y[:3] + s) - v @ v / MT


def passes(s):
    """Each pass by a planet along a solution: planet, JD, AU, Hill radii."""
    lo, hi = sorted((s.t[0], s.t[-1]))
    out = []
    for g in np.array_split(np.arange(lo, hi, 2.), max(1, int((hi - lo) / 20000))):
        g = np.concatenate([[max(lo, g[0] - 2)], g, [min(hi, g[-1] + 2)]])
        D = np.linalg.norm(at(g) - s.sol(g)[:3].T[:, None], axis=2)
        for k in range(8):
            d = D[:, k]
            for j in np.flatnonzero((d[1:-1] < d[:-2]) & (d[1:-1] <= d[2:]) & (d[1:-1] < (1.3 if k > 3 else .3))) + 1:
                u = np.linspace(g[j - 1], g[j + 1], 401)
                m = np.linalg.norm(at(u)[:, k] - s.sol(u)[:3].T, axis=1)
                out.append((NAMES[k], float(u[m.argmin()]), float(m.min()), float(m.min() / HILL[k])))
    return out


def low():
    psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS if psutil.WINDOWS else 10)


def at_perihelion(d):
    t, y = d["epoch"], state(d)
    if abs(t - d["tp"]) > .01:
        s = solve_ivp(rhs, (t, d["tp"]), y, **KW)
        t, y = s.t[-1], s.y[:, -1]
    return t, y


def returns(job, start=None):
    """Follow a comet over n returns, back (way -1) or forward."""
    name, d, way, n = job

    def turn(t, y):
        return y[:3] @ y[3:]
    turn.terminal = True
    (t, y), out = start or at_perihelion(d), []
    for _ in range(n):
        s = solve_ivp(rhs, (t, t + way * 40), y, **KW)
        near = passes(s)
        for sign in (-1, 1):   # the far end of the orbit, then the next perihelion
            turn.direction = way * sign
            s = solve_ivp(rhs, (s.t[-1], s.t[-1] + way * 150000), s.y[:, -1], events=turn, **KW)
            near += passes(s)
            if sign == -1:
                b = binding(s.t[-1], s.y[:, -1])
        t, y = s.t[-1], s.y[:, -1]
        out.append((t, b, near))
    return name, d and d["tp"], way, out


def aimed(job):
    """One return, with 1/a at the start changed until the next perihelion falls on the recorded date."""
    name, d, way, goal = job
    t, y = at_perihelion(d)
    v2 = y[3:] @ y[3:]

    def go(x):
        v = y.copy()
        v[3:] *= math.sqrt(1 - K2 * x / v2)
        q = np.linalg.norm(v[:3])
        a = 1 / (2 / q - v[3:] @ v[3:] / K2)
        return returns((name, None, way, 1), (t, v))[3][0], a
    x0, (r0, a) = 0., go(0.)
    x1 = 2 / 3 * (r0[0] - goal) * way / (365.25 * a ** 2.5)
    for _ in range(6):
        r1, _ = go(x1)
        if abs(r1[0] - goal) < 3:
            break
        x0, x1, r0 = x1, x1 - (r1[0] - goal) * (x1 - x0) / (r1[0] - r0[0]), r1
    return name, d["tp"], way, x1, r1


def far(t, y):
    return np.linalg.norm(y[:3]) - 50


far.terminal, far.direction = True, 1


def seen(job):
    """The visit that was seen: 1/a at 50 AU before and after it, the passes, and the state at 50 AU on the way in."""
    name, d, spread = job
    t, y = at_perihelion(d)
    legs = [solve_ivp(rhs, (t, t + way * 80000), y, events=far, **KW) for way in (-1, 1)]
    b = [binding(s.t[-1], s.y[:, -1]) for s in legs]
    return name, b, passes(legs[0]) + passes(legs[1]), t, legs[0].t[-1], legs[0].y[:, -1], b[0] ** 2.5 * 2 / 3 * spread


def before(job):
    """The visit before, for trial orbits z standard deviations from the middle: z, year, least distance from Jupiter, 1/a before it."""
    name, t0, t, y, size, zs = job
    T, Y = [], []
    for z in zs:
        v = y.copy()
        v[3:] *= math.sqrt(1 - K2 * z * size / (v[3:] @ v[3:]))
        a, b = jump(t, v)
        T.append(a)
        Y.append(b)
    T, n, leg = np.array(T), len(zs), 2 * abs(t0 - t) * 1.03

    def pull(u, y):
        y = y.reshape(n, 6)
        p, r = at(T + u), y[:, :3]
        d = p - r[:, None]
        a = -K2 * r / ((r * r).sum(1) ** 1.5)[:, None] + (GM[:, None] * (d / ((d * d).sum(2) ** 1.5)[..., None]
                                                                        - p / ((p * p).sum(2) ** 1.5)[..., None])).sum(1)
        return np.concatenate([y[:, 3:], a], 1).ravel()
    s = solve_ivp(pull, (0, -leg), np.array(Y).ravel(), **KW | {"rtol": 1e-9, "atol": 1e-12})
    end = s.y[:, -1].reshape(n, 6)
    least, r0, when = np.full(n, 99.), np.full(n, 99.), np.zeros(n)
    for u in -np.arange(leg / 2 - 2500, leg / 2 + 2500, 2.):   # Jupiter's distance is crossed within 2500 days of the perihelion
        x = s.sol(u).reshape(n, 6)[:, :3]
        least = np.minimum(least, np.linalg.norm(at(T + u)[:, 4] - x, axis=1))
        r = np.linalg.norm(x, axis=1)
        when, r0 = np.where(r < r0, T + u, when), np.minimum(r, r0)
    return name, [(z, year(w), m, binding(T[i] - leg, end[i])) for i, (z, w, m) in enumerate(zip(zs, when, least))]


def lexell(job):
    d, way, z = job
    y = state(d)
    y[3:] *= math.sqrt(1 - K2 * z * 1e-5 / (y[3:] @ y[3:]))
    s = solve_ivp(rhs, (d["epoch"], d["epoch"] + way * 4200), y, **KW)
    return z, way, binding(s.t[-1], s.y[:, -1]), [p for p in passes(s) if p[0] in ("Earth", "Jupiter")]


def gap(d):
    """Least distance between the comet's orbit and those of the giant planets, whatever the dates."""
    nu = np.linspace(-2.95, 2.95, 9000)
    r = d["q"] * (1 + d["e"]) / (1 + d["e"] * np.cos(nu))
    w, O, i = (math.radians(d[k]) for k in ("w", "O", "i"))
    u = nu + w
    X = np.stack([r * (np.cos(O) * np.cos(u) - np.sin(O) * np.sin(u) * np.cos(i)),
                  r * (np.sin(O) * np.cos(u) + np.cos(O) * np.sin(u) * np.cos(i)), r * np.sin(u) * np.sin(i)], 1)
    tree = cKDTree(X[(r > 0) & (r < 35)])
    return {NAMES[k]: round(float(tree.query(at(d["tp"] + np.linspace(0, 365.25 * P[k, 0] ** 1.5, 8000))[:, k])[0].min()), 2) for k in range(4, 8)}


def date(jd):
    y = math.floor(year(jd - (10 if jd > 2299160 else 0)))
    return str(y) if y >= 1 else f"{1 - y} BCE"


def main():
    low()
    el, visits = orbits(), json.loads(OUT.read_text(encoding="utf-8"))
    jobs = [("1P", el["1P"][0], -1, 16)] + [("1P", d, -1, 1) for d in el["1P"][1:]]
    jobs += [("109P", d, -1, n) for d, n in zip(el["109P"], (11, 2, 12, 1, 1))]
    jobs += [("55P", d, -1, n) for d, n in zip(el["55P"], (15, 10, 5, 3))]
    jobs += [("12P", el["12P"][0], -1, 8), ("12P", MEYER_245, -1, 3), ("12P", MEYER_245, 1, 16)]
    jobs += [("153P", el["153P"][1], -1, 1), ("153P", el["153P"][0], -1, 1), ("153P", HN_877, 1, 1), ("153P", HN_877, -1, 1)]
    for c in SHORT:
        d = el[c][0]
        n = max(1, round(60 / (d["q"] / (1 - d["e"])) ** 1.5))
        jobs += [(c, d, -1, n), (c, d, 1, n)]
    with ProcessPoolExecutor(12, initializer=low) as ex:
        runs = [ex.submit(returns, j) for j in sorted(jobs, key=lambda j: -j[3])]
        aim = [ex.submit(aimed, j) for j in (("153P", el["153P"][0], -1, FEB_1273), ("153P", HN_877, 1, FEB_1273))]
        lex = [ex.submit(lexell, (el["D/1770 L1"][0], way, z)) for way in (-1, 1) for z in (-1, 0, 1)]
        first = list(ex.map(seen, [(v["designation"], el[v["designation"]][0], v["sigma"]) for v in visits]))
        trials = []
        for name, _, _, t0, t, y, size in first:
            for zs in np.array_split(np.linspace(-2, 2, 352 if name == "C/1995 O1" else 33), 11 if name == "C/1995 O1" else 1):
                trials.append(ex.submit(before, (name, t0, t, y, size, zs)))
        for f in runs:
            name, tp, way, out = f.result()
            print(f"{name} from {date(tp)} {'back' if way < 0 else 'forward'}:", " ".join(f"{date(t)} ({b ** -1.5:.1f} yr)" for t, b, _ in out))
            for p, t, au, hill in (p for x in out for p in x[2]):
                if hill < 3 and p != "Mercury":
                    print(f"    {p} {date(t)}: {au:.4f} AU, {hill:.2f} Hill radii")
        for f in aim:
            name, tp, way, x, (t, b, near) = f.result()
            print(f"{name} from {date(tp)}, 1/a changed by {x:.1e} per AU to reach {year(t):.2f}: ({b ** -1.5:.1f} yr)",
                  [(p, round(year(u), 1), round(au, 2), round(h, 2)) for p, u, au, h in near if p != "Mercury"])
        print("Lexell: change of 1/a (1e-5 per AU), way, 1/a at the end, passes")
        for f in lex:
            z, way, b, near = f.result()
            print("   ", z, way, round(b, 4), [(p, date(t), round(au, 4)) for p, t, au, _ in near])
        prior = {}
        for f in trials:
            name, rows = f.result()
            prior.setdefault(name, []).extend(rows)
    for name, b, near, *_ in first:
        a = np.array(prior[name])
        w = np.exp(-a[:, 0] ** 2 / 2)
        w /= w.sum()
        print(f"{name}: period {b[0] ** -1.5:.0f} yr before the visit seen, {b[1] ** -1.5:.0f} after (1/a {b[1] / b[0] - 1:+.0%});",
              "passes", [(p, round(au, 2)) for p, _, au, h in near if h < 3])
        print(f"    visit before: {len(a)} trials, least distance from Jupiter {a[:, 2].min():.2f} AU; share within a Hill radius "
              f"{w[a[:, 2] < HILL[4]].sum():.3f}, within 0.1 AU {w[a[:, 2] < .1].sum():.3f}; not bound before it {w[a[:, 3] <= 0].sum():.3f}")
    print("Least distance between the orbits, AU")
    for c in LINKED + ["C/1743 X1"] + [v["designation"] for v in visits]:
        print("   ", c, gap(el[c][0]), gap(el[c][-1]) if len(el[c]) > 1 else "")


if __name__ == "__main__":
    main()
