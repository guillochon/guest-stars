"""San'a calendar of AH 396 from the chronicle's weekdays, and the rising of SN 1006 there."""
import swisseph as swe, math
W=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
def h(y,m,d): return d-(-(59*(m-1))//2)+(y-1)*354+(3+11*y)//30+1948439
cal=lambda j: '%d-%02d-%02d'%swe.revjul(j,swe.JUL_CAL)[:3]
for (y,m,d,w) in [(395,8,1,'Sun'),(395,10,8,'Wed'),(396,10,8,'Sun'),(396,11,1,'Tue'),(397,1,17,'Sat'),(397,2,13,'Mon'),(397,6,27,'Thu'),(397,7,25,'Thu'),(397,8,12,'Sat')]:
    j=h(y,m,d); o=[k for k in range(-3,4) if W[(j+k)%7]==w]
    print(y,m,d,w,'tabular',cal(j),W[j%7],'match offset',o,[cal(j+k) for k in o])
# rising
lat,lon,alt=15.35,44.2,2300
# SN1006 J2000 15:02:22 -42:06; precess to 1006
jd0=swe.julday(1006,4,17,12,swe.JUL_CAL)
def prec(ra,de,jd):
    T=(jd-2451545)/36525; s=math.radians(1/3600)
    z=(2306.2181*T+0.30188*T*T+0.017998*T**3)*s; Z=(2306.2181*T+1.09468*T*T+0.018203*T**3)*s; t=(2004.3109*T-0.42665*T*T-0.041833*T**3)*s
    A=math.cos(de)*math.sin(ra+z);B=math.cos(t)*math.cos(de)*math.cos(ra+z)-math.sin(t)*math.sin(de);C=math.sin(t)*math.cos(de)*math.cos(ra+z)+math.cos(t)*math.sin(de)
    return math.atan2(A,B)+Z,math.asin(C)
ra,de=prec(math.radians(225.592),math.radians(-42.10),jd0)
print('RA,Dec 1006',math.degrees(ra)%360,math.degrees(de))
eps=math.radians(23.57); lam=math.degrees(math.atan2(math.sin(ra)*math.cos(eps)+math.tan(de)*math.sin(eps),math.cos(ra)))%360
print('ecl lon',lam)
def altaz(jd,ra,de):
    H=math.radians((swe.sidtime(jd)*15+lon))-ra; p=math.radians(lat)
    a=math.asin(math.sin(p)*math.sin(de)+math.cos(p)*math.cos(de)*math.cos(H)); return math.degrees(a)
def sunalt(jd):
    x=swe.calc_ut(jd,0,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0]; return altaz(jd,math.radians(x[0]),math.radians(x[1]))
def cross(f,a,lo,hi,up):
    for i in range(1440):
        t=lo+i/1440
        if (f(t)<a)==up and (f(t+1/1440)>=a)==up: return t
for m,d in [(4,1),(4,10),(4,15),(4,16),(4,17),(4,18),(4,20),(4,25),(4,30),(5,2)]:
    j=swe.julday(1006,m,d,12,swe.JUL_CAL)
    ss=cross(sunalt,-0.83,j,j+.5,False); r=cross(lambda t:altaz(t,ra,de),-0.57,j,j+1,True); r3=cross(lambda t:altaz(t,ra,de),3,j,j+1,True)
    print(m,d,'rise minus sunset %.0f min; 3deg up %.0f min'%((r-ss)*1440,(r3-ss)*1440))
for n,k in [('Venus',3),('Mars',4),('Jup',5),('Sat',6),('Moon',1),('Sun',0)]:
    x=swe.calc_ut(jd0,k,swe.FLG_MOSEPH)[0]; print(n,round(x[0],1),round(swe.pheno_ut(jd0,k,swe.FLG_MOSEPH)[4],1))
print('Alphard..mansions: kappa Vir, beta Sco lon'); 
for nm,r0,d0 in [('iota Vir',214.0,-6.0),('kap Vir',213.22,-10.27),('bet Sco',241.36,-19.81),('alp Lib',222.72,-16.04)]:
    a,b=prec(math.radians(r0),math.radians(d0),jd0); print(nm,round(math.degrees(math.atan2(math.sin(a)*math.cos(eps)+math.tan(b)*math.sin(eps),math.cos(a)))%360,1))
