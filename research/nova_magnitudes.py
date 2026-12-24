"""How bright was a nova that stayed visible to the eye for a recorded number of days?

T3 holds the days in which 244 novae faded by 3 magnitudes, from the table of Schaefer 2022 (MNRAS 517, 6150,
arXiv:2210.03181). The star is taken to fall by 3 magnitudes in t3, evenly in magnitude, and then as time to the power
-1.75 (Hachisu & Kato 2006). It is lost to the eye at 4.5 +- 1 (Schaefer's range for the Chinese record of 1181 is 3.2
to 5.5). It must have been brighter than about 2 to be noticed (Stephenson & Green 2009, from the silence about Mira),
taken here as 2.5 at the faintest.

What it assumes: the star was a nova, was found near its peak, and was followed until it faded. T Coronae Borealis in
1866 and Nova Cygni 1876 follow the law for about a week; T Coronae Borealis then fell faster than the law has it.

Run: python research/nova_magnitudes.py
"""
import math
import random

T3 = [
    2, 3, 3, 3, 4, 4, 4, 5, 6, 6, 6, 6, 6, 6, 7, 7, 7, 8, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 9, 9, 10, 11, 11, 11,
    11, 11, 12, 12, 12, 13, 13, 13, 13, 13, 13, 13, 13, 14, 14, 14, 14, 14, 14, 15, 15, 16, 16, 16, 16, 16, 16,
    17, 17, 18, 18, 18, 18, 19, 20, 20, 20, 20, 20, 21, 21, 21, 22, 22, 22, 23, 23, 23, 23, 23, 23, 23, 24, 24,
    24, 25, 25, 25, 26, 26, 26, 26, 26, 26, 26, 26, 27, 28, 28, 28, 29, 29, 29, 30, 30, 30, 30, 30, 30, 31, 32,
    32, 32, 32, 33, 33, 34, 34, 35, 36, 36, 36, 37, 37, 37, 38, 38, 38, 38, 38, 40, 40, 40, 41, 42, 42, 42, 43,
    43, 43, 43, 43, 44, 44, 47, 48, 48, 48, 50, 50, 50, 50, 52, 53, 57, 60, 60, 61, 61, 62, 62, 62, 63, 63, 64,
    65, 65, 66, 66, 67, 68, 70, 75, 77, 78, 79, 79, 80, 80, 80, 81, 82, 82, 84, 85, 85, 87, 89, 90, 90, 93, 95,
    96, 98, 100, 100, 106, 108, 108, 109, 110, 110, 113, 115, 115, 116, 118, 120, 120, 121, 122, 124, 130, 140,
    140, 145, 157, 160, 170, 174, 175, 176, 181, 182, 190, 201, 202, 215, 220, 231, 236, 240, 246, 270, 299,
    330, 390, 530, 730, 900]
DAYS = {722: 5, 1437: 14, 1430: 26, 837: 45, 369: 150}  # days in sight, by the records; 369 names months only


def drop(days: float, t3: float) -> float:
    return 3 * days / t3 if days < t3 else 3 + 4.375 * math.log10(days / t3)


def peaks(days: float, n: int = 60000) -> list[float]:
    return sorted(p for p in (random.gauss(4.5, 1) - drop(days, random.choice(T3)) for _ in range(n)) if p <= 2.5)


if __name__ == "__main__":
    random.seed(1)
    print("Recorded days in sight -> peak magnitude (median, middle 68%, middle 95%)")
    for year, days in DAYS.items():
        got = peaks(days)
        q = lambda f: round(got[int(f * len(got))], 1)
        print(f"  {year:4}: {days:3} days  {q(.5):4}  {q(.16)} to {q(.84)}   {q(.025)} to {q(.975)}")
