from visibility_600_1250 import *
from ephemeris import magnitude
def azalt(ra,dec,J,lat,lon):
    h=D(swe.sidtime(J)*15+lon-ra);p=D(lat);d=D(dec); a=alt(ra,dec,J,lat,lon)
    return (math.degrees(math.atan2(-math.sin(h)*math.cos(d),math.sin(d)*math.cos(p)-math.cos(d)*math.sin(p)*math.cos(h)))%360,a)
def dusk(y,m,d,lat,lon,lim):
    J=jd(y,m,d,16,lon)
    while alt(*swe.calc_ut(J,swe.SUN,FLAGS|swe.FLG_EQUATORIAL)[0][:2],J,lat,lon)>lim: J+=1/1440
    return J
for lim in (-6,-10): 
    J=dusk(1203,7,28,30.3,120.2,lim)
    print('1203 Sun',lim,{n:tuple(round(v) for v in azalt(*star(*c,J),J,30.3,120.2)) for n,c in {'mu Sco':(252.97,-38),'lam Sco':(263.4,-37.1),'end of lodge Wei(gam Sgr)':(271.45,-30.4),'alp Aqr (Wei 危)':(331.4,-.3),'35 Ari (Wei 胃)':(40.86,27.7)}.items()}, 'Jupiter',[round(v) for v in azalt(*swe.calc_ut(J,swe.JUPITER,FLAGS|swe.FLG_EQUATORIAL)[0][:2],J,30.3,120.2)])
for m,d in ((9,20),(10,1),(10,10),(10,27),(11,10)):
    J=dusk(1217,m,d,48.3,10.45,-10); print('1217',m,d,'T CrB az alt',[round(v) for v in azalt(*star(239.88,25.92,J),J,48.3,10.45)],'Venus',[round(v) for v in azalt(*swe.calc_ut(J,swe.VENUS,FLAGS|swe.FLG_EQUATORIAL)[0][:2],J,48.3,10.45)],'mag %.1f'%magnitude('Venus',J))
for d in (9,10):
    J=dusk(642,8,d,34.5,135.8,-8); swe.set_topo(135.8,34.5,50)
    mo=swe.calc_ut(J,swe.MOON,FLAGS|swe.FLG_EQUATORIAL|swe.FLG_TOPOCTR)[0]; print('642 Aug',d,'Moon',[round(x,1) for x in mo[:2]],{b:round(sep(mo,swe.calc_ut(J,getattr(swe,b.upper()),FLAGS|swe.FLG_EQUATORIAL)[0]),1) for b in('Venus','Mars','Jupiter','Saturn','Mercury')},'elong',round(swe.pheno_ut(J,swe.MOON)[2]))
# Song Huizong etc: moon phase Jan-Feb 1034
J=jd(1034,1,15,20,38)
for k in range(0,28,1):
    e=(swe.calc_ut(J+k,swe.MOON,FLAGS)[0][0]-swe.calc_ut(J+k,swe.SUN,FLAGS)[0][0])%360
    if e<13 or 174<e<187: print('1034',swe.revjul(J+k,0)[:3],round(e))
