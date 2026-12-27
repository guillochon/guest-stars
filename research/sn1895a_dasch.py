"""SN 1895A on Harvard plates that DASCH has scanned (data release 7): needs numpy, and curl for the public web service.

    python research/sn1895a_dasch.py CACHE_FOLDER

Cuts 20' around Max Wolf's place for the star (AN 226, 77: 5.09 s east and 11.1" south of the core of NGC 4424) out of each
plate, measures the darkening within 9 pixels (13") of that place and of the APASS stars around it, and fits a line of B
magnitude against the logarithm of the darkening. The error is the scatter of the stars about the line. Hoffleit (1939)
gives 12.5 for the evening of 17 April 1895, 13.3 for 10 May (both from these telescopes) and 14.0 for 5 June (not scanned).
"""
import base64
import csv
import gzip
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

API = "https://api.starglass.cfa.harvard.edu/public/dasch/dr7/"
RA, DEC = 186.8195, 9.4175
PLATES = {"b11227": "1894-05-23", "i12693": "1895-04-18", "b13252": "1895-05-11", "i12879": "1895-05-11",
          "i14545": "1896-02-26", "i14834": "1896-04-09", "i17950": "1897-04-21"}  # dates in UT


def ask(endpoint, body, path):
    if not path.exists():
        subprocess.run(["curl", "-sSf", "-m", "80", "-H", "content-type: application/json", "-d", json.dumps(body),
                        API + endpoint, "-o", str(path)], check=True)
    return json.loads(path.read_text(encoding="utf-8"))


def image(raw):
    """The first picture of a FITS file."""
    raw, at = gzip.decompress(base64.b64decode(raw)), 0
    while True:
        head, end = {}, False
        while not end:
            block, at = raw[at:at + 2880].decode("ascii", "replace"), at + 2880
            for i in range(0, 2880, 80):
                card = block[i:i + 80]
                if card.startswith("END"):
                    end = True
                    break
                if card[8] == "=":
                    head[card[:8].strip()] = card[10:].split("/")[0].strip(" '")
        if int(head.get("NAXIS", 0)):
            shape = [int(head[f"NAXIS{i + 1}"]) for i in range(int(head["NAXIS"]))][::-1]
            kind = {"8": ">u1", "16": ">i2", "32": ">i4", "-32": ">f4", "-64": ">f8"}[head["BITPIX"]]
            a = np.frombuffer(raw, kind, int(np.prod(shape)), at).reshape(shape).astype(float)
            return a * float(head.get("BSCALE", 1)) + float(head.get("BZERO", 0))


def pixel(ra, dec):
    """Of a cutout: 835 pixels wide, 0.0004 degrees each, tangent projection about its center."""
    r, d, d0 = math.radians(ra - RA), math.radians(dec), math.radians(DEC)
    c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(r)
    x = math.degrees(math.cos(d) * math.sin(r) / c)
    y = math.degrees((math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(r)) / c)
    return 417 - x / .0004, 417 + y / .0004


def measure(a, x, y):
    """Darkening above the ring around a place, and its noise."""
    yy, xx = np.ogrid[:a.shape[0], :a.shape[1]]
    d = np.hypot(xx - x, yy - y)
    ring = a[(d > 17) & (d < 27)]
    sky = np.median(ring)
    return (a[d < 9] - sky).sum(), 1.4826 * np.median(abs(ring - sky)) * math.sqrt((d < 9).sum())


def center(a, x, y):
    x0, y0 = x, y
    for _ in range(4):
        i, j = round(x), round(y)
        b = a[j - 8:j + 9, i - 8:i + 9]
        w = np.clip(b - np.percentile(b, 70), 0, None)
        yy, xx = np.mgrid[j - 8:j + 9, i - 8:i + 9]
        x, y = (w * xx).sum() / w.sum(), (w * yy).sum() / w.sum()
    return (x, y) if math.hypot(x - x0, y - y0) < 5 else (x0, y0)


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    stars = []
    for r in csv.DictReader(ask("querycat", {"refcat": "apass", "ra_deg": RA, "dec_deg": DEC, "radius_arcsec": 590}, cache / "cat.json")):
        x, y = pixel(float(r["ra_deg"]), float(r["dec_deg"]))
        # APASS stars of ordinary color; the brightest is a blend, and the galaxy is left out
        if (r["ref_text"].startswith("APASS") and 11.5 < float(r["stdmag"]) < 16 and 0.2 < float(r["color"] or 9) < 1.3
                and 40 < x < 795 and 40 < y < 795 and math.hypot(x - 417, y - 417) > 70):
            stars.append((float(r["stdmag"]), x, y))
    for plate, date in PLATES.items():
        a = image(ask("cutout", {"plate_id": plate, "solution_number": 0, "center_ra_deg": RA, "center_dec_deg": DEC}, cache / f"{plate}.json"))
        got = [(m, *measure(a, *center(a, x, y))) for m, x, y in stars]
        m, q = np.array([(m, -2.5 * math.log10(f)) for m, f, e in got if f > 4 * e]).T
        keep = np.ones(len(m), bool)
        for _ in range(4):
            line = np.polyfit(q[keep], m[keep], 1)
            off = m - np.polyval(line, q)
            err = off[keep].std(ddof=2)
            keep = abs(off) < 2.5 * err
        f, e = measure(a, 417, 417)
        seen = f"B {np.polyval(line, -2.5 * math.log10(f)):.1f} +- {err:.1f}" if f > 5 * e else "no star"
        print(f"{date} {plate}: {f / e:5.1f} times the noise, {seen}, from {keep.sum()} stars")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
