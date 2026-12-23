"""Could anyone have seen the supernova that left Vela Junior, and is it in the register?

Suherli et al. (2026) put the remnant at 1.41 +/- 0.14 kpc and 1,600 to 3,300 years old, so the star
exploded between about 1300 BCE and 400 CE. This script works out
1. how bright it was, for a range of supernovae and of dust;
2. how high it rose over the capitals that kept records, with precession;
3. which guest stars in the register fall in the window, and whether any stood near the place.

    python research/vela_junior.py
"""
import csv
import math
from pathlib import Path

RA, DEC = 133.0, -46.33          # RX J0852.0-4622, J2000
LO, HI = -1300, 400              # the window
NOW = 2026
PLACES = {"Memphis": 29.8, "Babylon": 32.5, "Anyang": 36.1, "Luoyang": 34.7, "Chang'an": 34.3, "Alexandria": 31.2, "Rome": 41.9}
ROOT = Path(__file__).parents[1]


def precess(ra: float, dec: float, year: float) -> tuple[float, float]:
    """J2000 coordinates to the equinox of `year` (IAU 1976 angles, good to well under a degree here)."""
    t = (year - 2000) / 100
    zeta = math.radians((2306.2181 * t + 0.30188 * t**2 + 0.017998 * t**3) / 3600)
    z = math.radians((2306.2181 * t + 1.09468 * t**2 + 0.018203 * t**3) / 3600)
    th = math.radians((2004.3109 * t - 0.42665 * t**2 - 0.041833 * t**3) / 3600)
    a, d = math.radians(ra), math.radians(dec)
    x = math.cos(d) * math.sin(a + zeta)
    y = math.cos(th) * math.cos(d) * math.cos(a + zeta) - math.sin(th) * math.sin(d)
    s = math.sin(th) * math.cos(d) * math.cos(a + zeta) + math.cos(th) * math.sin(d)
    return math.degrees(math.atan2(x, y) + z) % 360, math.degrees(math.asin(s))


def azimuth(dec: float, lat: float, alt: float) -> float | None:
    """Azimuth east of north at which a star climbs through altitude `alt`."""
    d, f, h = map(math.radians, (dec, lat, alt))
    c = (math.sin(d) - math.sin(f) * math.sin(h)) / (math.cos(f) * math.cos(h))
    return math.degrees(math.acos(c)) if abs(c) <= 1 else None


def bearing(ra1: float, dec1: float, ra2: float, dec2: float) -> tuple[float, float]:
    """Separation, and position angle of point 2 from point 1 (north 0, east 90)."""
    a, b, c, d = map(math.radians, (ra1, dec1, ra2, dec2))
    sep = math.acos(math.sin(b) * math.sin(d) + math.cos(b) * math.cos(d) * math.cos(c - a))
    pa = math.atan2(math.sin(c - a), math.cos(b) * math.tan(d) - math.sin(b) * math.cos(c - a))
    return math.degrees(sep), math.degrees(pa) % 360


def main() -> None:
    print("1. Peak magnitude at 1.41 kpc")
    mod = 5 * math.log10(1410 / 10)
    for m in (-16, -17, -18):
        print(f"   M = {m}: " + ", ".join(f"{m + mod + av:+.1f} with {av} mag of dust" for av in (0, 1, 2, 3)))
    print("2. Greatest altitude, and the azimuth where it climbs past 5 degrees")
    for y in (-1300, -800, -300, 107, 181, 400):
        ra, dec = precess(RA, DEC, y)
        print(f"   {y:6d}: RA {ra:5.1f} dec {dec:5.1f}  " + "; ".join(
            f"{p} {90 - lat + dec:.0f}" + (f" (az {azimuth(dec, lat, 5):.0f})" if 90 - lat + dec > 5 else "") for p, lat in PLACES.items()))
    print("3. The Bow (Hu), whose arrow and stars run from delta CMa to pi Pup, and where the remnant lies from it (south-east is 135)")
    p = precess(RA, DEC, 107)
    for n, ra, dec in (("delta CMa", 107.10, -26.39), ("eta CMa", 111.02, -29.30), ("epsilon CMa", 104.66, -28.97), ("pi Pup", 109.29, -37.10), ("Canopus", 95.99, -52.70)):
        s, pa = bearing(*precess(ra, dec, 107), *p)
        print(f"   from {n}: {s:.0f} degrees away, toward position angle {pa:.0f}")
    print("4. Novae, supernovae and unclear stars in the register inside the window")
    with (ROOT / "data" / "timeline.csv").open(encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if LO <= int(r["year"]) <= HI and r["type"] in ("nova", "supernova", "uncertain")]
    print(f"   {len(rows)} rows")
    for r in rows:
        if r["cultures"].split("|")[0] in ("China", "Babylonia", "Assyria", "Egypt") and r["type"] != "uncertain" or "south" in (r["title"] + r["detail"]).lower():
            print(f"   {r['year']:>5} {r['when'][:12]:12} {r['title'][:60]} | {r['detail'][:120]}")


if __name__ == "__main__":
    main()
