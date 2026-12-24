"""Scheiner's star E beside Jupiter, 30 March - 8 April 1612: is it the ordinary star HD 83225?

Drawings: Accuratior disquisitio (1612), as printed in Galileo, Opere 5 (1895), p. 55. Offsets of E from Jupiter were read off an
enlargement (pixels) along the line of the moons (he calls it parallel to the ecliptic) and across it. North is up, west to the right.
Run with swisseph; needs research/ephemeris.py.
"""
import math, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import swisseph as swe
from ephemeris import FLAGS, jd
LON=11.4   # Ingolstadt
# day, hour, Jupiter (x,y), E (x,y), two points of the line B, C
D=[(3,30,21,(503,178),(632,224),(362,226),(645,132)),(3,31,22,(834,178),(957,242),(696,226),(976,132)),
   (4,1,21,(168,504),(279,592),(30,552),(308,459)),(4,3,20,(502,504),(597,604),(362,552),(645,459)),
   (4,5,21,(832,503),(902,598),(692,553),(975,456)),(4,6,21,(175,834),(231,939),(45,881),(316,786)),
   (4,7,20,(507,832),(546,953),(368,881),(649,788)),(4,8,20.5,(834,829),(875,949),(697,879),(977,781))]
STARS={"HD 83225 (8.0)":(144.32192-103.6/3.6e6*-388/math.cos(math.radians(15.25)),15.25257),"TYC, 8.7":(144.41167,15.45850),"TYC, 9.5":(144.47325,15.21912),"TYC, 9.8":(144.33825,15.34537)}
def ecl(ra,de):
    l=swe.cotrans((ra,de,1),23.4392911); return l[0],l[1]
if __name__=="__main__":
    fit={k:[] for k in STARS}; rows=[]
    for m,d,h,A,E,B,C in D:
        J=jd(1612,m,d,h,LON); p=swe.calc_ut(J,5,FLAGS|swe.FLG_J2000|swe.FLG_NONUT)[0]
        s=swe.calc_ut(J,1,FLAGS|swe.FLG_J2000|swe.FLG_NONUT)[0]; ph=swe.pheno_ut(J,1,FLAGS)[1]
        a=math.atan2(-(C[1]-B[1]),C[0]-B[0]); x,y=E[0]-A[0],-(E[1]-A[1])
        w,n=x*math.cos(a)+y*math.sin(a),-x*math.sin(a)+y*math.cos(a)      # west, north, in pixels
        rows.append((m,d,w,n,p,ph,s))
        for k,(ra,de) in STARS.items():
            l,b=ecl(ra,de); fit[k].append(((p[0]-l)*60*math.cos(math.radians(b)),(b-p[1])*60,w,n))
    for k,f in fit.items():
        c=sum(X*w+Y*n for X,Y,w,n in f)/sum(w*w+n*n for *_,w,n in f)
        rms=math.sqrt(sum((X-c*w)**2+(Y-c*n)**2 for X,Y,w,n in f)/len(f))
        print(f"\n{k}: scale {c:.4f} arcmin per pixel (circle radius {149*c:.1f}'), rms misfit {rms:.1f}'")
        for (m,d,*_ ,ph,s),(X,Y,w,n) in zip(rows,f): print(f"  {m}/{d}: computed {X:5.1f} W {Y:5.1f} N   drawn {c*w:5.1f} W {c*n:5.1f} N   Moon {100*ph:3.0f}% lit")
    for m,d,h in ((3,29,21),(3,30,21),(4,5,21),(4,8,20.5),(4,9,21),(4,10,21),(4,12,21),(4,14,21),(4,20,21)):
        J=jd(1612,m,d,h,LON); p=swe.calc_ut(J,5,FLAGS|swe.FLG_J2000|swe.FLG_NONUT)[0]; s=swe.calc_ut(J,1,FLAGS|swe.FLG_J2000|swe.FLG_NONUT)[0]; ph=swe.pheno_ut(J,1,FLAGS)[1]
        l,b=ecl(*STARS["HD 83225 (8.0)"]); H=math.degrees(math.acos(math.sin(math.radians(p[1]))*math.sin(math.radians(s[1]))+math.cos(math.radians(p[1]))*math.cos(math.radians(s[1]))*math.cos(math.radians(p[0]-s[0]))))
        print(f"{m}/{d}: star {math.hypot((p[0]-l)*60,(b-p[1])*60):4.1f}' from Jupiter; Moon {100*ph:3.0f}% lit, {H:.0f} deg from Jupiter")
