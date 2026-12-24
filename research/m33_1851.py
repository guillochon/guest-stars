"""Which stars did Bindon Stoney measure in the galaxy M33 in 1850-1851?

Stoney's table (Lord Rosse, Phil. Trans. 151, 1861, p. 711) gives the angle and distance of 20 stars from a star alpha. This script
finds the place of alpha, a rotation and a scale that bring the most of them onto stars of Gaia DR3, and says how far the luminous
blue variables Variable B and Variable 83 lie from his stars. The test turns the pattern to other angles, to see how many matches
chance would give. No variable is used in the fit by name.

Run:   python research/m33_1851.py        (about 30 seconds; needs numpy and a connection to the Gaia archive)
"""
import csv
import io
import math
import urllib.parse
import urllib.request

import numpy as np

STARS = {"beta": (215, 0, 51), "gamma": (163, 0, 56), "delta": (160, 2, 56), "epsilon": (178, 3, 7), "zeta": (192, 3, 44),
         "eta": (206, 4, 14), "theta": (224, 4, 58), "mu": (147, 5, 34), "lambda": (179, 5, 56), "kappa": (201, 5, 42),
         "pi": (341, 6, 45), "psi": (357, 4, 42), "rho": (38, 9, 50), "tau": (58, 11, 16), "omega": (161, 5, 20),
         "alpha'": (149, 6, 53), "beta'": (172, 6, 32), "gamma'": (174, 7, 18), "phi": (205, 2, 22)}
NU = (143, 6, 28)  # measured from mu
VARIABLES = {"Variable B": (23.45512, 30.63586), "Variable 83": (23.54554, 30.57711)}  # J2000
CENTER = (23.4621, 30.6602)


def offset(pa, m, s):
    a = math.radians(pa)
    return np.array([(60 * m + s) * math.sin(a), (60 * m + s) * math.cos(a)])


def plane(ra, dec):
    return np.array([(ra - CENTER[0]) * math.cos(math.radians(dec)) * 3600, (dec - CENTER[1]) * 3600]).T


def gaia(limit=17.5):
    q = ("SELECT ra,dec,phot_g_mean_mag FROM gaiadr3.gaia_source WHERE phot_g_mean_mag<%s AND "
         "1=CONTAINS(POINT(ra,dec),CIRCLE(%s,%s,0.35))" % (limit, *CENTER))
    data = urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q)).encode()
    r = urllib.request.Request("https://gea.esac.esa.int/tap-server/tap/sync", data, {"User-Agent": "research-script/1.0"})
    rows = list(csv.DictReader(io.StringIO(urllib.request.urlopen(r, timeout=90).read().decode())))
    return np.array([plane(float(x["ra"]), float(x["dec"])) for x in rows]), [float(x["phot_g_mean_mag"]) for x in rows]


def fit(P, sky, turn, near=15):
    """Try every bright star as alpha; then refine place, rotation and scale by least squares. The best count of matches."""
    a = math.radians(turn)
    R = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    Q = P @ R.T
    best = (0, 0, None)
    for s in sky[np.hypot(*sky.T) < 600]:
        z0, z = s, Q @ np.array([1, 1j])
        c = np.array([1, 0], complex)
        for _ in range(4):
            w = c[0] * z + c[1] + complex(*z0)
            at = np.array([w.real, w.imag]).T
            d = np.hypot(*(at[:, None] - sky[None]).transpose(2, 0, 1))
            k = d.argmin(1)
            ok = d.min(1) < near
            if ok.sum() < 4:
                break
            t = sky[k[ok]] @ np.array([1, 1j]) - complex(*z0)
            c = np.linalg.lstsq(np.array([z[ok], np.ones(ok.sum())]).T, t, rcond=None)[0]
            if not 0.95 < abs(c[0]) < 1.05:
                break
        else:
            if ok.sum() > best[0]:
                best = (int(ok.sum()), abs(c[0]), at, d.min(1), k, math.degrees(np.angle(c[0])))
    return best


def main():
    names = ["alpha"] + list(STARS) + ["nu"]
    P = np.array([(0, 0)] + [offset(*v) for v in STARS.values()] + [offset(*STARS["mu"]) + offset(*NU)])
    sky, mag = gaia()
    b = fit(P, sky, 0)
    print(f"{len(sky)} Gaia stars; {b[0]} of {len(P)} places lie within 15 arcsec of one; scale {b[1]:.3f}, turned by {b[5]:.1f} deg")
    for n, p, d, k in zip(names, b[2], b[3], b[4]):
        print(f"  {n:8s} nearest Gaia star {d:5.1f} arcsec, G = {mag[k]:.1f}")
    for v, (ra, dec) in VARIABLES.items():
        d = np.hypot(*(b[2] - plane(ra, dec)).T)
        print(f"{v}: {d.min():.1f} arcsec from {names[d.argmin()]}")
    print("matches when the pattern is turned by 30, 60 ... 330 deg:", [fit(P, sky, t)[0] for t in range(30, 360, 30)])


if __name__ == "__main__":
    main()
