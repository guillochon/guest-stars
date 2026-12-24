"""Which stars did Jean Richer measure in the Ship from Cayenne in January 1673, and is his "nova" one of them?

Heights and clock times: Richer 1679, pp. 30-33 (heights) and 63-66 (transits). Star places: VizieR V/50 (Bright Star
Catalogue) with proper motion, precessed to 1673.06 with swisseph (nutation and aberration included). Run: python richer_1673.py
"""
import math, os, sys, csv, urllib.request
import swisseph as swe
J=swe.julday(1673,1,24,12+3.5)
HERE=os.path.dirname(os.path.abspath(__file__))
F=os.path.join(HERE,"bsc.tsv")
if not os.path.exists(F):
    u="https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=V/50/catalog&-out=HR,Name,RAJ2000,DEJ2000,pmRA,pmDE,Vmag&-out.max=9999"
    open(F,"wb").write(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-script/1.0"}),timeout=60).read())
R,D=math.radians,math.degrees
def apparent(ra,de,pmr,pmd):
    T=1673.06-2000
    ra+=pmr*T/3600/math.cos(R(de)); de+=pmd*T/3600
    t=T/100; s=math.pi/648000
    z0,z=(2306.2181*t+.30188*t*t)*s,(2306.2181*t+1.09468*t*t)*s; th=(2004.3109*t-.42665*t*t)*s
    a,d=R(ra)+z0,R(de)
    x=math.cos(th)*math.cos(d)*math.cos(a)-math.sin(th)*math.sin(d); y=math.cos(d)*math.sin(a); w=math.sin(th)*math.cos(d)*math.cos(a)+math.cos(th)*math.sin(d)
    return (D(math.atan2(y,x)+z))%360, D(math.asin(w))
stars=[]
for l in open(F,encoding="utf8"):
    f=l.rstrip("\n").split("\t")
    try: hr=int(f[0]); h=[float(q) for q in f[2].split()]; g=f[3].split(); v=float(f[6])
    except (ValueError,IndexError): continue
    if v>5: continue
    ra=15*(h[0]+h[1]/60+h[2]/3600); de=(-1 if g[0][0]=="-" else 1)*(abs(float(g[0]))+float(g[1])/60+float(g[2])/3600)
    stars.append((hr,f[1].strip(),v,*apparent(ra,de,float(f[4]),float(f[5]))))
C=[s for s in stars if s[0]==2326][0]            # Canopus
def refr(h): return 1/math.tan(R(h+7.31/(h+4.4)))/60
def dms(a,b,c): return a+b/60+c/3600
# zero of heights from Canopus itself: 32 34 10 on 21 and 24 January
hC=dms(32,34,10); zero=(hC-refr(hC))-C[4]        # = height of the south pole of the scale: height - declination
print("colatitude from Canopus %.3f (Cayenne, latitude 4.93: 85.07)"%zero)
def dec(h): return h-refr(h)-zero
def ra(clock,canopus): return (C[3]+15*1.0027379*(clock-canopus))%360
C12,C21,C24,C22=dms(10,26,22),dms(9,46,24),dms(9,41,39),dms(9,44,14)
OBS=[("poop, 3rd mag, 12 Jan",(34,52,0),dms(10,51,19),C12),
 ("poop, 2nd mag, 22 Jan",(34,52,0),dms(10,10,22),C22),
 ("lead of the line, 4th mag, 21 Jan",(33,53,20),dms(9,8,56),C21),
 ("lead of the line, 4th mag, 24 Jan",(33,53,20),dms(9,4,34),C24),
 ("tail of Dorado, 3rd mag, 24 Jan",(27,10,30),dms(8,24,50),C24),
 ("back of Dorado, 4th mag, 24 Jan",(22,25,0),dms(8,55,44),C24),
 ("** below the nebula, 3rd mag, 24 Jan ('nova')",(42,9,30),dms(11,13,18),C24),
 ("same constellation, 2nd mag, 24 Jan",(45,59,20),dms(11,16,56),C24),
 ("same constellation, 2nd mag, 24 Jan",(26,39,0),dms(11,41,5),C24),
 ("height only: 2nd mag, 21 & 24 Jan",(38,42,0),None,None),
 ("height only: 3rd mag, 21 & 24 Jan",(32,59,30),None,None)]
if __name__=="__main__":
    for name,h,t,c in OBS:
        d=dec(dms(*h)); print("\n%s: height %s -> dec %.3f"%(name,h,d),end="")
        if t: a=ra(t,c); print(", RA %.3f = %dh%04.1fm"%(a,a//15,a%15*4))
        else: print()
        both=[];one=[];tim=[]
        for hr,n,v,r,e in stars:
            dd=(e-d)*60; 
            if t:
                dr=((r-a+180)%360-180)*4        # minutes of time
                if abs(dd)<30 and abs(dr)<4: both.append((v,n,hr,"dRA %+.2f min, dDec %+.1f'"%(dr,dd)))
                if abs(dr)<0.6 and v<4 and e<-20: tim.append((v,n,hr,"dRA %+.2f min, dec %.2f, height would be %.3f"%(dr,e,e+zero)))
            if abs(dd)<4 and v<4.2 and 60<r<165: one.append((v,n,hr,"RA %.1fh dDec %+.1f'"%(r/15,dd)))
        print("  height and time:",sorted(both)); print("  height alone (<4', V<4.2, RA 4-11h):",sorted(one)); 
        if t: print("  time alone (<0.6 min, V<4, south of -20):",sorted(tim))
