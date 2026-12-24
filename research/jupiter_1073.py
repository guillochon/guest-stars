import sys
from halley_837_1145 import *
from ephemeris import magnitude
import random
G=(3.309,15.184);A=(2.097,29.09);K=(11.835,24.267);P=(346.19,15.205) # gam Peg, alp And, zet And(Kui), alp Peg
def pl(b,J): return swe.calc_ut(J,getattr(swe,b.upper()),FLAGS|swe.FLG_EQUATORIAL)[0][:2]
for y,m,d in ((1073,8,24),(1073,9,10),(1074,8,19)):
    J=jd(y,m,d,22,126.5); print(y,m,d,'gamPeg',star(*G,J),'alpPeg',star(*P,J))
    for b in ('Venus','Mars','Jupiter','Saturn'):
        p=pl(b,J); print('  ',b,[round(x,1) for x in p],'dRA to gamPeg %.1f'%((p[0]-star(*G,J)[0]+180)%360-180),'mag %.1f sep %.1f'%(magnitude(b,J),sep(p,star(*G,J))))
# chance: any night-visible bright planet within +-3 deg RA of gamma Peg & south of it, random dates 900-1300
random.seed(1); n=20000; c={'Jupiter':0,'Saturn':0,'Mars':0,'Venus':0}; any_=0; bright=0
for _ in range(n):
    J=random.uniform(swe.julday(900,1,1,0,0),swe.julday(1300,1,1,0,0)); g=star(*G,J); s=pl('Sun',J); hit=False
    for b in c:
        p=pl(b,J)
        if abs((p[0]-g[0]+180)%360-180)<4 and p[1]<g[1] and sep(p,s)>15:
            c[b]+=1; hit=True
            if b=='Jupiter': bright+=1
    any_+=hit
print('chance within 4 deg RA',{k:v/n for k,v in c.items()},any_/n)
# day names: gengshen in the 7th month 1073?
def cyc(J): return (int(J+.5)+49)%60  # 0=jiazi
S='甲乙丙丁戊己庚辛壬癸';B='子丑寅卯辰巳午未申酉戌亥'
for y,m,d in ((1073,8,24),(1073,9,10),(1074,8,19),(1065,8,1),(1065,9,11)):
    k=cyc(swe.julday(y,m,d,12,0)); print(y,m,d,S[k%10]+B[k%12])
for y in (1073,1074):
    J=swe.julday(y,7,20,0,0)
    for i in range(70):
        a=swe.calc_ut(J+i,swe.MOON,FLAGS)[0][0]-swe.calc_ut(J+i,swe.SUN,FLAGS)[0][0]; b=swe.calc_ut(J+i+1,swe.MOON,FLAGS)[0][0]-swe.calc_ut(J+i+1,swe.SUN,FLAGS)[0][0]
        if a%360>300 and b%360<60: print('new moon',swe.revjul(J+i+.35,0)[:3])
