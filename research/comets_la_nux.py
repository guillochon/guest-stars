"""La Nux's measurements of the comets of 1766 and 1770 on the island of Bourbon, against the modern orbits.

Source: Bibliotheque Sainte-Genevieve, Ms. 2319 (archive.org BSG_MS2319), ff. 2-3 (1770) and 5-8 (1766), read from
the page pictures. De La Nux measured at Saint-Paul (21.01 S, 55.27 E) with a pocket watch set by sunset and noon; the
times below are corrected as their margin says. Pingre (1784, pp. 78-82) printed the notes of 1766, found them up to
two degrees off the orbit of 1784, and denied that the star near the comet on 8 May was Mu Piscium.

1. Distances in 1766 and 1770 against JPL Horizons (refraction and parallax included).
2. The star written with a sigma in 1770 is Sigma Sagittarii (not Mu); one reading, 51 deg 28', is 5 degrees too small.
3. The rising of the comet and of Mu Piscium over the same mountain, 9-13 May 1766.
4. One orbit for the April positions (JPL's orbit stands in for Messier's observations, 1') and all of La Nux's notes.
5. The measurement at the Cape on 8 May 1766 (Venus to the comet 16 deg 46').

Run: uv run -q --no-project --with pyswisseph --with numpy --with scipy python research/comets_la_nux.py
"""
import datetime
import urllib.parse
import urllib.request
from math import *

import numpy as np
import swisseph as s
from scipy.optimize import least_squares

def hz(des,a,b,step,lon=55.27,lat=-21.01,q='1,4'):
    p={'format':'text','COMMAND':f"'DES={des};CAP;NOFRAG'",'OBJ_DATA':"'NO'",'MAKE_EPHEM':"'YES'",'EPHEM_TYPE':"'OBSERVER'",'CENTER':"'coord@399'",'COORD_TYPE':"'GEODETIC'",'SITE_COORD':f"'{lon},{lat},0.05'",'START_TIME':f"'{a}'",'STOP_TIME':f"'{b}'",'STEP_SIZE':f"'{step}'",'QUANTITIES':"'1,4,20'",'ANG_FORMAT':"'DEG'",'CSV_FORMAT':"'YES'",'EXTRA_PREC':"'YES'",'APPARENT':"'REFRACTED'"}
    return urllib.request.urlopen(urllib.request.Request('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(p),headers={'User-Agent':'Mozilla/5.0 (compatible; research-reader)'}),timeout=60).read().decode()
LON,LAT=55.27,-21.01
STAR={'Altair':(297.6958,8.8683,536,385),'Rasalhague':(263.7336,12.5600,108,-222),'Vega':(279.2347,38.7837,201,286),'sigma Sgr':(283.8164,-26.2967,14,-53),'mu1 Sgr':(273.4409,-21.0588,1,-1),'mu2 Sgr':(273.80,-20.728,0,0),
 'gamma Peg':(3.3090,15.1836,2,-9),'beta Cet':(10.8974,-17.9866,233,32),'mu Psc':(22.5463,6.1438,293,-41),'alpha Cap':(304.5136,-12.5449,62,2)}
def load(f):
    R=[]
    for l in f.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines():
        v=l.split(','); t=datetime.datetime.strptime(v[0].strip(),'%Y-%b-%d %H:%M'); R.append((s.julday(t.year,t.month,t.day,t.hour+t.minute/60),float(v[3]),float(v[4]),float(v[5]),float(v[6])))
    return R
H={'66':load(hz('1766 G1','1766-04-28','1766-05-14','10m')),'70':load(hz('1770 L1','1770-06-26','1770-07-02','5m'))}
def ut(y,m,d,h): # apparent solar time -> UT
    t=s.julday(y,m,d,h-LON/15); return t-s.time_equ(t) if True else t
def comet(k,t):
    R=H[k]; i=next(i for i in range(len(R)-1) if R[i][0]<=t<=R[i+1][0]); a,b=R[i],R[i+1]; f=(t-a[0])/(b[0]-a[0])
    return [a[j]+f*(b[j]-a[j]) for j in (1,2,3,4)]
def star(n,t):
    ra,de,pa,pd=STAR[n]; y=(t-2451545)/365.25; ra+=pa*y/3.6e6/cos(radians(de)); de+=pd*y/3.6e6; return ra,de
def altaz(ra,de,t): # J2000 -> apparent altitude, azimuth with refraction
    J=s.FLG_MOSEPH; c=cos(radians(de)); x=[c*cos(radians(ra)),c*sin(radians(ra)),sin(radians(de))]
    T=(t-2451545)/36525; z=radians((2306.2181*T+.30188*T*T)/3600); zz=radians((2306.2181*T+1.09468*T*T)/3600); th=radians((2004.3109*T-.42665*T*T)/3600)
    A=cos(radians(de))*sin(radians(ra)+z); B=cos(th)*cos(radians(de))*cos(radians(ra)+z)-sin(th)*sin(radians(de)); C=sin(th)*cos(radians(de))*cos(radians(ra)+z)+cos(th)*sin(radians(de))
    r=atan2(A,B)+zz; d=asin(C); ha=radians(s.sidtime(t)*15+LON)-r; p=radians(LAT)
    al=asin(sin(p)*sin(d)+cos(p)*cos(d)*cos(ha)); az=atan2(-cos(d)*sin(ha),sin(d)*cos(p)-cos(d)*cos(ha)*sin(p))
    h=degrees(al); ref=1.02/tan(radians(h+10.3/(h+5.11)))/60 if h>-1 else 0
    return h+ref,degrees(az)%360
def sep(a,b):
    (d1,r1),(d2,r2)=[(radians(x[0]),radians(x[1])) for x in (a,b)]; return degrees(acos(min(1,sin(d1)*sin(d2)+cos(d1)*cos(d2)*cos(r1-r2))))
def run(k,rows):
    for (y,m,d,h,n,obs) in rows:
        t=ut(y,m,d,h); ra,de,az,el=comet(k,t); al=altaz(ra,de,t); st=altaz(*star(n,t),t); c=sep(al,st)
        print(f'{m}/{d} {int(h)}:{round(h%1*60):02} {n:11} seen {obs:6.2f} calc {c:6.2f} diff {(obs-c)*60:+6.0f}\'  comet alt {al[0]:.1f} (hz {el:.1f}) az {al[1]:.1f} star alt {st[0]:.0f}')
def dm(d,m): return d+m/60
def hm(h,m): return h+m/60

J=[.40603,.84763,7.865,76.263,178.699,2366195.409]; K=.01720209895
def earth(t):
    p=s.calc_ut(t,0,s.FLG_MOSEPH|s.FLG_J2000|s.FLG_XYZ|s.FLG_EQUATORIAL)[0]; return np.array(p[:3])
def pos(el,t):
    q,e,i,O,w,T=el; a=q/(1-e); n=K/a**1.5; i,O,w=map(radians,(i,O,w)); g=earth(t); lt=0
    for _ in range(3):
        M=(n*(t-lt-T)+pi)%(2*pi)-pi; E=M+e*sin(M) if abs(M)>.3 else M
        for _ in range(50): E-= (E-e*sin(E)-M)/(1-e*cos(E))
        x,y=a*(cos(E)-e),a*sqrt(1-e*e)*sin(E); r=hypot(x,y); u=atan2(y,x)+w
        h=np.array([r*(cos(O)*cos(u)-sin(O)*sin(u)*cos(i)),r*(sin(O)*cos(u)+cos(O)*sin(u)*cos(i)),r*sin(u)*sin(i)]); ep=radians(23.4392911)
        eq=np.array([h[0],h[1]*cos(ep)-h[2]*sin(ep),h[1]*sin(ep)+h[2]*cos(ep)]); v=eq+g; d=np.linalg.norm(v); lt=d*.0057755
    return degrees(atan2(v[1],v[0]))%360,degrees(asin(v[2]/d))
D=[(4,29,hm(5,24.75),'gamma Peg',dm(17,52)),(4,29,hm(5,31.2),'beta Cet',dm(27,39)),(5,1,hm(5,18.5),'gamma Peg',dm(18,12)),(5,1,hm(5,30),'beta Cet',27.0),(5,2,hm(5,19.5),'beta Cet',dm(26,49)),(5,2,hm(5,31),'gamma Peg',dm(18,24)),
 (5,3,hm(5,14.5),'beta Cet',dm(26,28.5)),(5,3,hm(5,20),'gamma Peg',dm(18,40.5)),(5,6,hm(5,8),'beta Cet',dm(26,21)),(5,6,hm(5,14.5),'gamma Peg',dm(19,52))]
TM=[(9,hm(4,46),3.5),(10,hm(4,43.75),5),(11,hm(4,40),8.5),(13,hm(4,33.2),13.8)]
AP=[s.julday(1766,4,d,20) for d in (6,8,9,10,11,12,13)]; REF=[pos(J,t) for t in AP]
def res(el,full=False,ing=False):
    o=[]
    for t,(r,d) in zip(AP,REF):
        if t<AP[1]: continue
        a=pos(el,t); o+=[(a[0]-r)*cos(radians(d))*60/1.0,(a[1]-d)*60/1.0]
    for m,d,h,n,x in D:
        t=ut(1766,m,d,h); o.append((sep(altaz(*pos(el,t),t),altaz(*star(n,t),t))-x)*60/5)
    for d,h,dt in TM: # star and comet reach the same altitude dt minutes apart
        t=ut(1766,5,d,h); a=altaz(*star('mu Psc',t),t)[0]; t2=t+dt/1440; b=altaz(*pos(el,t2),t2)[0]; o.append((b-a)*60/10)
    return np.array(o)
def show(el,l):
    r=res(el); print(l,'elements',[round(float(x),4) for x in el],'period %.2f y'%((el[0]/(1-el[1]))**1.5),'\n April (arcmin)',np.round(r[:12],1),'\n distances (arcmin)',np.round(r[12:22]*5),'\n comet minus star at the mountain (arcmin)',np.round(r[22:]*10),'chi2 %.1f'%(r@r)); print(' apr 6: RA,dec diff from JPL',[(pos(el,AP[0])[k]-REF[0][k])*60 for k in(0,1)])

if __name__ == '__main__':
    run('70',[(1770,6,26,hm(19,24),n,dm(20,25)) for n in ('sigma Sgr','mu1 Sgr')]+[(1770,6,26,hm(20,51),'Altair',dm(25,15)),(1770,6,27,hm(1,56),'sigma Sgr',dm(20,56)),(1770,6,27,hm(2,17),'Altair',dm(24,56)),(1770,6,27,hm(2,37),'sigma Sgr',21.0),(1770,6,27,hm(5,37),'Altair',dm(24,46)),
     (1770,6,27,hm(20,37),'sigma Sgr',23.5),(1770,6,27,hm(20,42),'Rasalhague',dm(22,5)),(1770,6,28,hm(20,31),'Rasalhague',dm(18,24)),(1770,6,28,hm(21,33),'sigma Sgr',dm(28,36)),(1770,6,29,hm(3,19),'Rasalhague',17.5),(1770,6,29,hm(4,2),'sigma Sgr',dm(30,39)),
     (1770,6,29,hm(18,47),'Rasalhague',dm(15,55)),(1770,6,29,hm(20,28),'sigma Sgr',dm(37,39)),(1770,6,29,hm(20,33),'Altair',dm(17,42)),(1770,6,29,hm(20,41),'Rasalhague',dm(15,41)),(1770,6,29,hm(20,58),'Vega',dm(27,54)),(1770,6,29,hm(23,1.5),'sigma Sgr',dm(38,45)),(1770,6,29,hm(23,6),'Vega',dm(26,3)),(1770,6,29,hm(23,18),'Altair',dm(17,27)),(1770,6,29,hm(23,23.5),'Rasalhague',dm(16,2)),
     (1770,6,30,hm(20,21),'Rasalhague',dm(24,45)),(1770,6,30,hm(20,28.5),'Altair',dm(25,10)),(1770,6,30,hm(20,35),'Vega',dm(9,23)),(1770,6,30,hm(20,42),'sigma Sgr',dm(51,28.3)),(1770,6,30,hm(21,47),'Rasalhague',dm(26,1)),(1770,6,30,hm(21,50),'Altair',dm(26,26)),
     (1770,7,1,hm(3,32.5),'Altair',dm(32,15)),(1770,7,1,hm(3,35),'Rasalhague',dm(32,12)),(1770,7,1,hm(3,42.5),'Vega',dm(4,5))])
    print()
    run('66',[(1766,4,29,hm(5,24.75),'gamma Peg',dm(17,52)),(1766,4,29,hm(5,31.2),'beta Cet',dm(27,39)),(1766,5,1,hm(5,18.5),'gamma Peg',dm(18,12)),(1766,5,1,hm(5,30),'beta Cet',27.0),(1766,5,2,hm(5,19.5),'beta Cet',dm(26,49)),(1766,5,2,hm(5,31),'gamma Peg',dm(18,24)),
     (1766,5,3,hm(5,14.5),'beta Cet',dm(26,28.5)),(1766,5,3,hm(5,20),'gamma Peg',dm(18,40.5)),(1766,5,6,hm(5,8),'beta Cet',dm(26,21)),(1766,5,6,hm(5,14.5),'gamma Peg',dm(19,52))])
    print('nucleus comes over the mountain: altitude and azimuth')
    for d,h,zd in ((29,hm(5,20.67),83.87),(1,hm(5,12.75),None),(2,hm(5,8.25),None),(4,hm(5,3),None),(5,hm(5,0),83.67),(6,hm(4,57),None),(7,hm(4,57),83.95),(8,hm(4,51),None),(9,hm(4,49.5),None),(10,hm(4,48.75),None),(11,hm(4,48.5),None),(13,hm(4,47),None)):
        m=4 if d>20 else 5; t=ut(1766,m,d,h); ra,de,*_=comet('66',t); a=altaz(ra,de,t); ss=s.calc_ut(t,0,s.FLG_MOSEPH)[0]; q=s.azalt(t,s.ECL2HOR,(LON,LAT,0),0,10,ss[:3]); mu=altaz(*star('mu Psc',t),t)
        print(m,d,f'{int(h)}:{h%1*60:04.1f} comet alt {a[0]:.2f} az {a[1]:.2f}',f'seen alt {90-zd:.2f}' if zd else '', f'Sun {q[1]:.0f}; mu Psc alt {mu[0]:.2f} az {mu[1]:.2f}')
    # check against Horizons (topocentric parallax at 0.7 au is 12 arcsec, ignored)
    t=s.julday(1766,5,3,1.5); print('check',pos(J,t),comet('66',t)[:2])
    show(J,'JPL')
    sc=np.array([.01,.02,.3,2,2,.3]); f=least_squares(lambda z:res(np.array(J)+z*sc),np.zeros(6),x_scale=1); el=np.array(J)+f.x*sc; show(el,'fit')
    C=np.linalg.inv(f.jac.T@f.jac); print('sigma',np.round(np.sqrt(np.diag(C))*sc,4))
    t=ut(1766,5,8,hm(4,51)); c=pos(el,t); st=star('mu Psc',t); print('8 May star minus comet: RA %+.2f dec %+.2f'%((st[0]-c[0])*cos(radians(c[1])),st[1]-c[1]))
    LON, LAT = 18.42, -33.92
    t0 = s.julday(1766, 5, 8, hm(5, 5) - LON / 15); t = t0 - s.time_equ(t0)
    p = s.calc_ut(t, 3, s.FLG_MOSEPH | s.FLG_EQUATORIAL | s.FLG_J2000)[0]; c = comet('66', t)
    print('Cape, 8 May: Venus to the comet %.2f deg, measured 16.77' % sep(altaz(p[0], p[1], t), altaz(c[0], c[1], t)))
    for day in (3, 7):  # the French colony at Port Saint-Louis
        R = load(hz('1766 G1', f'1766-05-{day:02} 09:00', f'1766-05-{day:02} 12:00', '30m', -58.13, -51.55)); LON, LAT = -58.13, -51.55
        for r in R:
            ss = s.calc_ut(r[0], 0, s.FLG_MOSEPH)[0]; q = s.azalt(r[0], s.ECL2HOR, (LON, LAT, 0), 0, 10, ss[:3])
            print('Falklands, %d May, %.1f h local: comet height %.1f, azimuth %.0f; Sun %.0f' % (day, (r[0] + .5) % 1 * 24 + LON / 15, r[4], r[3], q[1]))
