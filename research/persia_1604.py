import swisseph as swe
def h(y,m,d): return d-(-(59*(m-1))//2)+(y-1)*354+(3+11*y)//30+1948439
W=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
for m in range(1,13):
    j=h(1013,m,16); y,mo,d,_=swe.revjul(j,swe.GREG_CAL); 
    print('16 of month',m,'%d-%02d-%02d'%(y,mo,d),W[j%7],end=' | ')
    j0=j+.0
    print([(n,round(swe.calc_ut(j0-.0,k,swe.FLG_MOSEPH)[0][0],1)) for n,k in (('Sun',0),('Moon',1),('Mer',2),('Ven',3),('Mar',4),('Jup',5),('Sat',6))])
# SN 1604 ecliptic of date
x=swe.calc_ut(2307199.5,0,4)
import math
def prec(ra,de,jd):
    T=(jd-2451545)/36525; s=math.radians(1/3600)
    z=(2306.2181*T+0.30188*T*T+0.017998*T**3)*s; Z=(2306.2181*T+1.09468*T*T+0.018203*T**3)*s; t=(2004.3109*T-0.42665*T*T-0.041833*T**3)*s
    A=math.cos(de)*math.sin(ra+z);B=math.cos(t)*math.cos(de)*math.cos(ra+z)-math.sin(t)*math.sin(de);C=math.sin(t)*math.cos(de)*math.cos(ra+z)+math.cos(t)*math.sin(de)
    return math.atan2(A,B)+Z,math.asin(C)
a,b=prec(math.radians(262.67),math.radians(-21.49),swe.julday(1604,10,10,12)); e=math.radians(23.49)
print('SN1604 lon',math.degrees(math.atan2(math.sin(a)*math.cos(e)+math.tan(b)*math.sin(e),math.cos(a)))%360,'lat',math.degrees(math.asin(math.sin(b)*math.cos(e)-math.cos(b)*math.sin(e)*math.sin(a))))
