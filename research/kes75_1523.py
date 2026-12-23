"""Could the bushy star of 1523 in Tianshi have been the supernova that left Kes 75 (G29.7-0.3)?

Wang et al. (1986) paired them. Reynolds et al. (2018) have since dated the remnant to 1486-1586 from the
expansion of its nebula, so the date fits. Here: how bright could the supernova have looked through the dust,
and how far is the remnant from the Tianshi enclosure?
"""
import math

DIST_KPC = (5.3, 5.8, 6.3)            # Reynolds et al. 2018, after Leahy & Tian 2008
NH = 4.5e22                           # per cm2, Reynolds et al. 2018 (the lowest of the published fits)
NH_PER_AV = {"Guver & Ozel 2009": 2.21e21, "Foight et al. 2016": 2.87e21}
PEAK = {"ordinary core collapse": -17.0, "bright stripped-envelope": -18.5, "superluminous": -21.0}
EYE = 5.5

# Two walls of the Tianshi enclosure and Kes 75, J2000 degrees
WALL = {"Delta Her": (258.76, 24.84), "Lambda Her": (262.68, 26.11), "Mu Her": (266.61, 27.72), "Omicron Her": (271.89, 28.76),
        "112 Her": (283.07, 21.43), "Zeta Aql": (286.35, 13.86), "Theta Ser": (284.05, 4.20), "Eta Ser": (275.33, -2.90),
        "Nu Oph": (269.76, -9.77), "Xi Ser": (264.40, -15.40), "Eta Oph": (257.59, -15.72), "Zeta Oph": (249.29, -10.57),
        "Epsilon Oph": (244.58, -4.69), "Delta Oph": (243.59, -3.69), "Epsilon Ser": (237.70, 4.48), "Alpha Ser": (236.07, 6.43),
        "Delta Ser": (233.70, 10.54), "Beta Ser": (236.55, 15.42), "Gamma Ser": (239.11, 15.66), "Kappa Her": (242.02, 17.05),
        "Gamma Her": (245.48, 19.15), "Beta Her": (247.55, 21.49)}
KES75 = (281.604, -2.975)


def inside(p, poly):
    x, y = p
    hit = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def to_segment(p, a, b):
    k = math.cos(math.radians(p[1]))
    ax, ay, bx, by = (a[0] - p[0]) * k, a[1] - p[1], (b[0] - p[0]) * k, b[1] - p[1]
    dx, dy = bx - ax, by - ay
    t = max(0, min(1, -(ax * dx + ay * dy) / (dx * dx + dy * dy)))
    return math.hypot(ax + t * dx, ay + t * dy)


if __name__ == "__main__":
    for name, m in PEAK.items():
        mags = [m + 5 * math.log10(d * 100) + NH / r for d in DIST_KPC for r in NH_PER_AV.values()]
        print(f"{name:26s} peak {m:6.1f}: seen at magnitude {min(mags):.1f} to {max(mags):.1f}; "
              f"{min(mags) - EYE:.1f} or more below the eye's limit")
    pts = list(WALL.values())
    print("inside Tianshi:", inside(KES75, pts),
          f"; nearest wall line {min(to_segment(KES75, a, b) for a, b in zip(pts, pts[1:] + pts[:1])):.1f} deg away")
