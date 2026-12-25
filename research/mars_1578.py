"""Bright planets over Skanderborg, September 1578 (old calendar). Needs pyswisseph (Moshier)."""
import swisseph as swe
F=swe.FLG_MOSEPH
def el(jd,p):
    s=swe.calc_ut(jd,0,F)[0][0]; return (swe.calc_ut(jd,p,F)[0][0]-s)%360
print('Mars oppositions 1556-1600 (Julian dates), magnitude, longitude')
jd=swe.julday(1556,1,1,0,swe.JUL_CAL); prev=el(jd,4)
while jd<swe.julday(1600,1,1,0,swe.JUL_CAL):
    jd+=1; e=el(jd,4)
    if prev>180>=e and prev-e<5:
        y,m,d,h=swe.revjul(jd,swe.JUL_CAL); print(y,m,d,round(swe.pheno_ut(jd,4,F)[4],2),round(swe.calc_ut(jd,4,F)[0][0],1))
    prev=e
geo=(9.93,56.03,0)
import math
for d in (1,11,21):
    j0=swe.julday(1578,9,d,12-geo[0]/15,swe.JUL_CAL)
    def ev(p,c): return swe.rise_trans(j0,p,c|swe.BIT_DISC_CENTER,geo,1013,10,F)[1][0]
    ss=ev(0,swe.CALC_SET); r=[]
    for n,p in(('Venus',3),('Mars',4),('Jupiter',5),('Saturn',6)):
        eq=swe.calc_ut(ss,p,F|swe.FLG_EQUATORIAL)[0]
        r.append((n,'mag',round(swe.pheno_ut(ss,p,F)[4],1),'dec',round(eq[1],1),'rises %+.1f h, sets %+.1f h from sunset'%((ev(p,swe.CALC_RISE)-ss)*24,(ev(p,swe.CALC_SET)-ss)*24)))
    print('Sept',d); [print('  ',x) for x in r]
