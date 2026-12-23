"""How far each planet stood from the Moon, seen from Gaegyeong, around two guest stars said to trespass on it (1163, 1356). Needs pyswisseph."""
import swisseph as swe,math
swe.set_topo(126.55,37.97,0)
def sep(a,b):
    l1,b1,l2,b2=map(math.radians,(a[0],a[1],b[0],b[1])); return math.degrees(math.acos(min(1,math.sin(b1)*math.sin(b2)+math.cos(b1)*math.cos(b2)*math.cos(l1-l2))))
for d in ((1163,8,10),(1356,5,3)):
    for k in range(-1,3):
        for h in (12,16,20):
            j=swe.julday(d[0],d[1],d[2]+k,h,0); m=swe.calc_ut(j,1,swe.FLG_TOPOCTR)[0]
            print(d,k,h,"Moon %.0f %.1f"%m[:2],{n:round(sep(m,swe.calc_ut(j,p)[0]),1) for n,p in dict(Sun=0,Me=2,V=3,Ma=4,J=5,S=6).items()})
