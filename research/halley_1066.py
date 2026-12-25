"""Where Halley's comet stood in the evenings of 1066, to test the Bustan al-jami' (star in Cancer, AH 457).
Perihelion 20.9 March 1066 and q from Yeomans & Kiang 1981; e, peri and node interpolated between the tabulated
returns of 837 and 1145, which is good to about a degree. Run from the repo root: python research/halley_1066.py"""
import sys, math; sys.path.insert(0,__file__.replace("\\","/").rsplit("/",1)[0])
import swisseph as swe
from halley_837_1145 import comet
from ephemeris import jd
f=(1066-837)/(1145-837); mix=lambda a,b:a+f*(b-a)
H=(swe.julday(1066,3,20,.93*24,0),.5745,mix(.9678055,.9687853),mix(100.08403,103.68573),mix(44.21516,48.33830),mix(163.44258,163.22004))
S='Ari Tau Gem Can Leo Vir Lib Sco Sag Cap Aqu Pis'.split()
for m,d,h in [(4,3,4),(4,10,4),(4,16,4),(4,20,4),(4,23,20),(4,24,20),(4,25,20),(4,26,20),(4,27,20),(4,28,20),(4,30,20),(5,3,20),(5,10,20),(5,20,20),(6,1,20),(6,7,20)]:
    J=jd(1066,m,d,h,36.2); p,r,de,el,dr=comet(J,*H); e=math.radians(23.57); a,b=map(math.radians,p)
    lon=math.degrees(math.atan2(math.sin(a)*math.cos(e)+math.tan(b)*math.sin(e),math.cos(a)))%360
    print(f"{m}-{d:02} RA {p[0]:.0f} dec {p[1]:+.0f} lon {S[int(lon//30)]} {lon%30:.0f} dist {de:.2f} elong {el:.0f}{'E' if dr>0 else 'W'}")
