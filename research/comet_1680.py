"""The great comet of 1680 (C/1680 V1) as seen from Asia: place in the sky and distance from the Sun. Made 2026-12-23.

Perihelion distance, time and inclination as in the JPL list of comets; node and argument still to be checked against a
published table. Parabola. Needs pyswisseph. Run: python research/comet_1680.py
"""
import math,swisseph as swe
q,e,w,O,i=0.00622,0.999986,350.6128,276.6339,60.6784
T=swe.julday(1680,12,18,0.4876*24)
k=0.01720209895
def hel(jd):
    dt=jd-T; W=3*k/math.sqrt(2)*dt/(q**1.5)/1  # parabolic
    a=W/2; y=(a+math.sqrt(a*a+1))**(1/3); s=y-1/y; nu=2*math.atan(s); r=q*(1+s*s)
    R=math.radians; u=R(w)+nu
    x=r*(math.cos(R(O))*math.cos(u)-math.sin(R(O))*math.sin(u)*math.cos(R(i)))
    Y=r*(math.sin(R(O))*math.cos(u)+math.cos(R(O))*math.sin(u)*math.cos(R(i)))
    z=r*math.sin(u)*math.sin(R(i)); return x,Y,z,r
def geo(jd,ut=True):
    s,_=swe.calc(jd,swe.SUN,swe.FLG_MOSEPH|swe.FLG_J2000|swe.FLG_XYZ|swe.FLG_TRUEPOS)
    h=hel(jd); v=[h[n]+s[n] for n in range(3)]; d=math.sqrt(sum(c*c for c in v))
    lon=math.degrees(math.atan2(v[1],v[0]))%360; lat=math.degrees(math.asin(v[2]/d))
    sd=math.sqrt(sum(c*c for c in s[:3])); el=math.degrees(math.acos(sum(v[n]*s[n] for n in range(3))/d/sd))
    ec=math.radians(23.4393); l,b=math.radians(lon),math.radians(lat)
    ra=math.degrees(math.atan2(math.sin(l)*math.cos(ec)-math.tan(b)*math.sin(ec),math.cos(l)))%360
    de=math.degrees(math.asin(math.sin(b)*math.cos(ec)+math.cos(b)*math.sin(ec)*math.sin(l)))
    return ra,de,h[3],d,el
if __name__=='__main__':
    for lab,y,m,d,ut in [('Siam noon',1680,12,18,5.3),('Siam noon',1680,12,19,5.3),('Siam 3pm',1680,12,19,8.3),('Siam noon',1680,12,20,5.3),('Tegal',1680,11,27,19),('Hooghly',1680,11,28,22.5),('Ambon',1680,11,17,18.5),('Hooghly',1680,12,29,13),('Batavia',1681,1,6,12.4),('Bat',1681,1,8,11.4),('Bat',1681,1,11,13),('Bat',1681,1,13,14),('Bat',1681,1,16,13),('Bat',1681,1,19,13),('Bat',1681,1,21,13),('Bat',1681,1,22,13),('Bat',1681,1,24,13)]:
        r=geo(swe.julday(y,m,d,ut)); print(lab,y,m,d,ut,'RA %.1f Dec %.1f r %.4f delta %.3f elong %.2f'%r)
