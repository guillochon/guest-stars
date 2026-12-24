from visibility_600_1250 import *
from ephemeris import magnitude, elongation
lat,lon=34.3,108.9
print('Dongjing 837',{n:tuple(round(x,1) for x in star(*c,jd(837,5,1,20,lon))) for n,c in dict(mu=(95.74,22.51),gam=(99.43,16.4),eps=(100.98,25.13),xi=(101.32,12.9),lam=(109.52,16.54)).items()})
for m,d in ((4,24),(4,29),(5,3),(5,8),(5,13),(5,17),(5,21),(5,25)):
    J0=jd(837,m,d,17,lon)
    J=next(J0+k/1440 for k in range(420) if alt(*swe.calc_ut(J0+k/1440,swe.SUN,FLAGS|swe.FLG_EQUATORIAL)[0][:2],J0+k/1440,lat,lon)<-8)
    out=[]
    for b in ('Mercury','Venus'):
        p=swe.calc_ut(J,getattr(swe,b.upper()),FLAGS|swe.FLG_EQUATORIAL)[0][:2]
        out.append('%s RA %.1f dec %.1f alt %.0f mag %.1f to mu Gem %.0f'%(b,p[0],p[1],alt(*p,J,lat,lon),magnitude(b,J),sep(p,star(95.74,22.51,J))))
    print(m,d,out)
# 1145 guest star days; 1175; count of all nights: planet in the same lodge for the located rows
