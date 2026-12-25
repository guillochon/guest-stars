"""Modern magnitudes for the stars that Burnham (MNRAS 52, 433) measured round Nova Aurigae 1892 and Newall (52, 509) compared it with."""
import urllib.request,urllib.parse,math
RA,DE=82.99654,30.44569   # T Aurigae, J2000 (Gaia DR3)
B=dict(B=(83.5,33.2,14.8),C=(152.8,49.05,15.2),D=(170.4,66.35,15),E=(323.6,74.32,11.7),F=(32.4,85.05,10.4),G=(138.4,97.69,11.5),H=(49.9,118.44,11.8),I=(161.1,154.51,11.8),J=(21.9,159.45,12.7),K=(231.6,170.63,13),L=(126.8,171.65,10.6),M=(18.6,183.75,13.2),N=(115.8,212.79,10.7))
q=[('-source','I/355/gaiadr3'),('-c','%.5f %+.5f'%(RA,DE)),('-c.rm','5'),('-out.max','2000'),('Gmag','<18.5')]+[('-out',c) for c in('RA_ICRS','DE_ICRS','pmRA','pmDE','Gmag','BP-RP')]
t=urllib.request.urlopen(urllib.request.Request('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode(q),headers={'User-Agent':'research-script/1.0'}),timeout=60).read().decode()
S=[]
for l in [x for x in t.splitlines() if x and x[0]!='#'][3:]:
    f=[x.strip() for x in l.split('\t')]
    try: r,d,pr,pd,g=map(float,(f[0],f[1],f[2] or 0,f[3] or 0,f[4]))
    except ValueError: continue
    c=float(f[5]) if f[5] else None; dt=1892.13-2016
    x=(r-RA)*math.cos(math.radians(DE))*3600+pr*dt/1000; y=(d-DE)*3600+pd*dt/1000
    V=g+.0270-(-0.01424*0) if c is None else g-(-0.02704+0.01424*c-0.2156*c*c+0.01426*c**3)
    S.append((x,y,g,c,V))
print(len(S),'Gaia stars; nearest to the nova place:',min((math.hypot(s[0],s[1]),s[2]) for s in S))
for n,(pa,ds,m) in B.items():
    X=ds*math.sin(math.radians(pa+.69)); Y=ds*math.cos(math.radians(pa+.69))   # 1892 pole to J2000
    k=sorted((math.hypot(s[0]-X,s[1]-Y),round(s[4],2),round(s[2],2),s[3]) for s in S)[:2]
    print(n,'Burnham',m,'| sep, V, G, BP-RP',[(round(a,1),*b) for a,*b in k])
def V(n):
    pa,ds,m=B[n]; X=ds*math.sin(math.radians(pa+.69)); Y=ds*math.cos(math.radians(pa+.69))
    return min((math.hypot(s[0]-X,s[1]-Y),s[4]) for s in S)[1]
print('\nLick grades, j = Burnham I, k = Burnham B: V %.2f and %.2f, printed 11.8 and 14.8'%(V('I'),V('B')))
for d,g in (('Apr 4',(10,9,8)),('Apr 7',(2,1,5)),('Apr 12',(1,-1,-1)),('Apr 18',(-1,-3.5,-3)),('Apr 22',(-6,)),('Apr 24',(-7,)),('Apr 26',(-9,))):
    v=[V('B')+x*(V('I')-V('B'))/10 for x in g]; print(d,'mean %.2f'%(sum(v)/len(v)),'range %.2f-%.2f'%(min(v),max(v)))
v=[V('L')+x*(V('F')-V('L'))/10 for x in (9,9,8)]; print('Aug 17 (local; h=F, i=L) mean %.2f'%(sum(v)/3))
