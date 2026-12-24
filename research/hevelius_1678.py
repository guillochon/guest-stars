"""Which stars did the Moon cover as seen from Danzig on the evening of 28 March 1678 (Hevelius's star in Orion)?
Needs the Hipparcos stars near chi Orionis (hipparcos_chi_orionis.tsv) and swisseph."""
import math, os, sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import swisseph as swe
from ephemeris import FLAGS, jd
swe.set_topo(18.65,54.35,10); F=FLAGS|swe.FLG_TOPOCTR|swe.FLG_EQUATORIAL|swe.FLG_J2000|swe.FLG_NONUT
S=[]
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"hipparcos_chi_orionis.tsv")):
    f=l.split("\t")
    try: v=[float(x) for x in f[1:6]]
    except ValueError: continue
    T=1678.24-1991.25; S.append((v[2],f[0].strip(),v[0]+v[3]*T/3.6e6/math.cos(math.radians(v[1])),v[1]+v[4]*T/3.6e6))
S.append((6,"V529 Ori place",89.6,20.25))
def sep(a,b,c,d): 
    a,b,c,d=map(math.radians,(a,b,c,d)); return math.degrees(math.acos(min(1,math.sin(b)*math.sin(d)+math.cos(b)*math.cos(d)*math.cos(a-c))))
for day in (27,28,29):
  print("March",day)
  for v,n,r,d in sorted(S):
    t=[(sep(r,d,*(m:=swe.calc_ut(jd(1678,3,day,17+k/60,18.65),1,F)[0])[:2]),17+k/60,math.degrees(math.asin(1737.4/(m[2]*149597870.7)))) for k in range(0,540,2)]
    inside=[x[1] for x in t if x[0]<x[2]]; b=min(t)
    if inside: print(f"  V {v:.2f} HIP {n}: covered {inside[0]:.2f}h to {inside[-1]:.2f}h local; nearest {b[0]*60:.1f}' of {b[2]*60:.1f}'")
    elif b[0]<b[2]*1.35 and b[1]<25: print(f"  V {v:.2f} HIP {n}: missed, {b[0]*60:.1f}' from the center at {b[1]:.2f}h (radius {b[2]*60:.1f}')")

# His clock, from the heights of Procyon (9h17m, 9h19m) and Regulus (11h21m40s, 11h25m) that he printed on p. 814
# apparent places of date via precession of J2000 vector through swe fixed: use ecliptic shift
def ofdate(ra,de,J):
    l,b,_=swe.cotrans((ra,de,1),23.4392911); T=(J-2451545)/36525
    l+=(5029.0966*T+1.11113*T*T)/3600; e=23.4392911-.0130042*T
    b+=0.0131*T*math.sin(math.radians(l+5))*-1*0   # tiny
    return swe.cotrans((l,b,1),-e)[:2]
def alt(ra,de,J):
    lst=(swe.sidtime(J)*15+18.65)%360; h=math.radians(lst-ra); p=math.radians(54.35); d=math.radians(de)
    return math.degrees(math.asin(math.sin(p)*math.sin(d)+math.cos(p)*math.cos(d)*math.cos(h)))
def refr(h): return 1/math.tan(math.radians(h+7.31/(h+4.4)))/60
def when(ra,de,A):
    best=min((abs(alt(*ofdate(ra,de,jd(1678,3,28,20+k/600,18.65)),jd(1678,3,28,20+k/600,18.65))+refr(A)-A),20+k/600) for k in range(0,2800))
    return best
pro=(114.8255+0.7146*322/3600/math.cos(math.radians(5.2)),5.225+1.0368*322/3600)
reg=(152.0930+0.2487*322/3600,11.9672-.0056*322/3600)
for n,s,A,c in (("Procyon",pro,33.3,9+17/60),("Procyon",pro,33+4/60,9+19/60),("Regulus",reg,42+34/60,11+21/60+40/3600),("Regulus",reg,42+17/60,11+25/60)):
    m,t=when(*s,A); print(n,"altitude %.2f clock %.3f -> local mean time %.3f, clock error %+.1f min"%(A,c+12,t,(c+12-t)*60),"residual",round(m,3))

D={s[1]:s for s in S}
for what,c in (("second star covered",21+16/60),("second star seen again, '9 or 10 minutes' from the limb",22+29/60)):
    m=swe.calc_ut(jd(1678,3,28,c+7.6/60,18.65),1,F)[0]; r=math.degrees(math.asin(1737.4/(m[2]*149597870.7))); s=D["27965"]
    print(what,"clock %.2f: 57 Orionis %.1f' from the limb (minus = behind the Moon)"%(c-12,60*(sep(s[2],s[3],*m[:2])-r)))
