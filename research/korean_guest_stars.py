"""Korean guest stars said to trespass against the Moon or Venus: were they planets? Uses the horizon of the Korean capital and all dark hours of the recorded day (0-24 h local) plus the dawn after it.
Fit: planet (mag < 1.5) within R deg of the place, both above the horizon, Sun below -6 deg. Chance: same test on trial days (Moon: 600 months with the same age of the Moon; 868: every January in +-60 years)."""
import swisseph as s, math, bisect
F=s.FLG_MOSEPH; P=dict(Mercury=2,Venus=3,Mars=4,Jupiter=5,Saturn=6); G=(126.6,37.8,0)
def sep(a,b):
    a1,b1,a2,b2=map(math.radians,(a[0],a[1],b[0],b[1])); return math.degrees(math.acos(max(-1,min(1,math.sin(b1)*math.sin(b2)+math.cos(b1)*math.cos(b2)*math.cos(a1-a2)))))
alt=lambda j,p:s.azalt(j,s.ECL2HOR,G,0,0,(p[0],p[1],1))[1]
def topo(j,b):
    s.set_topo(*G); return s.calc_ut(j,b,F|s.FLG_TOPOCTR)[0]
def best(j0,p,span=1.25,step=1/24):
    o=(99,"",0,0); j=j0-8.44/24; e=j+span
    while j<e:
        su=s.calc_ut(j,0,F)[0]
        if alt(j,su)<-6:
            c=p if isinstance(p,tuple) else topo(j,1 if p=="moon" else 3)
            if alt(j,c)>0:
                for n,b in P.items():
                    if p=="venus" and n=="Venus": continue
                    x=s.calc_ut(j,b,F)[0]; d=sep(x,c)
                    if d<o[0] and alt(j,x)>0:
                        m=s.pheno_ut(j,b,F)[4]
                        if m<1.5: o=(d,n,m,(j-j0)*24+8.44)
        j+=step
    return o
jd=lambda y,m,d:s.julday(y,m,d,0,s.JUL_CAL)
C=[("868 Jan (month)","venus",jd(867,12,30)),("1163 Aug 10","moon",jd(1163,8,10)),("1356 May 3","moon",jd(1356,5,3)),("1399 Jan 5","moon",jd(1399,1,5))]
res=[]
for nm,p,j in C:
    if p=="venus":
        b=best(j,p,30,.25); tr=[best(j+round(365.2422*k),p,30,.25)[0] for k in range(-60,61) if k]
    else:
        b=best(j,p); tr=[best(round(j+k*29.530588-.5)+.5,p)[0] for k in range(-300,301) if k]
    res.append((b,tr)); print(f"{nm:16s} {b[1]} {b[0]:.1f} deg, mag {b[2]:.1f}, {b[3]:.0f} h | chance", " ".join(f"<{r}: {sum(t<r for t in tr)/len(tr):.3f}" for r in (1.5,3,5)),flush=True)
for r in (1.5,3,5):
    pr=[sum(t<r for t in tr)/len(tr) for _,tr in res]; n=sum(b[0]<r for b,_ in res); d=[1.0]
    for c in pr: d=[(d[i] if i<len(d) else 0)*(1-c)+(d[i-1] if i else 0)*c for i in range(len(d)+1)]
    print("R",r,"fits",n,"of 4, expected %.2f, P=%.4f"%(sum(pr),sum(d[n:])))
# Jupiter due south of Dongbi in 1073: share of 1000-1200 opposition-season Septembers with a planet brighter than 0 in the lodge's 9 deg of longitude +-4
q=(( 0),)
lon=lambda j,b:s.calc_ut(j,b,F)[0][0]
j=jd(1073,9,10); a=lon(j,5); h=0;N=0
for k in range(-100,101):
    if not k: continue
    t=j+round(365.2422*k); N+=1
    h+=any(abs((lon(t,b)-a+180)%360-180)<8.5 and s.pheno_ut(t,b,F)[4]<0 for b in P.values())
print("1073: Jupiter lon %.1f; planet brighter than 0 within 8.5 deg of longitude on 10 Sept in other years: %.3f"%(a,h/N))
