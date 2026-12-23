"""Do comets of the register that nobody has tied to a known comet come back at even intervals, on one orbit?

Dates alone cannot tell: with a comet every two years or so, any period of a century or more fits something. A returning comet must
also keep its orbit. So each record with a season and a named place in the sky is compared with 20,000 random orbits (all directions,
perihelion 0.15 to 1.5 AU, near-parabolic). For each orbit we ask how well a comet on it, bright enough for the eye and clear of the Sun,
could stand at the place named on the date given, whatever the day of its perihelion, and pass the other places the text names.

A set of three or more records is scored by the natural log of a Bayes factor, "one comet" against "unrelated comets", in two parts:
  orbit   mean over the orbits of the product of the records' fits, each fit scaled to a mean of 1;
  timing  how close each interval is to the mean period (3% scatter, as for Halley and C/1743 X1) against the local rate of comets,
          with a cost for each return that nobody recorded.
The search tries very many sets, so the score means nothing by itself. It is compared with the best score found when the years are shuffled
among records of about the same age, which keeps each record's season and place and every bias of the catalogs, and breaks only the spacing.

Controls: the same search with the known periodic comets put back, their names unused; and the score of runs of Halley's own records.

Result of 2026-12-22 (finding 108): nothing beyond chance, and a weak test. Halley's 20 usable returns together do not pass the 95% level.

Needs numpy and psutil. Run: python research/comet_periods.py [shuffles] [seed of the orbits]   (some minutes, at low priority)
"""
import hashlib
import json
import math
import os
import re
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")  # the work is split over processes instead
import numpy as np  # noqa: E402
import psutil  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from egs.timeline import unpack, when_of  # noqa: E402

D = math.pi / 180
NORB, BLOCK, LAST = 20000, 1000, 1700          # orbits; last year of the search (later comets have orbits of their own)
H0, MLIM, ELONG = 4.5, 4.5, 15    # absolute magnitude, limit for the eye, least distance from the Sun (deg)
FLOOR = .05                       # share of places that are wrong, or name something else
KNOWN = re.compile(r"Halley|Swift|Tempel|Pons|Ikeya|1744|Crommelin|La Hire|Encke|Biela")


def load():
    page = (ROOT / "out/timeline/index.html").read_text(encoding="utf-8")
    ev = unpack(json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', page, re.S).group(1)))
    arcs = json.JSONDecoder().raw_decode(page[re.search(r"ARCS = ", page).end():])[0]
    linked = {p["i"]: a["name"] for a in arcs if a["kind"] == "comet" for p in a["pts"]}
    out = []
    for i, e in enumerate(ev):
        if e.get("computed") or e["type"] != "comet" or e["year"] > LAST or e["grade"] == "story" or not e["sky"]:
            continue
        t, h = when_of(e)
        if h > .13:               # the season is needed: a month or two at most
            continue
        m = re.search(r"\b[A-Z][a-z]{2} (\d{1,2})$", e["when"])
        if m:                     # when_of gives the middle of the month
            t, h = t + (int(m.group(1)) - 15.5) / 365.25, 0
        first = [s for s in e["sky"] if s["name"] in e["title"]] or e["sky"]
        rest = [s for s in e["sky"] if s is not first[0]][:4]
        out.append({"t": t + (1 if e["year"] < 0 else 0), "h": h, "year": e["year"], "when": e["when"], "title": e["title"], "first": first[0], "rest": rest,
                    "known": linked.get(i) or (KNOWN.search(e["title"] + e["name"]) or [None])[0], "where": e["cultures"]})
    return out


def unit(s):
    """An equatorial place (J2000) as an ecliptic unit vector."""
    a, d, o = s["ra"] * D, s["dec"] * D, 23.4393 * D
    x, y, z = math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)
    return np.array([x, y * math.cos(o) + z * math.sin(o), z * math.cos(o) - y * math.sin(o)], np.float32)


def earth(t):
    """The Earth's heliocentric place on the J2000 ecliptic, for a Julian (from 1582 Gregorian) fractional year."""
    n = 1721057.5 + t * 365.25 - 2451545 - (10 if t > 1582.79 else 0)
    g = (357.528 + .9856003 * n) * D
    lon = (280.460 + .9856474 * n + 1.915 * math.sin(g) + .02 * math.sin(2 * g) - 1.397 * n / 36525) * D
    r = 1.00014 - .01671 * math.cos(g)
    return np.array([-r * math.cos(lon), -r * math.sin(lon), 0], np.float32)


def orbits(rng, tau, NORB):
    """Heliocentric places, orbits x days from perihelion x 3, and distances, of random parabolas."""
    q = rng.uniform(.15, 1.5, NORB)
    w, O, i = rng.uniform(0, 2 * np.pi, NORB), rng.uniform(0, 2 * np.pi, NORB), np.arccos(rng.uniform(-1, 1, NORB))
    W = .0364911624 * tau[None, :] / (q * np.sqrt(q))[:, None]
    Y = np.cbrt(W / 2 + np.sqrt(W * W / 4 + 1))
    s = Y - 1 / Y                 # tan(v/2), from Barker's equation: s^3 + 3s = W
    r = q[:, None] * (1 + s * s)
    x, y = q[:, None] * (1 - s * s), 2 * q[:, None] * s
    cw, sw, cO, sO, ci, si = np.cos(w), np.sin(w), np.cos(O), np.sin(O), np.cos(i), np.sin(i)
    P = np.stack([cw * cO - sw * sO * ci, cw * sO + sw * cO * ci, sw * si], 1)
    Q = np.stack([-sw * cO - cw * sO * ci, -sw * sO + cw * cO * ci, cw * si], 1)
    return (x[..., None] * P[:, None] + y[..., None] * Q[:, None]).astype(np.float32), r.astype(np.float32)


def fits(recs, seed=1):
    """records x orbits: how well each orbit suits each record, scaled to a mean of 1."""
    out = np.concatenate([block(recs, np.random.default_rng([seed, k])) for k in range(NORB // BLOCK)], 1)
    return out / out.mean(1, keepdims=True)


def block(recs, rng):
    """fits() for one block of orbits, small enough to stay in the processor's cache."""
    step, tau = 5, np.arange(-100, 181, 5.)
    pos, r = orbits(rng, tau, BLOCK)
    mag = (H0 + 10 * np.log10(r)).astype(np.float32)
    out = np.empty((len(recs), BLOCK), np.float32)
    for k, e in enumerate(recs):
        total = 0
        for t in ([e["t"]] if e["h"] < .02 else [e["t"] - e["h"] / 2, e["t"] + e["h"] / 2]):
            def look(days):
                E = earth(t + days / 365.25)
                d = pos - E
                dist = np.sqrt((d * d).sum(-1))
                sun = -E / np.linalg.norm(E)
                seen = (mag + 5 * np.log10(dist) < MLIM) & (d @ sun < math.cos(ELONG * D) * dist)
                return d, dist, seen
            d, dist, seen = look(0)
            def fit(d, dist, s, extra):
                c = np.clip(d @ unit(s) / dist, -1, 1)
                return np.exp(-np.arccos(c) ** 2 / (2 * (math.hypot(s["r"], extra) * D) ** 2))
            f = seen * (FLOOR + (1 - FLOOR) * fit(d, dist, e["first"], 5))
            if e["rest"]:         # the other places: at any time from 10 days before to 60 days after
                best = [np.zeros_like(f) for _ in e["rest"]]
                for days in range(-10, 61, 15):
                    d2, dist2, seen2 = look(days)
                    n = days // step
                    for b, s in zip(best, e["rest"]):
                        g = seen2 * fit(d2, dist2, s, 5)
                        if n >= 0:
                            np.maximum(b[:, :g.shape[1] - n], g[:, n:], out=b[:, :g.shape[1] - n])
                        else:
                            np.maximum(b[:, -n:], g[:, :n], out=b[:, -n:])
                for b in best:
                    f *= .15 + .85 * b
            total = total + f.mean(1)
        out[k] = total
    return out


PMIN = float(os.environ.get("PMIN", 40))  # years; set PMIN=100 to look for long periods alone
PMAX, SCAT = 800, .03             # years; scatter of one interval as a fraction of the period
HIT = .7                          # chance that a return is in our list


def low():
    psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS if psutil.WINDOWS else 10)


def part(job):
    """One piece of the work, kept on disk so that a stopped run can go on where it was."""
    path, what, *args = job
    if not path.exists():
        tmp = path.with_suffix(f".{os.getpid()}.npy")
        np.save(tmp, fits(*args) if what == "fits" else pair(*args))
        os.replace(tmp, path)
    return path


def pair(fpath, rows):
    """Log of the mean product of fits of each record in rows with every two others, over half of the orbits."""
    F = np.load(fpath)[:, :NORB // 2]
    return np.stack([np.log(np.maximum((F * F[i]) @ F.T / F.shape[1], 1e-12)) for i in rows]).astype(np.float32)


def tables(ex, recs, seed):
    """The fits, and the triples made from them."""
    key = hashlib.sha1((Path(__file__).read_text(encoding="utf-8").split("def low")[0] + repr(recs) + str(seed)).encode()).hexdigest()[:12]
    d = Path(tempfile.gettempdir()) / f"comet_periods_{key}"
    d.mkdir(exist_ok=True)
    cut = [list(range(k, min(k + 6, len(recs)))) for k in range(0, len(recs), 6)]
    F = np.concatenate([np.load(p) for p in ex.map(part, [(d / f"f{c[0]}.npy", "fits", [recs[i] for i in c], seed) for c in cut])])
    np.save(d / "F.npy", F)
    print("fits done", flush=True)
    return F, np.concatenate([np.load(p) for p in ex.map(part, [(d / f"g{c[0]}.npy", "pair", d / "F.npy", c) for c in cut])])


def shuffled(path, T, seeds):
    """The best score of each shuffle of the years."""
    F = np.load(path + "_F.npy")
    G = np.load(path + "_G.npy", mmap_mode="r")
    frac, whole, best = T % 1, np.floor(T), []
    for seed in seeds:
        o = np.argsort(whole + np.random.default_rng(seed).normal(0, 100, len(T)))
        t = np.empty_like(T)
        t[o] = np.sort(whole)
        best.append(search(t + frac, F, G)[0][0])
    return best


def rate(T):
    """Comets per year around each record, for the chance of a hit."""
    return np.array([(np.abs(T - t) < 100).sum() / (min(t + 100, LAST) - max(t - 100, T.min())) for t in T])


def timing(t, m, R):
    """Log Bayes factor of the dates t with m[k] revolutions in gap k, the period integrated out; R holds the rates at t[1:]."""
    m = np.asarray(m, float)
    gaps, n = np.diff(t), m.sum()
    P = (t[-1] - t[0]) / n
    s = SCAT * P
    out = -math.log(P * math.log(PMAX / PMIN)) + math.log(s * math.sqrt(2 * math.pi / n))
    out += (-(gaps - m * P) ** 2 / (2 * s * s * m) - np.log(s * np.sqrt(2 * math.pi * m)) - np.log(R)).sum()
    return out + len(m) * math.log(HIT) + (n - len(m)) * math.log(1 - HIT)


def search(T, F, G, keep=600):
    """The best sets of three, grown one return at a time while the score rises."""
    n, R = len(T), rate(T)
    order = np.argsort(T)
    found = []
    for m1, m2 in ((1, 1), (1, 2), (2, 1)):
        for j in range(n):
            a = order[T[order] < T[j] - PMIN * m1 * .9]
            b = order[T[order] > T[j] + PMIN * m2 * .9]
            if not len(a) or not len(b):
                continue
            g1, g2 = (T[j] - T[a])[:, None], (T[b] - T[j])[None]
            P = (g1 + g2) / (m1 + m2)
            s = SCAT * P
            ti = (-np.log(P * math.log(PMAX / PMIN)) + np.log(s * math.sqrt(2 * math.pi / (m1 + m2)))  # timing(), for all pairs at once
                  - (g1 - m1 * P) ** 2 / (2 * s * s * m1) - (g2 - m2 * P) ** 2 / (2 * s * s * m2) - np.log(s * s * 2 * math.pi * math.sqrt(m1 * m2))
                  - math.log(R[j]) - np.log(R[b][None]) + 2 * math.log(HIT) + (m1 + m2 - 2) * math.log(1 - HIT))
            sc = np.where((P > PMIN) & (P < PMAX), ti + G[j][np.ix_(a, b)], -99)
            for u in np.argsort(sc, axis=None)[-8:]:
                x, y = divmod(int(u), len(b))
                found.append((float(sc[x, y]), (int(a[x]), j, int(b[y])), (m1, m2)))
    found = sorted(found, reverse=True)[:keep]
    out, new = {}, found
    for sc, ids, m in found:
        out[ids] = (sc, m)
    while new:
        nxt = []
        for sc, ids, m in new:
            P = (T[ids[-1]] - T[ids[0]]) / sum(m)
            prod = F[list(ids)].prod(0)
            for side in (0, 1):
                for k in (1, 2):
                    want = T[ids[-1]] + k * P if side else T[ids[0]] - k * P
                    near = np.flatnonzero(np.abs(T - want) < .12 * P * k)
                    for c, g in zip(near, F[near] @ prod / F.shape[1]):
                        ids2, m2 = (ids + (int(c),), m + (k,)) if side else ((int(c),) + ids, (k,) + m)
                        t = T[list(ids2)]
                        s2 = timing(t, m2, R[list(ids2[1:])]) + math.log(max(float(g), 1e-12))
                        if s2 > sc and ids2 not in out:
                            out[ids2] = (s2, m2)
                            nxt.append((s2, ids2, m2))
        new = nxt
    return sorted(((s, ids, m) for ids, (s, m) in out.items()), reverse=True)


def show(recs, F, found, T, top):
    used, k = [], 0
    for s, ids, m in found:
        if any(len(set(ids) & u) >= 2 for u in used):
            continue
        used.append(set(ids))
        g = math.log(F[list(ids)].prod(0).mean())
        print(f"  {s:6.2f} (orbit {g:5.2f}) P={(T[ids[-1]] - T[ids[0]]) / sum(m):5.1f} gaps {[round(float(x), 1) for x in np.diff(T[list(ids)])]} revs {m}")
        for i in ids:
            e = recs[i]
            print(f"        {e['year']:5d} {e['when']:9s} {e['title'][:52]:52s} {[e['first']['name']] + [x['name'] for x in e['rest']]} {e['known'] or ''}")
        k += 1
        if k == top:
            return


def main():
    low()
    nsh, seed = (int(sys.argv[k]) if len(sys.argv) > k else d for k, d in ((1, 200), (2, 1)))
    recs = load()
    T = np.array([e["t"] for e in recs])
    with ProcessPoolExecutor(10, initializer=low) as ex:
        F, G = tables(ex, recs, seed)
        print(len(recs), "records with a season and a place;", sum(bool(e["known"]) for e in recs), "of known periodic comets", flush=True)
        print("orbits that fit a record, median:", round(float(np.median(1 / (F ** 2).mean(1))) * NORB))
        print("CONTROL, known comets included")
        show(recs, F, search(T, F, G), T, 6)
        H = [i for i in np.argsort(T) if "Halley" in str(recs[i]["known"])]
        R, power = rate(T), {}
        for n in range(3, len(H) + 1):
            power[n] = []
            for k in range(len(H) - n + 1):
                ids = H[k:k + n]
                m = np.round(np.diff(T[ids]) / 76.7)
                power[n].append(timing(T[ids], m, R[ids[1:]]) + math.log(F[ids].prod(0).mean()))
        free = [i for i, e in enumerate(recs) if not e["known"]]
        recs, F, T = [recs[i] for i in free], F[free], T[free]
        G = G[np.ix_(free, free, free)]
        found = search(T, F, G)
        print("COMETS NOT TIED TO A KNOWN ONE:", len(recs))
        show(recs, F, found, T, 10)
        sys.stdout.flush()
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            path = str(Path(tmp) / "x")
            np.save(path + "_F.npy", F)
            np.save(path + "_G.npy", G)
            jobs = [range(k, min(k + 2, nsh)) for k in range(0, nsh, 2)]
            b = []
            for x in ex.map(shuffled, [path] * len(jobs), [T] * len(jobs), jobs):
                b += x
                print(*(f"{v:.2f}" for v in x), end=" ", flush=True)
            print()
    b = np.array(b)
    top, bar = found[0][0], np.quantile(b, .95)
    print("Halley's records alone, runs of n returns that pass the 95% level of the shuffles:",
          ", ".join(f"{n}: {sum(x > bar for x in v)}/{len(v)}" for n, v in power.items()))
    print("score of runs of n returns, median:", ", ".join(f"{n}: {np.median(v):.1f}" for n, v in power.items()))
    print(f"{nsh} shuffles: best score median {np.median(b):.2f}, 90% {np.quantile(b, .9):.2f}, 95% {np.quantile(b, .95):.2f}, "
          f"max {b.max():.2f}; {(b >= top).mean():.3f} of them reach the best real score, {top:.2f}")


if __name__ == "__main__":
    main()
