"""Path of the fireball of 19 March 1849 over the Deccan, from the letters that Buist printed (1850, pp. 209-211).

Each sight line gives an azimuth and, where stated, an altitude of the start or of the end (the burst). Directions are
compass points ("about S.S.W."), so 15 degrees of error is allowed for them and 10 degrees for an altitude judged by
eye. The point that fits the lines best is found on a grid, with the curve of the Earth taken into account. Each
witness is then left out in turn, to see how much the answer hangs on one letter.

Run: uv run --no-project --with pyswisseph --with numpy python research/fireball_1849_deccan.py
"""
import math
import numpy as np
import swisseph as swe

P = {"Bombay": (18.95, 72.83), "Ahmednagar": (19.09, 74.74), "Shaha Donger": (19.09, 74.84), "Malegaon": (20.55, 74.53),
     "Asirgarh": (21.47, 76.29), "Buldana": (20.53, 76.18), "near Mandleshwar": (21.97, 76.0)}
# place, azimuth, altitude (None = not given)
END = [("Bombay", 56, None), ("Ahmednagar", 45, 17), ("Shaha Donger", 0, None), ("Malegaon", 157, 17),
       ("Asirgarh", 202, 20), ("Buldana", 225, None), ("near Mandleshwar", 214, None)]
START = [("Ahmednagar", None, None), ("Malegaon", 202, 30), ("Asirgarh", 202, 50), ("Buldana", 225, None)]
SA, SH, R = 15.0, 10.0, 6371.0


def xyz(lat, lon, h=0.0):
    a, o = np.radians(lat), np.radians(lon)
    return np.stack([(R + h) * np.cos(a) * np.cos(o), (R + h) * np.cos(a) * np.sin(o), (R + h) * np.sin(a)])


def view(place, lat, lon, h):
    la, lo = map(math.radians, P[place])
    d = xyz(lat, lon, h) - xyz(*P[place]).reshape(3, *([1] * np.ndim(lat)))
    e = -math.sin(lo) * d[0] + math.cos(lo) * d[1]
    n = -math.sin(la) * math.cos(lo) * d[0] - math.sin(la) * math.sin(lo) * d[1] + math.cos(la) * d[2]
    u = math.cos(la) * math.cos(lo) * d[0] + math.cos(la) * math.sin(lo) * d[1] + math.sin(la) * d[2]
    return np.degrees(np.arctan2(e, n)) % 360, np.degrees(np.arctan2(u, np.hypot(e, n)))


def fit(rows, heights):
    lat, lon, h = np.meshgrid(np.arange(18.2, 22.5, .05), np.arange(72.5, 77.5, .05), heights, indexing="ij")
    c = np.zeros(lat.shape)
    for pl, az, al in rows:
        a, b = view(pl, lat, lon, h)
        if az is not None:
            c += (((a - az + 180) % 360 - 180) / SA) ** 2
        if al is not None:
            c += ((b - al) / SH) ** 2
    i = np.unravel_index(c.argmin(), c.shape)
    near = c < c.min() + 3.5                                   # about 68 percent for three unknowns
    span = [(round(float(q[near].min()), 1), round(float(q[near].max()), 1)) for q in (lat, lon, h)]
    return [round(float(q[i]), 2) for q in (lat, lon, h)], round(float(c.min()), 1), span


def star(place, ra, dec, hour):
    lat, lon = P[place]
    jd = swe.julday(1849, 3, 19, hour - lon / 15)
    H = math.radians(swe.sidtime(jd) * 15 + lon - ra)
    a, b = math.radians(lat), math.radians(dec)
    al = math.asin(math.sin(a) * math.sin(b) + math.cos(a) * math.cos(b) * math.cos(H))
    az = math.atan2(-math.cos(b) * math.sin(H), math.sin(b) * math.cos(a) - math.cos(b) * math.sin(a) * math.cos(H))
    return round(math.degrees(az) % 360), round(math.degrees(al))


if __name__ == "__main__":
    # "near the same region" as Denebola, "perhaps more to the north, in the vicinity of Berenice's hair"
    for h in (18.58,):
        print("Ahmednagar 18:35: Denebola az, alt", star("Ahmednagar", 175.4, 15.4, h),
              " Coma Berenices", star("Ahmednagar", 184.5, 27, h))
    az, al = star("Ahmednagar", 184.5, 27, 18.58)
    START[0] = ("Ahmednagar", az, al)
    H = np.arange(5, 150, 2.5)
    for name, rows in (("burst", END), ("start", START)):
        print(name, *fit(rows, H))
        for k in range(len(rows)):
            if len(rows) > 4:
                print("   without", rows[k][0], *fit(rows[:k] + rows[k + 1:], H)[:2])
    b = fit(END, H)[0]
    for pl, a, e in END:
        x, y = view(pl, *b)
        print(f"   {pl}: seen {a}, {e}; fit {float(x):.0f}, {float(y):.0f}")
    la, lo = 19.88, 75.32                                       # Aurangabad: thunder after "some minutes, say three"
    d = np.linalg.norm(xyz(*b) - xyz(la, lo))
    print(f"   Aurangabad: distance of the burst {d:.0f} km, sound after {d / .33 / 60:.1f} minutes")
    d = np.linalg.norm(xyz(b[0], b[1]) - xyz(la, lo)); print(f"   ground distance {d:.0f} km")
