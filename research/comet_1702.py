"""Comet C/1702 H1: JPL's orbit against Bianchini's diary in Rome and the Korean annals. Equinox 1702. Needs the web (JPL Horizons)."""
import math, urllib.parse, urllib.request
q = {"format": "text", "COMMAND": "'DES=C/1702 H1;CAP;NOFRAG'", "EPHEM_TYPE": "'OBSERVER'", "CENTER": "'500@399'",
     "START_TIME": "'1702-04-19 00:00'", "STOP_TIME": "'1702-05-04 00:00'", "STEP_SIZE": "'1h'", "QUANTITIES": "'1,20'",
     "ANG_FORMAT": "'DEG'", "CSV_FORMAT": "'YES'"}
req = urllib.request.Request("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q), headers={"User-Agent": "research-script/1.0"})
rows = [l.split(",") for l in urllib.request.urlopen(req, timeout=50).read().decode().split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()]


def to1702(ra, dec, t=-2.978):
    """Precess J2000 to 1702 (IAU 1976 angles, degrees)."""
    ze, z, th = (math.radians((a * t + b * t * t + c * t**3) / 3600) for a, b, c in ((2306.2181, .30188, .017998), (2306.2181, 1.09468, .018203), (2004.3109, -.42665, -.041833)))
    a, d = math.radians(ra), math.radians(dec)
    x, y, w = math.cos(d) * math.sin(a + ze), math.cos(th) * math.cos(d) * math.cos(a + ze) - math.sin(th) * math.sin(d), math.sin(th) * math.cos(d) * math.cos(a + ze) + math.cos(th) * math.sin(d)
    return math.degrees(math.atan2(x, y) + z) % 360, math.degrees(math.asin(w))


def sep(p, q):
    a, b, c, d = map(math.radians, (*p, *q))
    return math.degrees(math.acos(min(1, math.sin(b) * math.sin(d) + math.cos(b) * math.cos(d) * math.cos(a - c))))


C = {r[0].strip(): to1702(float(r[3]), float(r[4])) for r in rows}
dist = {r[0].strip(): float(r[5]) for r in rows}
dou, niu, nu, xu = (to1702(*p)[0] for p in ((281.414, -26.991), (305.253, -14.781), (311.919, -9.496), (322.890, -5.571)))
print("lodges begin at RA: Dou %.1f, Niu %.1f, Nu %.1f, Xu %.1f" % (dou, niu, nu, xu))
print("hours in Nu:", [k for k, v in C.items() if nu <= v[0] < xu][0::99] + [k for k, v in C.items() if nu <= v[0] < xu][-1:])
for lab, t, p in (("Bianchini 20 Apr, 13h", "1702-Apr-21 00:00", (290.67, 21.17)), ("Bianchini 21 Apr, 11h", "1702-Apr-21 22:00", (278.0, 17.33))):
    print(lab, "orbit %.1f %+.1f" % C[t], "observed %.1f %+.1f" % p, "apart %.1f" % sep(C[t], p))
for lab, p in (("Korea 23 Apr as printed, 10 du east of Dou, 49 du from the pole", (dou + 9.86, 90 - 48.3)), ("the same, west", (dou - 9.86, 90 - 48.3)), ("west, 79 du", (dou - 9.86, 90 - 77.9))):
    k = min(C, key=lambda k: sep(C[k], p)); print(lab, "RA %.1f Dec %+.1f" % p, "nearest %.1f deg at" % sep(C[k], p), k)
for t in ("1702-Apr-21 19:00", "1702-Apr-22 19:00", "1702-Apr-27 15:00"): print(t, "UT RA %.1f Dec %+.1f" % C[t], "distance", dist[t])
print("closest", min(dist.items(), key=lambda x: x[1]))
