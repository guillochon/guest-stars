"""Finding 283: could each glow, meteor swarm and comet be seen on its date, with the Moon and the Sun where they were?

1. The Moon on nights with a glow or a swarm of meteors, against chance, by source region.
2. Comets whose record names a star group: was the place up in a dark sky on that date, and in the direction that the record gives?

Star groups come from the sky maps of the page (`egs.timeline.sky`), places from data/observers.csv and data/places.csv. Dates
before 15 October 1582 are Julian. Needs pyswisseph beside the project:

Run: PYTHONPATH=src uv run --no-project --with pyswisseph python research/moon_and_sun.py
"""
import collections, csv, math, re, sys
from pathlib import Path

import swisseph as swe

from egs import places
from egs.timeline import sky

F = swe.FLG_MOSEPH
MONTHS = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
SWARM = re.compile(r"(?i)like rain|swarm|shower|countless|many (small )?(stars|meteors)|hundreds|innumerable|crisscross|in all directions|small (stars|meteors)|stars fell")
POINTS = {p: i * 45 for i, p in enumerate("north northeast east southeast south southwest west northwest".split())}


def day(y, m, d, h=0.0):
    a = y + 1 if y < 0 else y
    return swe.julday(a, m, d, h, swe.GREG_CAL if (y, m, d) >= (1582, 10, 15) else swe.JUL_CAL)


def date(j):
    y, m, d, h = swe.revjul(j, swe.JUL_CAL if j < 2299160.5 else swe.GREG_CAL)
    return y, m, d, h


def altaz(j, lat, lon, ra, dec):
    h = math.radians(swe.sidtime(j) * 15 + lon - ra)
    p, d = math.radians(lat), math.radians(dec)
    alt = math.asin(math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(h))
    az = math.atan2(-math.sin(h) * math.cos(d), math.sin(d) * math.cos(p) - math.cos(d) * math.sin(p) * math.cos(h))
    return math.degrees(alt), math.degrees(az) % 360


def body(j, b):
    return swe.calc_ut(j, b, F | swe.FLG_EQUATORIAL)[0][:2]


def of_date(ra, dec, j):
    """J2000 to the equinox of the date, by precession in longitude alone (good to a fraction of a degree)."""
    lon, lat, _ = swe.cotrans((ra, dec, 1), 23.44)
    t = (j - 2451545) / 36525
    r, d, _ = swe.cotrans(((lon + 1.3969 * t + 0.00031 * t * t) % 360, lat, 1), -(23.4393 - 0.013 * t))
    return r, d


def phase(j):
    """Days since new Moon, on a scale of 29.53."""
    e = (swe.calc_ut(j, swe.MOON, F)[0][0] - swe.calc_ut(j, swe.SUN, F)[0][0]) % 360
    return e / 360 * 29.5306


def night(j0, lat, lon, depth=-9):
    """Times of dark sky, every 20 minutes, in the night that begins on the civil day j0 (0h UT)."""
    noon = j0 + 0.5 - lon / 360
    return [t for i in range(72) if altaz(t := noon + i / 72, lat, lon, *body(t, swe.SUN))[0] < depth]


def load():
    table, seen = places.places(), places.observers()
    for r in csv.DictReader(open(places.DATA / "timeline.csv", encoding="utf-8")):
        m = re.fullmatch(r"([A-Z][a-z]{2}) (\d+)", r["when"])
        if m:
            y, c = int(r["year"]), r["cultures"].split("|")[0]
            o = seen.get((y, r["when"], r["title"]))
            p = (o[0]["lat"], o[0]["lon"]) if o else tuple(places.usual_place(table, c, y)[2:4]) if c in table else (35, 60)
            yield r | {"y": y, "j": day(y, MONTHS[m[1]], int(m[2])), "lat": p[0], "lon": p[1]}


def moonlit(e):
    """Share of the dark hours of that night with the Moon over 10 degrees high and more than half lit."""
    n = night(e["j"], e["lat"], e["lon"])
    lit = [t for t in n if swe.pheno_ut(t, swe.MOON, F)[1] > 0.5 and altaz(t, e["lat"], e["lon"], *body(t, swe.MOON))[0] > 10]
    return len(lit) / len(n) if n else None


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    E = list(load())
    print("1. THE MOON: nights by days since new Moon (0-3, 4-7, ... 26-29), and the share within 3 days of full")
    G = {"glows": lambda e: e["type"] == "sky" and re.search(r"(?i)red|fire|flame|blood|aurora|glow|light|spear|ray", e["title"]) and not re.search(r"(?i)sun\b|halo|moon|rainbow|day\b", e["title"]),
         "swarms": lambda e: e["type"] == "meteor" and SWARM.search(e["title"] + " " + e["detail"]),
         "other meteors": lambda e: e["type"] == "meteor" and not SWARM.search(e["title"] + " " + e["detail"])}
    for name, pick in G.items():
        for c in ("China", "Korea", "Japan", "Europe", "Islamic world", "all"):
            X = [e for e in E if pick(e) and (c == "all" or c in e["cultures"].split("|"))]
            if len(X) < 12:
                continue
            a = [phase(e["j"] + 0.5 + 0.35 - e["lon"] / 360) for e in X]
            h = collections.Counter(int(v // 3.7) for v in a)
            full = sum(abs(v - 14.77) <= 3 for v in a)
            print(f"  {name:14} {c:14} {len(X):4}  {[h[i] for i in range(8)]}  near full {full} (even spread: {len(X) * 6 / 29.53:.0f})")
    print("   swarms with a bright Moon up for most of the night:")
    for e in E:
        if G["swarms"](e) and (s := moonlit(e)) is not None and s >= 0.7:
            print(f"   {e['y']} {e['when']} [{e['cultures']}] {e['title'][:60]} | Moon {phase(e['j'] + .85 - e['lon'] / 360):.0f} d, up {s:.0%}")
    print("2. COMETS")
    n = 0
    for e in E:
        if e["type"] != "comet" or not (S := sky(e)):
            continue
        n += 1
        s = S[0]
        text = e["title"] + ". " + e["detail"]
        ra, dec = of_date(s["ra"], s["dec"], e["j"])
        sun = body(e["j"] + 0.5, swe.SUN)
        el = math.degrees(math.acos(max(-1, min(1, math.sin(math.radians(dec)) * math.sin(math.radians(sun[1])) + math.cos(math.radians(dec)) * math.cos(math.radians(sun[1])) * math.cos(math.radians(ra - sun[0]))))))
        T = night(e["j"], e["lat"], e["lon"]) + night(e["j"] - 1, e["lat"], e["lon"])
        A = [altaz(t, e["lat"], e["lon"], ra, dec) for t in T]
        up = [(a, z) for a, z in A if a > -s["r"] / 2]
        w = re.search(r"\b(?:in|from|out of|at) the (north-?east|south-?east|north-?west|south-?west|east|west|north|south)(?:ern sky|ern)?\b", text)
        bad = []
        if not up or max(a for a, _ in up) < 5:
            bad.append(f"highest in the dark {max(a for a, _ in A):.0f}")
        if el < 18 + s["r"] / 2 and s["r"] < 15:
            bad.append(f"{el:.0f} from the Sun")
        if w and up and s["r"] < 15:
            q = POINTS[w[1].replace("-", "")]
            off = min(abs((z - q + 180) % 360 - 180) for a, z in up)
            if off > 50:
                bad.append(f"never nearer than {off:.0f} to the {w[1]}")
        if bad:
            print(f"  {e['y']} {e['when']} [{e['cultures'][:40]}] {e['title'][:50]} | {s['name']} | {'; '.join(bad)}")
    print("  comets tested:", n)
