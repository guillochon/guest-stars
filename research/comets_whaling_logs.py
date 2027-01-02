"""Do the comets in whaling logs of 1835-1882 stand where known comets stood?

The handwritten logs are at archive.org (New Bedford and Providence collections). Their day begins at noon, so that an evening belongs
to the civil day before the date of the entry; the London ship Japan dates by the civil day. Orbits are from the JPL Small-Body Database, and
the parabola of Halley's comet of 1835 from Yeomans and Kiang (1981).
The first two cases are from printed journals of voyages (Labrador 1811, Greece 1825).

Run: python research/comets_whaling_logs.py
"""
from math import acos, cos, degrees, radians, sin

import comets_dutch_indies as c
import comets_southern as s
from comet_timor_1682 import julian, sun
from comets_uss_essex import radec_place

c.ORBITS.update({"C/1811 F1": (1.035412, 106.9342, 143.0497, 65.4097, 2382762.256),
                 "C/1825 N1": (1.24, 146, 218, 257, 2387971.685),
                 "Halley 1835": (.58655, 162.256, 56.80, 110.68, 2391598.94),
                 "C/1843 D1": (.005527, 144.3548, 3.5272, 82.639, 2394259.411),
                 "C/1844 Y1": (.250353, 45.5651, 120.6221, 177.5276, 2394914.69)})
CASES = [("C/1811 F1", 1811, 9, 8, (21, 22, 23, 24), 59.5, -65.3, "Kohlmeister and Kmoch: N by W at night"),
         ("C/1825 N1", 1825, 9, 21, (1, 2, 3), 36.8, 21.7, "Swan: altitude about 43 between 2 and 3"),
         ("Halley 1835", 1835, 10, 15, (19.5,), 14.3, -41.5, "Edward Quesnel: NW, altitude 26 40 (or 20 40), third night"),
         ("Halley 1835", 1835, 10, 17, (19.5,), 14.7, -42.3, "Edward Quesnel: NW by W (overwritten)"),
         ("Halley 1835", 1835, 10, 19, (19,), 15.95, -45, "Edward Quesnel: altitude 35 17, W by N 1/4 N"),
         ("Halley 1835", 1835, 10, 19, (18, 19), -15.3, 117.1, "Japan: seen past 6 in the evening"),
         ("Halley 1835", 1835, 10, 21, (19,), -15.6, 117.6, "Japan: past 7, NW"),
         ("Halley 1835", 1835, 10, 24, (19,), -15.7, 117.9, "Japan: NW, also the evening before"),
         ("Halley 1835", 1835, 11, 10, (18.5, 19), -15.15, 117.55, "Japan: very distinct, W"),
         ("C/1843 D1", 1843, 3, 3, (19, 20), -33.8, -80.8, "Charles: W at 7, visible about an hour"),
         ("C/1843 D1", 1843, 3, 3, (19,), -1.1, -115, "William Thompson: a light about SW at 7"),
         ("C/1843 D1", 1843, 3, 4, (18.83,), -.5, -115, "William Thompson: star 2 20 high"),
         ("C/1843 D1", 1843, 3, 5, (18.83,), .3, -115, "William Thompson: star 6 high when first visible"),
         ("C/1843 D1", 1843, 3, 4, (18.75,), -34.6, 113, "Hibernia: streak in the west, a quarter before 7"),
         ("C/1843 D1", 1843, 3, 10, (19,), -35.3, 117.5, "Hibernia: comet at 7"),
         ("C/1844 Y1", 1844, 12, 18, (18.8, 19), -21, 178.8, "Cortes: 25 degrees east of the Sun at 7 (Asian date)"),
         ("C/1844 Y1", 1844, 12, 19, (18.8, 19), -21, 178.8, "Cortes: 25 degrees east of the Sun at 7 (American date)"),
         ("C/1844 Y1", 1844, 12, 29, (21,), -41.3, 112, "Elizabeth: WSW, about 30 high, tail 12, 29 December"),
         ("C/1844 Y1", 1844, 12, 30, (21,), -42.1, 116, "Elizabeth: the same, 30 December"),
         ("C/1882 R1", 1882, 10, 7, (3, 4, 5), -37.3, 120.2, "Bartholomew Gosnold: to the eastward")]


def main():
    for name, y, m, d, hours, lat, lon, log in CASES:
        for hour in hours:
            t = julian(y, m, d) + (hour - lon / 15) / 24
            r, dist, (ra, dec), lam, bet, ls = radec_place(name, t)
            elong = degrees(acos(cos(radians(bet)) * cos(radians(lam - ls))))
            print(f"{y}-{m:02}-{d:02} {hour} h, {name}, {log}: {r:.2f} au from the Sun, {dist:.2f} from the Earth, "
                  "altitude %.1f, azimuth %.0f, " % c.horizon(lam, bet, t, lat, lon)
                  + f"{elong:.0f} degrees from the Sun; Sun at altitude %.0f, azimuth %.0f" % c.horizon(ls, 0, t, lat, lon))


if __name__ == "__main__":
    main()
