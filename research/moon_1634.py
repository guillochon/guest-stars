"""Did the Moon cover Epsilon Piscium at Changping on 2 February 1634? Needs swisseph."""
import math, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import swisseph as swe
from ephemeris import FLAGS, jd
swe.set_topo(116.2,40.2,50); F=FLAGS|swe.FLG_TOPOCTR|swe.FLG_EQUATORIAL
def sp(a,b):
    a0,a1,b0,b1=map(math.radians,(a[0],a[1],b[0],b[1])); return math.degrees(math.acos(min(1,math.sin(a1)*math.sin(b1)+math.cos(a1)*math.cos(b1)*math.cos(a0-b0))))
S=(15.7359+0.080*366/3600,7.8901-0.026*366/3600)     # J2000 place moved back by proper motion
def alt(p,J):
    h=math.radians(swe.sidtime(J)*15+116.2-p[0]); L=math.radians(40.2); d=math.radians(p[1])
    return math.degrees(math.asin(math.sin(L)*math.sin(d)+math.cos(L)*math.cos(d)*math.cos(h)))
for k in range(1230,1420,10):
    J=jd(1634,2,2,k/60,116.2); m=swe.calc_ut(J,1,F|swe.FLG_J2000|swe.FLG_NONUT)[0]; r=math.degrees(math.asin(1737.4/(m[2]*149597870.7)))
    print("%02d:%02d  star %+5.1f' from the limb%s; Moon %.0f deg up, %.0f%% lit"%(k//60,k%60,60*(sp(m,S)-r)," COVERED" if sp(m,S)<r else "",alt(swe.calc_ut(J,1,F)[0],J),100*swe.pheno_ut(J,1,FLAGS)[1]))
