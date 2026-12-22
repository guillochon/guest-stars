"""Were Sanches Dorta's aurorae australes at Rio de Janeiro (1781-88) seen on aurora nights in Europe?

Vaquero & Trigo (2006) warn that some of his sightings may have been airglow, zodiacal light or moonlit cloud. If they
were aurorae of strong storms, the same dates should be aurora nights in Europe more often than chance. The European
nights are those of Angot 1897, pp. 209-217, which reprints Fritz 1873 for Europe below 55 degrees north, read from the
page images. Chance comes from moving his dates by 1 to 60 days either way.
"""
import datetime as dt

EUROPE = """
1781 7: 6 8 17 20 22; 8: 6 16 21 23 25 26; 9: 2 7 8 9 18 19 22 23 24 25 26; 10: 4 14 15 16 19 21 23; 11: 8 13 14 15 16 18 19 20; 12: 10 11 12 13 16 19 22
1782 1: 4 5 7 8 9 10 12 17; 2: 2 3 14 15 16 17 18 21 22 25 26; 3: 5 6 9 10 15 17 27 31; 4: 1 4 6 9 10 13 22 27 29 30; 5: 5 7 8 16 18 20 23; 6: 4 5 13; 7: 20 31; 8: 2 30; 9: 2 6 10 12 13 15 30; 10: 1 2 3 8 9 12 17; 11: 7 20; 12: 31
1783 1: 9 13 30; 2: 12 19 28; 3: 4 16 18 20 21 22 24 25 26 27 28 29 30 31; 4: 2 3 7 9 12 14 18 20 21 22 25 26 27 28 29 30; 5: 1 3 4 5 12 16 17 21 22 29; 6: 1 2 3 19; 7: 2 28 30; 8: 1 8 9 19 28; 9: 4 15 25 26; 10: 22 23 24 26 27 29 31; 11: 3 11 13 14 15 26; 12: 3 4 17 18
1784 1: 10 11 20 21; 2: 23 25 26; 3: 5 12 13 14 15 18; 4: 9 10 16 18 21; 5: 6 9 12 17 22; 6: 16 17 21 30; 7: 1 3 16 24 25 26; 8: 4 5 15; 9: 6 8 11 12 15 18; 10: 4; 11: 15; 12: 31
1785 1: 17 26 28; 2: 3 16 17 22; 3: 3 6 22; 4: 3 12 27 29; 5: 1 15 23; 6: 28; 7: 3 17 24; 8: 3 9 11 30 31; 9: 13 20 23; 10: 4 5 6 7 12 22; 11: 2 5 6 29 30; 12: 13 19
1786 1: 4 14 18 30; 2: 17 20 28; 3: 19 20 21 22 23 25 26 28 29 31; 4: 2 3 18 19 20 21 22 23 24 25 26 27 29 30; 5: 1 2 3 4 5 8 11 12 14 15 16 17 18 19 20 22 24 30 31; 6: 4 5 28 30; 7: 5 13 15 18 20 22 24 25 29; 8: 2 3 11 16 17 18 19 21 27; 9: 3 5 8 19 20 21 26 29; 10: 2 10 12 13 14 16 17 18 22 23 25 28; 11: 5 8 12 14 20; 12: 2 3 5 18 20 25 28
1787 1: 7 9 12 21 22 24 25 27 29; 2: 6 15 16 17 18 22 25 27; 3: 2 16 17 18 19 20 21 22 24 26; 4: 1 2 6 12 13 16 17 18 19 20 22 23 26; 5: 4 10 11 12 13 14 15 16 17 18 19 21 25 27 29; 6: 5 6 7 8 10 21 24; 7: 11 13 14 16 20 22 30; 8: 3 7 10 11 19 21 24 25 30; 9: 6 7 8 10 19 23 26 28 30; 10: 1 4 5 6 7 10 13 14 16 17 19 20 21 24 31; 11: 2 3 4 7 8 9 10 12 13 20 21 26 28 29 30; 12: 6 9 10 15 16
1788 1: 3 4 5 8 9 10 11 13 14 15; 2: 2 4 6 7 8 9 11 12 15 22; 3: 7 8 14 22 27 28; 4: 1 2 3 4 6 7 10 14 21 23 24 26 27 28 29 30; 5: 1 2 3 4 7 10 11 24 25 26 27; 6: 3 4 5 9 25 27 28
"""
RIO = """
1781 7: 22 25; 12: 15 19
1782 2: 20; 11: 27; 12: 3 4 31
1783 1: 1 3 29; 2: 24; 3: 4 8; 4: 27; 9: 30; 10: 22
1784 7: 7 25; 8: 10; 12: 30
1785 8: 20 29 31
1786 2: 7 9 27 28; 3: 18 19; 4: 9; 6: 26; 7: 2; 8: 16 23; 10: 15; 11: 13 14 25; 12: 16
1787 2: 7 23; 3: 11; 4: 6 13; 6: 19; 10: 31
1788 5: 9
"""


def days(text: str) -> set[dt.date]:
    out = set()
    for line in text.split("\n"):
        if line.strip():
            year, rest = line.split(" ", 1)
            for part in rest.split(";"):
                month, ds = part.split(":")
                out |= {dt.date(int(year), int(month), int(d)) for d in ds.split()}
    return out


def main() -> None:
    europe, rio = days(EUROPE), days(RIO)
    lo, hi = min(europe), max(europe)
    for reach in (0, 1):
        near = {d + dt.timedelta(k) for d in europe for k in range(-reach, reach + 1)}
        hits = sorted(d for d in rio if d in near)
        rates = []
        for s in [*range(-60, 0), *range(1, 61)]:
            moved = [d + dt.timedelta(s) for d in rio]
            moved = [d for d in moved if lo <= d <= hi]
            rates.append(sum(d in near for d in moved) / len(moved))
        seen = len(hits) / len(rio)
        print(f"within {reach} day: {len(hits)} of {len(rio)}, chance {sum(rates) / len(rates) * len(rio):.1f}, "
              f"{sum(r >= seen for r in rates)} of {len(rates)} shifts do as well")
        if not reach:
            print("  same date:", ", ".join(map(str, hits)))


if __name__ == "__main__":
    main()
