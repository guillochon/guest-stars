"""Write data/land.json, the coastlines of the observers' map, from Natural Earth's 1:110m land.

Usage: python research/coastlines.py ne_110m_land.geojson
The file is public domain: https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_land.geojson
"""
import json
import math
import sys
from pathlib import Path

TOLERANCE = 0.2  # degrees
SOUTH = -60      # the map ends north of Antarctica


def simplify(p):
    """Douglas-Peucker: drop the points that lie within TOLERANCE of the line through their neighbors."""
    if len(p) < 3:
        return p
    (x0, y0), (x1, y1) = p[0], p[-1]
    n = math.hypot(x1 - x0, y1 - y0)
    d = [abs((x1 - x0) * (y0 - y) - (x0 - x) * (y1 - y0)) / n if n else math.hypot(x - x0, y - y0) for x, y in p]
    k = max(range(len(p)), key=d.__getitem__)
    return [p[0], p[-1]] if d[k] <= TOLERANCE else simplify(p[:k + 1])[:-1] + simplify(p[k:])


def main(src):
    path = []
    for f in json.loads(Path(src).read_text(encoding="utf-8"))["features"]:
        g = f["geometry"]
        for poly in [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]:
            for ring in poly:
                if max(y for _, y in ring) < SOUTH:
                    continue
                # Tenths of a degree from 180 W and 90 N, each point as a step from the one before.
                pts = [(round((x + 180) * 10), round((90 - y) * 10)) for x, y in simplify([p[:2] for p in ring])][:-1]
                if len(pts) < 3:
                    continue
                steps = [f"{b[0] - a[0]} {b[1] - a[1]}" for a, b in zip(pts, pts[1:]) if a != b]
                path.append(f"M{pts[0][0]} {pts[0][1]}l" + " ".join(steps).replace(" -", "-") + "z")
    out = Path(__file__).resolve().parents[1] / "data" / "land.json"
    out.write_text(json.dumps({"source": "Land, 1:110m, from Natural Earth (public domain), simplified by research/coastlines.py. "
                               "An SVG path in tenths of a degree from 180 W, 90 N.", "path": "".join(path)}), encoding="utf-8", newline="\n")
    print(len(path), "rings,", out.stat().st_size, "bytes")


main(sys.argv[1])
