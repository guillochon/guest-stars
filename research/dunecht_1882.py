# Copeland & Lohse 1882 (Copernicus 2, 113-119): their magnitudes of stars near Nova Cygni 1876 (Q Cyg) against Gaia DR3 V.
import urllib.request,urllib.parse,math,statistics as st
# no, mag, d-alpha (s), d-delta ("), as printed for 1878.0 from the nova
T='''47 11.9 -3.11 -70.2|48 12.7 -2.08 -444.9|54 12.0 .49 -67.8|60 11.0 4.67 19.1|87 12.9 17.32 -7.2|41 13.4 -8.98 43.1|53 13.4 .05 292.4|57 13.4 1.04 184.5|46 13.0 -5.16 -280.2|55 13.0 .65 -287.8|61 12.7 5.06 -288.5|64 12.6 6.08 231.8|74 12.0 11.03 -324.2|73 13.4 11.02 2.0|70 13.8 7.70 -97|86 13.5 17.19 -62.9|68 14.0 6.82 35.1|51 14.3 -.15 63.7|45 14.4 -6.87 76.3|49 14.7 -1.66 -99.3|34 11.6 -11.56 -370.5|35 13.6 -11.39 -197.9|33 13.8 -12.96 -209.7|90 12.0 20.41 -177.6|91 13.0 20.70 -240.3|99 11.4 28.29 -4.9|104 11.4 29.87 -19.5|105 11.3 30.29 188.9|107 11.2 31.35 190.7|101 11.4 29.17 271.4|103 12.6 29.84 -264.8|110 9.4 35.07 77.1|95 9.0 24.87 -75.5|98 13.5 27.77 -49|18 12.6 -25.31 -233.8|17 12.2 -27.73 -243.5|21 11.8 -19.13 -155.3|19 12.2 -20.80 -216.3|12 11.8 -31.27 -8.9|2 12.2 -39.83 61.1|3 9.8 -39.25 -176.1|50 15 -1.23 13.0|62 15 5.14 75.7|42 15 -8.77 55|37 15 -10.38 19.4'''
T=[[float(y) for y in x.split()] for x in T.split('|')]
RA,DE=325.43306,42.84143 # Q Cyg, ICRS
def tap(src,out,r,extra=()):
    q=[('-source',src),('-c','%.5f %+.5f'%(RA,DE)),('-c.r',str(r)),('-c.u','arcmin'),('-out.max','20000')]+[('-out',o) for o in out]+list(extra)
    t=urllib.request.urlopen(urllib.request.Request('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode(q),headers={'User-Agent':'research-script/1.0'}),timeout=60).read().decode()
    R=[]
    for l in t.splitlines():
        f=l.split('\t')
        if len(f)==len(out):
            try: R.append([float(x) if x.strip() else float('nan') for x in f])
            except ValueError: pass
    return R
G=tap('I/355/gaiadr3',['RA_ICRS','DE_ICRS','pmRA','pmDE','Gmag','BP-RP'],10,[('Gmag','<18.5')])
S=[]
for ra,de,pa,pd,g,c in G:
    if c!=c: continue
    pa=0 if pa!=pa else pa; pd=0 if pd!=pd else pd
    x=(ra-RA)*math.cos(math.radians(DE))*3600-pa*.138; y=(de-DE)*3600-pd*.138
    S.append((x,y,g-(-.02704+.01424*c-.2156*c*c+.01426*c**3)))
# precession turns the axes between 1878 and 2000 by dtheta = n*sin(ra)/cos(de)*122 yr
th=math.radians(20.04/3600*122*math.sin(math.radians(RA))/math.cos(math.radians(DE)))
D={}; best=None
for sg in (1,-1):
    res=[];M={}
    for n,m,da,dd in T:
        X=da*15*math.cos(math.radians(42.286)); Y=dd; a=sg*th
        X,Y=X*math.cos(a)-Y*math.sin(a),X*math.sin(a)+Y*math.cos(a)
        c=sorted((math.hypot(s[0]-X,s[1]-Y),s[2]) for s in S)
        near=[k for k in c if k[0]<5]
        if near: b=min(near,key=lambda k:k[1]); res.append(b[0]); M[int(n)]=(m,round(b[1],2),round(b[0],1))
    if best is None or (len(res),-st.median(res))>best[0]: best=((len(res),-st.median(res)),M)
D=best[1]; print(best[0])
for n in sorted(D): print(n,*D[n])
for lo,hi in ((9,10),(11,11.7),(11.7,12.35),(12.5,13.1),(13.2,13.9),(13.95,14.8)):
    v=[D[n][1]-D[n][0] for n in D if lo<=D[n][0]<=hi]
    if v: print('printed %.1f-%.1f: V - printed: median %+.2f, sd %.2f, n %d'%(lo,hi,st.median(v),st.pstdev(v),len(v)))
B=tap('I/259/tyc2',['RAmdeg','DEmdeg','VTmag','BTmag'],50,[("VTmag","<9.5")])
from astropy.coordinates import SkyCoord; import astropy.units as u
for n,h in {'a BD+41 4243':None,'b BD+41 4237':None,'c BD+42 4188':None}.items():
    b=n.split('BD')[1].split(); q=[('-source','I/122/bd'),('DM','%s'%b[1]),('Sign',b[0][0]),('zone',b[0][1:]),('num',b[1]),('-out','_RA.icrs'),('-out','_DE.icrs'),('-out','mag')]
    q=[x for x in q if x[0]!='DM']
    t=urllib.request.urlopen(urllib.request.Request('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode(q),headers={'User-Agent':'research-script/1.0'}),timeout=60).read().decode()
    l=[x for x in t.splitlines() if x[:1].isdigit()]; 
    for x in l:
        f=x.split('\t')
        try: c=SkyCoord(f[0],f[1],unit=(u.hourangle,u.deg),frame='icrs')
        except Exception: continue
        k=min([z for z in B if all(q==q for q in z)],key=lambda s:math.hypot((s[0]-c.ra.deg)*math.cos(math.radians(DE)),s[1]-c.dec.deg)); 
        print(n,'BD',f[2],'Tycho V %.2f B-V %.2f'%(k[2]-.09*(k[3]-k[2]),.85*(k[3]-k[2])),'sep "%.0f'%(3600*math.hypot((k[0]-c.ra.deg)*math.cos(math.radians(DE)),k[1]-c.dec.deg)))
