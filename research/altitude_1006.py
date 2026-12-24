"""Greatest altitude of SN 1006 in May 1006 at places in Europe (IAU 1976 precession, no refraction and with 0.3 deg at 3 deg)"""
import math as m
ra,dec=m.radians(225.71),m.radians(-41.93); T=(1006.33-2000)/100
z=lambda *c: m.radians(sum(k*T**(i+1) for i,k in enumerate(c))/3600)
zeta,zz,th=z(2306.2181,.30188,.017998),z(2306.2181,1.09468,.018203),z(2004.3109,-.42665,-.041833)
A=m.cos(dec)*m.sin(ra+zeta);B=m.cos(th)*m.cos(dec)*m.cos(ra+zeta)-m.sin(th)*m.sin(dec);C=m.sin(th)*m.cos(dec)*m.cos(ra+zeta)+m.cos(th)*m.sin(dec)
d=m.degrees(m.asin(C)); r=(m.degrees(m.atan2(A,B)+zz))%360
print('RA %.2f dec %.2f'%(r,d))
for n,l in dict(Benevento=41.13,Venice=45.44,StGallen=47.42,Metz=49.12,Mouzon=49.61,Lobbes=50.35,Liege=50.64,Utrecht=52.09).items():
    h=90-l+d; R=1/m.tan(m.radians(h+7.31/(h+4.4)))/60 if h>-1 else 0; 
    H=-m.tan(m.radians(l))*m.tan(m.radians(d)); up=2*m.degrees(m.acos(max(-1,min(1,H))))/15
    print(n,'max alt %.1f, with refraction %.1f; hours above horizon %.1f'%(h,h+R,up))
