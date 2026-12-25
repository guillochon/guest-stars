"""Eclipses of the Moon beside the Babylonian meteors of 331 and 327 BCE (Steele & Ganguli 2022, table 6). 2026-12-25.

Needs pyswisseph. Run: python research/babylon_2022.py   (a second). Julian dates, local mean time of Babylon.
"""
import swisseph as swe

LON = 44.42
for y, m, d in ((-330, 9, 18), (-326, 1, 11)):  # astronomical years
    t = swe.lun_eclipse_when(swe.julday(y, m, d, 12, swe.JUL_CAL), swe.FLG_MOSEPH)[1]
    for name, k in (("greatest", 0), ("partial phase begins", 2), ("total phase begins", 4)):
        a, b, c, h = swe.revjul(t[k] + LON / 360, swe.JUL_CAL)
        print("%5d BCE %2d/%02d %05.2f h  %s" % (1 - a, b, c, h, name) if t[k] else "%s: none" % name)
