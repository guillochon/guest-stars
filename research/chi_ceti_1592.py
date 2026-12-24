"""How far is Chi Ceti from Zeta Ceti, the star beside which the guest star of 1592 stood? Places from the Bright Star Catalogue (bsc.tsv,
fetched by richer_1673.py), J2000; the proper motion since 1592 is allowed for."""
import csv, math, os
R = [l.rstrip("\n").split("\t") for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "bsc.tsv"), encoding="utf8") if l.strip() and not l.startswith("#")]
H = [x.strip() for x in R[0]]
def f(x):
    try: return float(x)
    except ValueError: return 0.0
S = []
for r in R[1:]:
    d = dict(zip(H, (x.strip() for x in r)))
    try: a = [float(x) for x in d["RAJ2000"].split()]; b = [float(x) for x in d["DEJ2000"].replace("-", "").replace("+", "").split()]
    except (ValueError, KeyError): continue
    if len(a) < 3 or len(b) < 3: continue
    de = (b[0] + b[1] / 60 + b[2] / 3600) * (-1 if "-" in d["DEJ2000"] else 1); T = 1592 - 2000
    ra = 15 * (a[0] + a[1] / 60 + a[2] / 3600) + f(d["pmRA"]) * T / 3600 / math.cos(math.radians(de))
    S.append((d["Name"], ra, de + f(d["pmDE"]) * T / 3600, f(d["Vmag"])))
z = next(s for s in S if "Zet Cet" in s[0])
def sep(p, q):
    a, b, c, d = map(math.radians, (p[1], p[2], q[1], q[2])); return math.degrees(math.acos(min(1, math.sin(b) * math.sin(d) + math.cos(b) * math.cos(d) * math.cos(a - c))))
for s in sorted(S, key=lambda s: sep(z, s)):
    if sep(z, s) < 3: print(s[0], "magnitude", s[3], "%.2f degrees from Zeta Ceti" % sep(z, s))
