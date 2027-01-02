"""Where two meteor showers' radiants stood when shooting stars were noted from two British warships.

HMS Furious off Izu, Japan, 9 August 1858, 23 h to 1 h: "hundreds ... shot from the north-east to the west overhead"
(Osborn 1859, pp. 103-104). HMS Erebus, 47 S 97 E, night of 28 July 1840: meteors "in great numbers"
(Ross, quoted in the British Association Report for 1865, p. 123).
Radiants (J2000, the modern mean values near maximum): Perseids 48, +58 (about 44, +57 on 9 August);
Southern delta Aquariids 340, -16; Piscis Austrinids 341, -30. Times are local mean times.

Run: uv run --no-project --with pyswisseph python research/showers_over_warships.py
"""
import math
import swisseph as swe


def altaz(y, m, d, hour, lon, lat, ra, dec):
    jd = swe.julday(y, m, d, hour - lon / 15)
    h = math.radians(swe.sidtime(jd) * 15 + lon - ra)
    a, b = math.radians(lat), math.radians(dec)
    alt = math.asin(math.sin(a) * math.sin(b) + math.cos(a) * math.cos(b) * math.cos(h))
    az = math.atan2(-math.cos(b) * math.sin(h), math.sin(b) * math.cos(a) - math.cos(b) * math.sin(a) * math.cos(h))
    return round(math.degrees(alt)), round(math.degrees(az) % 360)


def moon(y, m, d, hour, lon, lat):
    jd = swe.julday(y, m, d, hour - lon / 15)
    (ra, dec, *_), _ = swe.calc_ut(jd, swe.MOON, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)
    return altaz(y, m, d, hour, lon, lat, ra, dec), round(swe.pheno_ut(jd, swe.MOON, swe.FLG_MOSEPH)[1], 2)


if __name__ == "__main__":
    for h in (23, 24, 25):
        print(f"1858 Aug 9 {h} h  Perseids {altaz(1858, 8, 9, h, 138.6, 34.2, 44, 57)}"
              f"  Moon {moon(1858, 8, 9, h, 138.6, 34.2)}")
    for h in (20, 24, 28):
        print(f"1840 Jul 28 {h} h  S delta Aquariids {altaz(1840, 7, 28, h, 97, -47, 340, -16)}"
              f"  Piscis Austrinids {altaz(1840, 7, 28, h, 97, -47, 341, -30)}  Moon {moon(1840, 7, 28, h, 97, -47)}")
