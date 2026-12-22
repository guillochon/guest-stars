"""Where was the comet of 1585 on the night Elias Olsen Morsing wrote "I saw an unknown star" (10 October 1585, old calendar)?

Parabolic orbit C/1585 T1 of Peters and Sawitsch as given by the Minor Planet Center; Earth and Saturn from the Standish (1992) mean
elements. Checked against Tycho Brahe's first position on 18 October: declination 4 deg 24 min north, just over five degrees east of Saturn.
Run from the repository root: python research/comet_1585.py
"""
import math

T0, Q, W, NODE, INC = 2300250.026, 1.09485, 331.778, 43.144, 6.135  # MPC, J2000
EARTH = ((1.00000018, -3e-8), (.01673163, -3.661e-5), (-.00054346, -.01337178), (100.46691572, 35999.37306329), (102.93005885, .3179526),
         (-5.11260389, -.24123856))
SATURN = ((9.54149883, -3.065e-5), (.05550825, -3.2044e-4), (2.49424102, .00451969), (50.07571329, 1222.11494724),
          (92.86136063, .54179478), (113.63998702, -.25015002))
rad, deg = math.radians, math.degrees


def rotate(x, y, w, node, inc):
    cw, sw, cn, sn, ci, si = (f(rad(v)) for v in (w, node, inc) for f in (math.cos, math.sin))
    return ((cw * cn - sw * sn * ci) * x - (sw * cn + cw * sn * ci) * y,
            (cw * sn + sw * cn * ci) * x - (sw * sn - cw * cn * ci) * y, sw * si * x + cw * si * y)


def planet(el, jd, saturn=False):
    t = (jd - 2451545) / 36525
    a, e, i, mean, peri, node = (c + d * t for c, d in el)
    m = mean - peri
    if saturn:
        m += 2.5899e-4 * t * t - .13434469 * math.cos(rad(38.35125 * t)) + .87320147 * math.sin(rad(38.35125 * t))
    m = rad(m % 360)
    x = m
    for _ in range(40):
        x = m + e * math.sin(x)
    return rotate(a * (math.cos(x) - e), a * math.sqrt(1 - e * e) * math.sin(x), peri - node, node, i)


def comet(jd):
    m = 3 * .01720209895 / math.sqrt(2 * Q ** 3) * (jd - T0) / 2  # Barker's equation: s^3 / 3 + s = 2 m / 3
    y = (m + math.sqrt(m * m + 1)) ** (1 / 3)
    s = y - 1 / y
    return rotate(Q * (1 - s * s), 2 * Q * s, W, NODE, INC)


def sky(body, jd):
    earth = planet(EARTH, jd)
    v = [p - q for p, q in zip(body, earth)]
    dist = math.hypot(*v)
    lon, lat = deg(math.atan2(v[1], v[0])) + 1.39694 * (jd - 2451545) / 36525, deg(math.asin(v[2] / dist))
    e, lo, la = rad(23.49), rad(lon), rad(lat)
    dec = deg(math.asin(math.sin(la) * math.cos(e) + math.cos(la) * math.sin(e) * math.sin(lo)))
    ra = deg(math.atan2(math.sin(lo) * math.cos(e) - math.tan(la) * math.sin(e), math.cos(lo))) % 360
    return lon % 360, lat, ra, dec, dist


print("positions for the equator and equinox of 1585; new calendar, 21h UT")
for day in (13, 18, 20, 23, 28):
    jd = 2300250.026 - 8.526 + day + .875
    c = sky(comet(jd), jd)
    s = sky(planet(SATURN, jd, True), jd)
    sep = deg(math.acos(math.sin(rad(c[3])) * math.sin(rad(s[3])) + math.cos(rad(c[3])) * math.cos(rad(s[3])) * math.cos(rad(c[2] - s[2]))))
    print(f"Oct {day}: lon {c[0]:6.1f} lat {c[1]:6.1f} | RA {c[2]:6.1f} dec {c[3]:6.1f} | {c[4]:.3f} au from Earth | "
          f"Saturn RA {s[2]:.1f} dec {s[3]:.1f}, {sep:.1f} deg away")
