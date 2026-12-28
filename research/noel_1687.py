"""Is the extra star beside Theta Doradus in Noel's southern sky map the supernova that left SNR 0509-67.5?

Francois Noel, Observationes mathematicae et physicae (Prague 1710), chapter 4: catalog of southern stars for the end of 1687,
pp. 44-47, with the corrections of p. 133 (eight declinations of 70-odd degrees are to be read ten degrees less).
https://books.google.com/books?id=35-M_9XlKcIC&pg=PA47  The map was printed again in the Acta Eruditorum, September 1711, plate V.
Real stars: Hipparcos (V to 6.6), J2000. research/noel_1687_dorado.png shows them on the map.
The star was probably added to the catalog in 1707 or 1708: see noel_two_lists.py.
"""
from lmc_1700 import SN, precess, sep

# right ascension (degrees, minutes), corrected declination (degrees, minutes south), his words
NOEL = [((71, 42), (67, 32), "una supra Nubeculam majorem"), ((72, 17), (65, 44), "alia superior in pisce Aurato"),
        ((78, 20), (67, 30), "alia supra Nubeculam majorem"), ((79, 0), (64, 6), "alia ibidem"), ((79, 40), (62, 18), "alia ibidem paulo super"),
        ((80, 41), (67, 39), "alia prope Nubeculam majorem (the marked star)"), ((85, 36), (65, 6), "alia supra Nubeculam majorem"),
        ((88, 2), (68, 7), "una post Nubeculam majorem")]
# HIP number, magnitude, right ascension and declination
STARS = [
    (22081, 6.46, 71.2413, -63.2297),
    (22737, 6.43, 73.3770, -66.6754),
    (23840, 5.19, 76.8917, -63.3996),
    (24372, 4.81, 78.4393, -67.1853),
    (25482, 6.02, 81.7493, -68.6225),
    (25781, 6.19, 82.5661, -63.9278),
    (26001, 5.34, 83.2480, -64.2275),
    (26069, 3.76, 83.4063, -62.4899),
    (26190, 6.32, 83.7393, -61.1760),
    (26368, 6.28, 84.2291, -66.5603),
    (27100, 4.34, 86.1934, -65.7355),
    (27534, 5.10, 87.4731, -66.9012),
    (27660, 6.35, 87.8463, -64.0336),
    (29134, 5.06, 92.1848, -68.8435),
]

if __name__ == "__main__":
    sn = precess(*SN, 1687)
    real = [(h, v, *precess(a, d, 1687)) for h, v, a, d in STARS]
    print(f"SNR 0509-67.5 in 1687: {sn[0]:.2f}, {sn[1]:.2f}")
    for (a, am), (d, dm), words in NOEL:
        ra, de = a + am / 60, -(d + dm / 60)
        near = sorted((sep(ra, de, x, y), h, v) for h, v, x, y in real)[:2]
        print(f"{ra:.2f} {de:.2f} {words}: {sep(ra, de, *sn):.2f} from the supernova; " +
              ", ".join(f"HIP {h} ({v:.1f}) {s:.2f}" for s, h, v in near))
