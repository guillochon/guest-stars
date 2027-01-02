"""How well did ships' captains measure comets with the sextant?

Monthly Notices of the Royal Astronomical Society printed tables of the distances of bright comets from stars and planets that
captains and officers measured at sea, 1843-1892. Each distance is compared here with the one on the comet's orbit (JPL Horizons,
J2000), with the proper motion of the stars and refraction at the ship's place.

Times: "G" is Greenwich time on the astronomical day, which began at noon; "A" is apparent and "M" is mean time on the ship, civil day.

Run: python research/comets_sextant.py      (asks JPL Horizons, about 20 requests)
"""
from math import acos, asin, atan2, cos, degrees, radians, sin, tan
import re
import statistics as st
import sys
import time
import urllib.parse
import urllib.request

NAMES = {"1843": "DES=C/1843 D1;CAP", "1844": "DES=C/1844 Y1;CAP", "1853": "DES=C/1853 G1;CAP", "1858": "DES=C/1858 L1;CAP", "1881": "DES=C/1881 K1;CAP", "1882": "DES=C/1882 R1-A;CAP",
         "1884": "DES=12P;CAP<2409700", "1886a": "DES=C/1885 X1;CAP", "1886b": "DES=C/1886 T1;CAP", "1888": "DES=C/1888 D1;CAP",
         "1892": "DES=C/1892 E1;CAP", "Venus": "299", "Mars": "499"}
# right ascension, declination (J2000, degrees), proper motion (mas a year)
STARS = {"Sirius": (101.2872, -16.7161, -546, -1223), "Canopus": (95.988, -52.6957, 20, 23), "Procyon": (114.8255, 5.225, -715, -1037),
         "Alpha Crucis": (186.6496, -63.0991, -36, -15), "Alpha Centauri": (219.9021, -60.834, -3679, 474),
         "Beta Centauri": (210.9559, -60.373, -33, -23), "Achernar": (24.4285, -57.2368, 87, -38), "Rigel": (78.6345, -8.2016, 1, 0),
         "Aldebaran": (68.9802, 16.5093, 63, -189), "Beta Ceti": (10.8974, -17.9866, 233, 32), "Fomalhaut": (344.4127, -29.6222, 329, -165),
         "Markab": (346.1902, 15.2053, 60, -41), "Alpha Arietis": (31.7934, 23.4624, 190, -148), "Capella": (79.1723, 45.998, 75, -427),
         "Polaris": (37.9546, 89.2641, 44, -12), "Alpha Cassiopeiae": (10.1268, 56.5373, 50, -32), "Algenib": (3.309, 15.1836, 2, -9),
         "Theta Eridani": (44.5653, -40.3047, -53, 25), "Alphard": (141.8968, -8.6586, -15, 34), "Regulus": (152.093, 11.9672, -249, 6),
         "Vega": (279.2347, 38.7837, 201, 286), "Altair": (297.6958, 8.8683, 536, 385), "Antares": (247.3519, -26.432, -12, -23),
         "Deneb": (310.358, 45.2803, 2, 2), "Bellatrix": (81.2828, 6.3497, -8, -13), "Arcturus": (213.9153, 19.1824, -1093, -2000),
         "Dubhe": (165.932, 61.751, -134, -35), "Spica": (201.2983, -11.1613, -42, -31), "Betelgeuse": (88.7929, 7.4071, 27, 11),
         "Alnilam": (84.0534, -1.2019, 1, -1), "Alpha Ceti": (45.5699, 4.0897, -12, -79)}
# page of Monthly Notices (0: the Penguin is in the Proceedings of the Royal Society 6, the Oceanic in Nature 27, without the hour on the last two days), ship, comet; then lines: date, latitude, longitude (degrees.minutes, south and west negative), and the distances
# as star hours.minutes(.seconds) degrees.minutes(.seconds)
TABLES = """
# 5, 296 | Malabar | 1843
1843-3-10 -14.53 -7.22 M | Regulus 19.0 53.20 | Sirius 19.35 74.33.30 | Canopus 19.40 70.6
1843-3-11 -13.14 -9.50 M | Sirius 19.35 71.41 | Canopus 19.40 68.47
1843-3-13 -9.5 -13.53 M | Sirius 19.35 67.0 | Canopus 19.40 69.30
# 6, 3 | Dublin | 1843
1843-3-4 -8.10 -106.0 M | Rigel 18.58.26 72.44 | Fomalhaut 19.4.28 48.44.30
1843-3-5 -11.2 -107.17 M | Achernar 19.0.57 47.28.30 | Aldebaran 19.0.57 66.16
1843-3-6 -14.1 -107.59 M | Achernar 19.4.49 46.26.8 | Rigel 19.4.49 65.32.45 | Sirius 19.4.49 85.59 | Aldebaran 19.4.49 62.4
1843-3-7 -16.44 -108.22 M | Rigel 18.30 61.56.15 | Aldebaran 18.30 59.25 | Sirius 18.30 82.31.30
1843-3-8 -18.21 -107.31 M | Sirius 18.41.54 79.34 | Rigel 18.41.54 59.3 | Sirius 19.6.4 79.33 | Aldebaran 19.6.4 56.44.30
1843-3-9 -19.33 -106.29 M | Sirius 19.10.23 76.39.15 | Rigel 19.10.23 55.49.50
1843-3-10 -20.41 -106.17 M | Sirius 18.52.15 73.45 | Rigel 18.52.15 52.28.50 | Achernar 18.52.15 46.17
1843-3-11 -22.4 -105.25 M | Achernar 19.1.35 46.31 | Sirius 19.1.35 71.2 | Rigel 19.1.35 50.11.50
1843-3-12 -24.1 -105.16 M | Sirius 19.15.10 68.36.15 | Rigel 19.15.10 47.14.45 | Aldebaran 19.15.10 46.31.15 | Achernar 19.15.10 46.57
1843-3-17 -30.45 -96.44 M | Sirius 19.8.15 57.40 | Rigel 19.8.15 35.36.30 | Aldebaran 19.8.15 36.49 | Betelgeuse 19.8.15 49.3
1843-3-18 -32.0 -95.52 M | Sirius 19.14.40 55.58 | Rigel 19.14.40 33.49.13 | Canopus 19.14.40 60.18 | Aldebaran 19.14.40 35.19 | Betelgeuse 19.14.40 47.0.30
1843-3-19 -32.35 -93.52 M | Sirius 19.19.40 54.11 | Rigel 19.19.40 31.57.15 | Aldebaran 19.19.40 33.56 | Canopus 19.19.40 59.21 | Betelgeuse 19.19.40 45.20.45
1843-3-20 -33.13 -90.5 M | Sirius 19.11.30 52.10.30 | Rigel 19.11.30 30.9.8 | Aldebaran 19.11.30 32.19.30 | Betelgeuse 19.11.30 43.35 | Canopus 19.11.30 58.46
1843-3-22 -34.24 -86.42 M | Sirius 19.34.38 49.31.30 | Rigel 19.34.38 26.49.53 | Canopus 19.34.38 57.27.30 | Aldebaran 19.34.38 30.3
1843-3-26 -32.2 -82.40 M | Sirius 19.15.57 44.27 | Canopus 19.15.57 55.46 | Rigel 19.15.57 21.12.23 | Aldebaran 19.15.57 26.24.30 | Betelgeuse 19.15.57 34.19.53
# 6, 22 | Persian | 1843
1843-3-7 5.20 0.13 M | Aldebaran 19.10 60.29 | Canopus 19.10 75.57 | Sirius 19.10 84.0
# 7, 35 | Anonyma | 1844
1844-12-30 14.22 74.18 G | Fomalhaut 1.52.13 28.32 | Achernar 1.56.32 44.40.30 | Fomalhaut 2.0.20 26.31.30 | Achernar 2.4.59 44.38.30
# 0, 375 | Penguin | 1853
1853-5-1 -35.0 21.52 M | Alnilam 18.30 14.30
# 19, 66 | Siren | 1858
1858-10-8 -16.28 -34.31 M | Vega 19.5.33 57.31 | Vega 19.5.33 57.44
1858-10-11 -19.32 -37.0 M | Vega 19.18 58.18 | Altair 19.21 65.32
# 20, 49 | Charles | 1858
1858-10-11 -36.17 -22.52 M | Venus 19.53 26.23
1858-10-12 -35.50 -21.8 M | Venus 19.18 22.40
1858-10-16 -35.22 -13.51 M | Antares 19.25 9.28
1858-10-17 -35.25 -10.9 M | Antares 19.30 6.56
# 20, 51 | Marco Polo | 1858
1858-10-15 -53.0 -56.46 G | Venus 10.35 12.32
1858-10-22 -40.0 -45.0 G | Venus 9.24 3.4 | Antares 9.24 8.51
1858-11-5 -5.57 -27.17 G | Venus 9.58 17.46
# 42, 266 | Superb | 1881
1881-5-29 -36.34 -2.10 G | Sirius 7.17 26.42.45
1881-6-2 -40.21 7.32 G | Canopus 5.53 28.51.15 | Sirius 5.53 24.43 | Procyon 5.53 48.51.30
1881-6-3 -41.4 9.31 G | Canopus 5.48 29.54 | Sirius 5.48 24.9 | Procyon 5.48 48.1
1881-6-4 -41.12 11.30 G | Canopus 5.33 31.5 | Sirius 5.33 23.36
# 42, 421 | J. F. Parson's ship | 1881
1881-6-23 44.30 -9.0 G | Polaris 13.48 43.41 | Capella 13.48 4.43
# 43, 34 | Pochrane's ship | 1882
1882-10-7 48.38 -20.4 G | Regulus 18.5 23.54
# 0, 52 | Oceanic | 1882
1882-9-25 27.52 124.10 G | Sirius 9.1.13 63.21
1882-9-26 25.16 119.56 G | Sirius 9.2 62.32
1882-9-28 22.17 114.10 A | Sirius 5.20 61.49
1882-10-3 22.17 114.10 A | Sirius 5.20 58.43
# 43, 58 | Almora | 1882
1882-10-14 24.55 35.52 A | Regulus 4.0 25.25 | Sirius 4.0 53.20 | Procyon 4.0 46.40 | Canopus 4.0 61.35
# 43, 87 | Earnock | 1882
1882-9-24 -28.42 -26.52 A | Sirius 5.10 64.47 | Canopus 5.10 74.54
1882-9-25 -32.14 -25.6 A | Sirius 5.11 63.51 | Canopus 5.11 74.10
1882-9-28 -39.20 -13.46 A | Sirius 5.6 61.34 | Canopus 5.6 71.43
1882-9-29 -40.7 -11.20 A | Sirius 4.51 60.52 | Canopus 4.51 70.57
1882-10-13 -43.7 34.36 A | Sirius 3.29 54.6 | Canopus 3.29 62.37
1882-10-14 -43.8 40.28 A | Sirius 4.21 53.41 | Canopus 4.21 61.56
1882-10-24 -41.21 84.25 A | Sirius 3.13 49.50 | Canopus 3.13 57.0 | Alpha Crucis 3.20 51.20
1882-10-31 -40.30 113.5 A | Sirius 2.20 47.11 | Canopus 2.20 53.19
1882-11-2 -40.37 123.29 A | Sirius 3.39 46.30 | Canopus 3.39 52.48
1882-11-7 -38.40 139.50 A | Sirius 2.4 44.29 | Canopus 2.4 49.58 | Alpha Crucis 2.4 48.9
# 43, 88 | Superb | 1882
1882-9-28 -49.19 -173.13 G | Alpha Crucis 3.55.47 59.18.33 | Canopus 3.57.0 71.13.8 | Procyon 4.0.21 49.34.8
1882-10-1 -48.47 -158.53 G | Alpha Crucis 3.4.23 58.13.3 | Canopus 3.6.3 69.10.58 | Sirius 3.7.38 59.24.23
1882-10-4 -48.7 -152.30 G | Sirius 2.47.51 57.47.44 | Canopus 2.43.8 67.16.8
1882-10-5 -48.26 -150.46 G | Alpha Centauri 1.16.15 67.24.59 | Canopus 1.17.38 66.39.59 | Sirius 1.31.33 57.16.59
1882-10-12 -50.48 -112.41 G | Canopus 23.36.25 62.16.29 | Sirius 23.38.54 53.0.29
1882-10-29 -45.56 -45.14 G | Beta Centauri 17.3.12 58.25.25 | Canopus 17.12.35 53.42.45 | Sirius 17.16.48 47.22.45
1882-11-4 -34.18 -35.5 G | Beta Centauri 15.54.38 57.53.0 | Canopus 15.53.6 50.4.40 | Sirius 15.48.25 45.0.0
1882-11-7 -31.29 -31.5 G | Canopus 15.49.44 43.23.35 | Achernar 15.51.29 49.4.40 | Alpha Crucis 15.53.38 48.16.0
1882-11-13 -21.33 -29.56 G | Canopus 18.7.26 45.13.10 | Alpha Centauri 18.9.25 61.42.15 | Sirius 18.10.46 40.58.15
1882-12-6 20.20 -36.15 G | Alphard 18.38.33 24.27.15 | Sirius 18.42.52 28.51.10 | Procyon 18.44.35 37.56.45
1882-12-8 25.50 -37.23 G | Sirius 19.14.52 27.34.55 | Procyon 19.17.8 37.46.45 | Alphard 19.21.41 25.25.55
# 44, 255 | St. Kilda | 1884
1884-1-14 31.22 -54.32 G | Capella 10.29.3 90.13
1884-1-15 31.40 -53.44 G | Aldebaran 10.32.20 79.15
1884-1-17 33.43 -49.28 G | Capella 9.59.19 91.11 | Aldebaran 10.4.29 77.44 | Polaris 10.8.0 95.23 | Alpha Arietis 10.58.23 47.10
1884-1-20 33.53 -45.32 G | Aldebaran 10.39.31 75.45 | Capella 10.41.47 92.6 | Alpha Arietis 10.44.55 48.0
1884-1-21 36.49 -43.31 G | Alpha Arietis 9.24.0 48.21 | Aldebaran 9.27.53 75.15 | Capella 9.30.46 92.33
1884-1-22 38.3 -41.0 G | Alpha Arietis 9.8.40 48.48 | Aldebaran 9.11.3 74.45 | Capella 9.13.24 92.54
1884-1-23 39.5 -38.30 G | Alpha Arietis 9.7.7 49.25 | Aldebaran 9.9.19 74.27 | Capella 9.11.28 93.20 | Alpha Cassiopeiae 9.13.11 72.48
# 44, 256 | Amethyst | 1884
1884-1-20 -34.57 -54.57 M | Aldebaran 21.30 75.29.30 | Sirius 21.30 99.10.30 | Fomalhaut 21.30 22.14.30
1884-1-21 -34.57 -56.3 M | Aldebaran 20.56 75.1 | Sirius 20.56 97.36
# 44, 372 | Superb | 1884
1884-1-15 -26.27 -127.40 G | Achernar 17.1.32 60.27.22 | Aldebaran 17.3.52 78.58.47 | Beta Ceti 17.5.25 24.21.2
1884-1-16 -27.43 -126.9 G | Achernar 16.44.28 58.4.17 | Aldebaran 16.46.29 78.5.47 | Beta Ceti 16.47.48 22.4.7
1884-1-28 -48.48 -97.33 G | Achernar 15.53.27 36.31.39 | Aldebaran 15.58.10 72.38.4 | Beta Ceti 16.1.29 6.30.19 | Theta Eridani 16.3.48 36.11.44
1884-1-30 -50.57 -90.14 G | Achernar 15.24.44 33.49.14 | Canopus 15.27.9 68.48.24 | Rigel 15.30.5 68.44.9
1884-2-16 -37.45 -36.58 G | Achernar 11.0.39 17.33.59 | Theta Eridani 11.3.33 19.5.19 | Aldebaran 11.7.5 72.7.34
# 44, 373 | Earnock | 1884
1884-1-15 -12.15 -32.35 G | Aldebaran 10.28.41 78.59 | Beta Ceti 10.28.41 24.39
1884-1-16 -14.48 -33.10 G | Aldebaran 10.55.30 78.15 | Sirius 10.55.30 106.39 | Fomalhaut 10.55.30 26.36
1884-1-17 -17.0 -33.2 G | Aldebaran 10.10 77.29 | Fomalhaut 10.10 25.27 | Canopus 10.10 92.38 | Rigel 10.10 84.4 | Markab 10.10 22.55 | Beta Ceti 10.43 20.19 | Fomalhaut 10.43 25.17 | Markab 10.43 23.1
1884-1-18 -19.6 -33.6 G | Beta Ceti 10.12 18.10 | Fomalhaut 10.12 24.9 | Rigel 10.12 82.20 | Markab 10.12 24.8
1884-1-19 -21.50 -33.0 G | Beta Ceti 10.40 16.13 | Fomalhaut 10.40 23.9 | Rigel 10.40 80.49 | Markab 10.40 25.29
1884-1-20 -24.14 -31.50 G | Beta Ceti 10.20 14.20 | Fomalhaut 10.20 22.20 | Rigel 10.20 79.29 | Markab 10.20 26.42
1884-1-21 -25.50 -30.32 G | Beta Ceti 10.38 12.31 | Fomalhaut 10.38 21.39 | Rigel 10.38 78.7
1884-1-23 -25.48 -27.0 G | Beta Ceti 10.35 9.22 | Achernar 10.35 44.52 | Fomalhaut 10.35 20.42 | Alpha Arietis 10.35 49.16 | Rigel 10.35 75.32
1884-1-25 -29.35 -25.56 G | Beta Ceti 10.15 7.1 | Achernar 10.15 41.33 | Fomalhaut 10.15 20.30 | Alpha Arietis 10.15 50.23 | Rigel 10.15 73.19
1884-1-26 -31.0 -24.10 G | Beta Ceti 10.40 6.18 | Achernar 10.40 39.59
1884-1-27 -32.40 -22.0 G | Beta Ceti 10.47 6.4 | Achernar 10.47 38.19 | Rigel 10.47 71.16
1884-1-30 -38.40 -10.28 G | Achernar 10.53 34.5 | Rigel 10.53 69.5
# 44, 374 | A. S. Thomson's ship | 1884
1884-1-17 28.28 -16.1 G | Algenib 7.57.40 23.0.54 | Markab 8.17.40 21.20.51 | Beta Ceti 8.48.23 20.34.49 | Algenib 9.7.54 23.2.50
1884-1-18 28.27 -16.5 G | Algenib 8.19.30 24.10.17 | Markab 8.35.10 23.35.17 | Beta Ceti 8.47.10 18.28.23
1884-1-19 28.35 -15.43 G | Algenib 8.32.15 25.24.59 | Markab 8.57.20 26.33.44 | Beta Ceti 9.6.0 16.25.44 | Algenib 9.15.0 25.25.10
# 44, 464 | British Envoy | 1884
1884-1-23 -41.40 12.55 A | Aldebaran 21.0 74.40 | Canopus 21.0 80.14
1884-1-26 -44.9 23.50 A | Aldebaran 20.55 73.16 | Canopus 20.55 85.27 | Alpha Ceti 20.55 47.0
1884-1-31 -41.50 44.45 A | Aldebaran 20.55 72.28 | Canopus 20.55 67.46
1884-2-3 -42.30 57.45 A | Aldebaran 21.5 72.5 | Canopus 21.5 64.14
1884-2-16 -42.0 98.0 A | Canopus 21.10 51.34 | Betelgeuse 21.10 79.30
1884-2-20 -41.20 114.0 A | Aldebaran 21.5 73.10 | Canopus 21.5 49.12
1884-2-21 -41.5 118.40 A | Aldebaran 21.0 73.20 | Canopus 21.0 48.50 | Betelgeuse 21.0 78.40
1884-2-25 -39.56 133.20 A | Aldebaran 21.10 74.18 | Canopus 21.10 46.10
# 47, 117 | Earl of Shaftesbury | 1886a
1886-5-5 4.12 -22.0 G | Sirius 9.1.30 13.50 | Bellatrix 9.1.30 23.54
1886-5-7 3.36 -20.0 G | Sirius 8.24.4 8.23.20 | Bellatrix 8.24.4 30.34
# 47, 117 | Neto | 1886b
1886-12-4 31.54 -67.53 G | Arcturus 21.49.25 24.21.20 | Dubhe 21.57.13 66.33.0 | Spica 22.6.4 47.32.20
# 48, 311 | Olbers | 1888
1888-2-25 -30.1 -48.30 G | Antares 19.18.10 46.11 | Alpha Centauri 19.18.10 46.48 | Altair 19.18.10 55.15
# 48, 349 | Atlantic | 1888
1888-3-9 -22.17 -26.45 G | Alpha Centauri 18.56.24 68.43 | Antares 19.2.24 58.51
1888-3-10 -21.40 -27.9 G | Alpha Centauri 18.8.15 70.25 | Antares 18.3.25 59.56 | Altair 18.10 37.39
1888-3-11 -20.57 -27.5 G | Antares 18.42.30 61.11 | Alpha Centauri 18.48.10 72.12 | Altair 18.55.30 36.42
1888-3-13 -19.55 -27.5 G | Antares 18.39.40 63.27 | Alpha Centauri 18.44.25 75.36 | Altair 18.50.44 35.0
# 48, 398 | Alcester | 1888
1888-3-21 -3.24 88.32 G | Altair 10.43 31.17 | Deneb 10.43 56.4 | Venus 10.43 12.54
# 52, 572 | Earnock | 1892
1892-4-25 3.6 -31.20 G | Mars 18.10.14 53.20 | Vega 18.13.24 53.9 | Altair 18.16.9 37.24
1892-4-27 7.23 -34.20 G | Mars 17.36.0 54.34 | Vega 17.39.20 53.15 | Altair 17.41.40 39.4
1892-5-1 18.38 -39.50 G | Mars 17.57.0 57.16 | Vega 18.8.30 54.7 | Altair 18.12.20 42.39
# 52, 607 | Eaton Hall | 1892
1892-4-5 -17.30 -27.53 G | Vega 19.1.24 53.8 | Mars 19.1.24 34.52 | Alpha Centauri 19.1.24 91.18
"""

# distances that fit the orbit once a star, a figure or a day is read otherwise: ship, date, star and distance as printed; how to read them
READ = [("Malabar", "1843-3-10", "Regulus", "53.20", "Rigel", "53.20"),
        ("Malabar", "1843-3-13", "Canopus", "69.30", "Canopus", "65.30"),
        ("Dublin", "1843-3-4", "Fomalhaut", "48.44.30", "Achernar", "48.44.30"),
        ("Anonyma", "1844-12-30", "Fomalhaut", "28.32", "Fomalhaut", "26.32"),
        ("Superb", "1882-10-12", "Sirius", "53.0.29", "Sirius", "53.50.29"),
        ("Superb", "1882-11-4", "Canopus", "50.4.40", "Canopus", "50.40.4"),
        ("Superb", "1882-11-7", "Achernar", "49.4.40", "Canopus", "49.4.40"),
        ("Superb", "1882-11-7", "Canopus", "43.23.35", "Sirius", "43.23.35"),
        ("Superb", "1884-2-16", "Aldebaran", "72.7.34", "Aldebaran", "72.47.34"),
        ("British Envoy", "1884-1-26", "Canopus", "85.27", "Canopus", "75.27"),
        ("A. S. Thomson's ship", "1884-1-17", "Markab", "21.20.51", "Markab", "22.20.51"),
        ("Earnock", "1884-1-17", "Markab", "22.55", "Algenib", "22.55"),
        ("Earnock", "1884-1-17", "Markab", "23.1", "Algenib", "23.1"),
        ("Earnock", "1884-1-18", "Markab", "24.8", "Algenib", "24.8"),
        ("Earnock", "1884-1-19", "Markab", "25.29", "Algenib", "25.29"),
        ("Earnock", "1884-1-20", "Markab", "26.42", "Algenib", "26.42"),
        ("Earl of Shaftesbury", "1886-5-5", "Bellatrix", "23.54", "Betelgeuse", "23.54"),
        ("Earl of Shaftesbury", "1886-5-7", "Bellatrix", "30.34", "Betelgeuse", "30.34")]
DAY_EARLIER = [("Marco Polo", "1858-10-22")]


def sexa(x):
    sign = -1 if x.startswith("-") else 1
    return sign * sum(float(v) / 60 ** i for i, v in enumerate(x.lstrip("-").split(".")))


def julian(y, m, d):
    a = (14 - m) // 12
    return d + (153 * (m + 12 * a - 3) + 2) // 5 + 365 * (y + 4800 - a) + (y + 4800 - a) // 4 - (y + 4800 - a) // 100 + (y + 4800 - a) // 400 - 32045.5


def equation(t):  # apparent minus mean time, hours
    b = radians(360 * (t - 2408446.5) / 365.2422 - 81)  # from 1 January 1882
    return (9.87 * sin(2 * b) - 7.53 * cos(b) - 1.5 * sin(b)) / 60


def read():
    rows, head = [], None
    for line in TABLES.strip().splitlines():
        if line.startswith("#"):
            head = [v.strip() for v in line[1:].split("|")]
            continue
        first, *stars = [v.strip() for v in line.split("|")]
        date, lat, lon, kind = first.split()
        day = julian(*map(int, date.split("-")))
        for s in stars:
            star, hour, dist = s.rsplit(None, 2)
            t = day + sexa(hour) / 24
            if kind == "G":
                t += .5
            else:
                t -= sexa(lon) / 360
                if kind == "A":
                    t -= equation(t) / 24
            rows.append(dict(page=head[0], ship=head[1], comet=head[2], date=date, lat=sexa(lat), lon=sexa(lon), star=star, t=t, seen=sexa(dist)))
    return rows


def horizons(name, times):
    """Astrometric places (J2000) seen from the center of the Earth."""
    out = {}
    times = sorted(set(round(t, 5) for t in times))
    for i in range(0, len(times), 45):
        q = {"format": "text", "COMMAND": f"'{NAMES[name]}'", "EPHEM_TYPE": "OBSERVER", "CENTER": "'500@399'", "QUANTITIES": "'1'", "ANG_FORMAT": "DEG",
             "CSV_FORMAT": "YES", "CAL_FORMAT": "JD", "TLIST_TYPE": "JD", "TLIST": "'" + " ".join(f"{t:.5f}" for t in times[i:i + 45]) + "'"}
        r = urllib.request.Request("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q), headers={"User-Agent": "Mozilla/5.0 (compatible; research-reader)"})
        text = urllib.request.urlopen(r, timeout=60).read().decode()
        body = re.search(r"\$\$SOE(.*?)\$\$EOE", text, re.S)
        if not body:
            sys.exit(text[-800:])
        for line in body.group(1).strip().splitlines():
            v = [x.strip() for x in line.split(",")]
            nums = [x for x in v[1:] if re.fullmatch(r"-?[\d.]+", x)]
            out[round(float(v[0]), 5)] = tuple(map(float, nums[:2]))
        time.sleep(1)
    return out


def refracted(radec, t, lat, lon):
    """Azimuth and apparent altitude (degrees); precession moves the whole sky and is put into the hour angle only roughly."""
    gmst = (280.46061837 + 360.98564736629 * (t - 2451545)) % 360
    cent = (t - 2451545) / 36525
    ra, d = radec  # precess to the date, first order
    ra, d = ra + cent * (1.2812 + .5567 * sin(radians(ra)) * tan(radians(max(-85, min(85, d))))), d + cent * .5567 * cos(radians(ra))
    h, d, p = radians(gmst + lon - ra), radians(d), radians(lat)
    alt = asin(sin(p) * sin(d) + cos(p) * cos(d) * cos(h))
    az = atan2(-cos(d) * sin(h), sin(d) * cos(p) - cos(d) * sin(p) * cos(h))
    a = max(degrees(alt), -1)
    return degrees(az), a + 1.02 / tan(radians(a + 10.3 / (a + 5.11))) / 60, degrees(alt)


def gap(a, b):
    (r, d), (e, f) = [tuple(map(radians, p[:2])) for p in (a, b)]
    return degrees(acos(max(-1, min(1, sin(d) * sin(f) + cos(d) * cos(f) * cos(r - e)))))


def measure(r, place):
    t = round(r["t"], 5)
    comet = place[r["comet"]][t]
    if r["star"] in place:
        star = place[r["star"]][t]
    else:
        a, d, pa, pd = STARS[r["star"]]
        y = (t - 2451545) / 365.25 / 3.6e6
        star = a + pa * y / cos(radians(d)), d + pd * y
    (z1, a1, c1), (z2, a2, _) = [refracted(x, t, r["lat"], r["lon"]) for x in (comet, star)]
    r["true"] = gap((z1, a1), (z2, a2))
    r["diff"] = (r["seen"] - r["true"]) * 60
    r["high"] = c1


def main():
    rows = read()
    again = []
    for r in rows:
        for ship, date, star, seen, star2, seen2 in READ:
            if (r["ship"], r["date"], r["star"]) == (ship, date, star) and abs(r["seen"] - sexa(seen)) < 1e-6:
                again.append({**r, "star": star2, "seen": sexa(seen2), "was": r})
        if (r["ship"], r["date"]) in DAY_EARLIER:
            again.append({**r, "t": r["t"] - 1, "was": r})
    place = {c: horizons(c, [r["t"] for r in rows + again if r["comet"] == c]) for c in dict.fromkeys(r["comet"] for r in rows)}
    for p in ("Venus", "Mars"):
        place[p] = horizons(p, [r["t"] for r in rows + again if r["star"] == p])
    groups = {}
    for r in rows:
        measure(r, place)
        flag = "  <<<" if abs(r["diff"]) > 30 else ""
        print(f"{r['page']:>8} {r['ship']:22} {r['date']:10} {r['star']:17} measured {r['seen']:7.2f}  orbit {r['true']:7.2f}  {r['diff']:+7.1f}'  (altitude {r['high']:.0f}){flag}")
        groups.setdefault((r["comet"], r["ship"]), []).append(r["diff"])
    print()
    for (c, s), v in groups.items():
        print(f"{c:6} {s:22} {len(v):3} distances, median error {st.median(map(abs, v)):5.1f}', mean {st.mean(v):+6.1f}'")
    v = [abs(r["diff"]) for r in rows]
    print(f"\nAll: {len(v)} distances, median error {st.median(v):.1f}', within 10': {sum(x < 10 for x in v)}, within 30': {sum(x < 30 for x in v)}")

    print("\nRead otherwise:")
    for r in again:
        measure(r, place)
        w = r["was"]
        print(f"{r['ship']:22} {r['date']:10} {w['star']:10} {w['seen']:6.2f} ({w['diff']:+.0f}') as {r['star']:10} {r['seen']:6.2f}: {r['diff']:+.0f}'")
    changed = {id(r["was"]) for r in again}
    w = [abs(r["diff"]) for r in rows if id(r) not in changed] + [abs(r["diff"]) for r in again]
    print(f"With these: median error {st.median(w):.1f}', within 10': {sum(x < 10 for x in w)}, within 30': {sum(x < 30 for x in w)} of {len(w)}")


if __name__ == "__main__":
    main()
