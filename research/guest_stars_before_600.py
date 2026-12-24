"""Sun, Moon, planets and the named places on the dates of the undecided records before 600, and Halley's comet on 31 January 66.
Ecliptic of date, Moshier ephemeris in pyswisseph. Years are astronomical (0 = 1 BC). Heights at Luoyang (112.4 E, 34.7 N), without refraction.
Run: python geometry.py   (seconds)"""
import math, swisseph as swe
F=swe.FLG_MOSEPH; EQ=F|swe.FLG_EQUATORIAL; LON,LAT=112.4,34.7
B={'Sun':0,'Moon':1,'Merc':2,'Ven':3,'Mars':4,'Jup':5,'Sat':6}
def jd(y,m,d,h=0.): return swe.julday(y,m,d,h,swe.JUL_CAL)
def ecl(ra,dec,J):
    "J2000 place (degrees) to ecliptic of date"
    T=(J-2451545)/36525; r,d=math.radians(ra),math.radians(dec); e=math.radians(23.4392911)
    l=math.atan2(math.sin(r)*math.cos(e)+math.tan(d)*math.sin(e),math.cos(r)); b=math.asin(math.sin(d)*math.cos(e)-math.cos(d)*math.sin(e)*math.sin(r))
    # general precession in longitude, and the slow turn of the ecliptic (Meeus 21.5-21.7)
    eta=(47.0029*T-.03302*T*T)/3600; PI=174.876384+(-869.8089*T+.03536*T*T)/3600; p=(5029.0966*T+1.11113*T*T)/3600
    eta,PI=math.radians(eta),math.radians(PI)
    A=math.cos(eta)*math.cos(b)*math.sin(PI-l)-math.sin(eta)*math.sin(b); Bb=math.cos(b)*math.cos(PI-l); C=math.cos(eta)*math.sin(b)+math.sin(eta)*math.cos(b)*math.sin(PI-l)
    return (math.degrees(PI)+p-math.degrees(math.atan2(A,Bb)))%360, math.degrees(math.asin(C))
def alt(l,b,J):
    x=swe.cotrans((l,b,1),-swe.calc_ut(J,swe.ECL_NUT,0)[0][0]); H=swe.sidtime(J)*15+LON-x[0]
    s=math.sin(math.radians(LAT))*math.sin(math.radians(x[1]))+math.cos(math.radians(LAT))*math.cos(math.radians(x[1]))*math.cos(math.radians(H)); return math.degrees(math.asin(s))
def twilight(J0,l,b,dep=-10):
    "height of the place when the Sun is 10 degrees down, evening and morning, and its best height in the dark"
    J=math.floor(J0-.5)+.5-LON/360; out={}; best=-90; prev=None
    for k in range(0,289):
        t=J+.5+k/288; s=swe.calc_ut(t,0,F)[0]; a=alt(s[0],0,t)
        if prev is not None and (prev-dep)*(a-dep)<=0: out['eve' if a<prev else 'morn']=round(alt(l,b,t))
        if a<dep: best=max(best,alt(l,b,t))
        prev=a
    return out,round(best)
def sep(l1,b1,l2,b2):
    a=[math.radians(v) for v in (l1,b1,l2,b2)]; return math.degrees(math.acos(max(-1,min(1,math.sin(a[1])*math.sin(a[3])+math.cos(a[1])*math.cos(a[3])*math.cos(a[0]-a[2])))))
C=[('-532 Wunu eps Aqr',-531,(311.92,-9.50),[(-532,12,17),(-531,1,1),(-531,1,15)]),
('-204 Arcturus',-203,(213.92,19.18),[(-203,8,1),(-203,8,30),(-203,9,10)]),
('-134 Fang pi Sco',-133,(239.7,-26.1),[(-133,6,23),(-133,7,21)]),
('-77 pole',-76,(190,75),[(-76,10,17),(-76,11,15)]),
('-48 Nandou 4 chi E of tau Sgr',-47,(291.5,-27.7),[(-47,5,3),(-47,5,31)]),
('-47 E of Juanshe',-46,(65,35),[(-46,6,20),(-46,7,18)]),
('-4 Altair',-3,(297.7,8.87),[(-3,4,24)]),
('70 Xuanyuan (Regulus)',70,(152.09,11.97),[(70,12,22),(71,2,1)]),
('101 alpha Lyn',101,(140.26,34.39),[(101,12,30)]),('101 as counted from Regulus: eta Leo',101,(151.83,16.76),[(101,12,30)]),
('107 SW of Hu',107,(105,-45),[(107,9,13)]),
('125 Tianshi alpha Her',125,(258.66,14.39),[(125,12,13),(126,1,11),(126,3,24)]),
('126 Yulin',126,(345,-18),[(126,3,1),(126,6,1),(126,9,1),(126,12,1)]),
('222 eta-gamma Vir',222,(187.5,0),[(222,11,4)]),
('304 eps Tau',304,(67.15,19.18),[(304,6,19),(304,7,18)]),
('369 Ziwei W wall alpha Dra side',369,(180,70),[(369,3,24),(369,8,30)]),
('386 Nandou',386,(284,-27),[(386,4,15),(386,5,14),(386,7,12),(386,8,10)]),
('393 Wei tail',393,(258,-40),[(393,2,27),(393,3,28),(393,10,22),(393,11,19)]),
('421 Yi alpha Crt',420,(164.94,-18.3),[(420,12,21),(421,1,19)]),
('437 mu Gem',437,(95.74,22.51),[(437,2,26)]),
('483 E of Shen',483,(90,0),[(483,11,15),(483,12,14)]),
('561 Yi alpha Crt',561,(164.94,-18.3),[(561,9,26),(561,10,26)]),
('185 alpha-beta Cen',185,(215,-61.5),[(185,12,7)]),
('154 Jan 31',154,None,[(154,1,30,10),(154,1,30,22.5),(154,1,31,10),(154,1,31,22.5)]),
('299 9th month',299,None,[(299,10,11),(299,10,25),(299,11,9)]),
('393 Jan 23 noon Constantinople',393,None,[(393,1,23,10)]),]
if __name__=='__main__':
    for n,y,p,ds in C:
        print('##',n)
        for d in ds:
            J=jd(*d[:3],d[3] if len(d)>3 else 13.); P={k:swe.calc_ut(J,v,F)[0] for k,v in B.items()}
            s=' '.join(f'{k} {P[k][0]:.0f}/{P[k][1]:+.0f}' for k in P); print('  ',d,s)
            if p:
                l,b=ecl(*p,J); near=[f'{k} {sep(l,b,P[k][0],P[k][1]):.0f}deg' for k in list(B)[2:] if sep(l,b,P[k][0],P[k][1])<12]
                print(f'     place {l:.0f}/{b:+.0f} from Sun {sep(l,b,P["Sun"][0],0):.0f}; at -10deg {twilight(J,l,b)}; planets within 12: {near}')
    print('## Halley 66')
    T0,q,e,i,om,w=1745189.46014,.5851046,.9675458,163.57158,35.41600,92.63672  # Yeomans & Kiang 1981, Table 4
    k=.01720209895
    for d in [(66,1,20),(66,1,26),(66,1,31),(66,2,5),(66,2,10),(66,2,20),(66,3,1),(66,3,10)]:
        J=jd(*d,21.5); a=q/(1-e); M=k*a**-1.5*(J-T0); E=M if abs(M)<.05 else M
        E=(6*abs(M))**(1/3)*(1 if M>0 else -1) if abs(M)>1e-4 else M/(1-e)
        for _ in range(80): E-=(E-e*math.sin(E)-M)/(1-e*math.cos(E))
        x=a*(math.cos(E)-e); yv=a*math.sqrt(1-e*e)*math.sin(E); r=math.hypot(x,yv); u=math.atan2(yv,x)+math.radians(w); I,O=math.radians(i),math.radians(om)  # elements B1950
        X=[r*(math.cos(O)*math.cos(u)-math.sin(O)*math.sin(u)*math.cos(I)),r*(math.sin(O)*math.cos(u)+math.cos(O)*math.sin(u)*math.cos(I)),r*math.sin(u)*math.sin(I)]
        S=swe.calc_ut(J,0,F|swe.FLG_J2000|swe.FLG_XYZ)[0]; c=math.radians(.698)
        X=[X[0]*math.cos(c)-X[1]*math.sin(c),X[0]*math.sin(c)+X[1]*math.cos(c),X[2]]; G=[X[j]+S[j] for j in range(3)]; D=math.sqrt(sum(g*g for g in G))
        lj,bj=math.degrees(math.atan2(G[1],G[0]))%360,math.degrees(math.asin(G[2]/D)); eq=swe.cotrans((lj,bj,1),-23.4392911); l,b=ecl(eq[0],eq[1],J)
        sl=swe.calc_ut(J,0,F)[0][0]; print(d,f'r {r:.2f} delta {D:.2f} place {l:.0f}/{b:+.0f}, Sun {sl:.0f}, from Sun {sep(l,b,sl,0):.0f}',twilight(J,l,b), f'mag~{4+5*math.log10(D)+(11 if J>T0 else 14)*math.log10(r):.1f}')
