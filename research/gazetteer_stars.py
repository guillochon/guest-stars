"""Which planet explains the short star reports in Chinese gazetteers of 1514-1625?

The Gujin tushu jicheng (1726) quotes provincial gazetteers that the dynastic histories leave out. This script checks
the few that name a star but no planet: stars that entered the Moon (1523, 1586, 1624), a large star with small stars
round it (1595), and stars seen by day (1514, 1593, 1606, 1625). Needs pyswisseph (built-in Moshier ephemeris is enough).
"""
import swisseph as swe, math
G="甲乙丙丁戊己庚辛壬癸";Z="子丑寅卯辰巳午未申酉戌亥"
cyc=lambda j:int(j+0.5+8/24.+49)%60
def nm(j): c=cyc(j); return G[c%10]+Z[c%12]
P={"Mer":2,"Ven":3,"Mar":4,"Jup":5,"Sat":6}
def eq(j,p,lon,lat):
    swe.set_topo(lon,lat,0); return swe.calc_ut(j,p,swe.FLG_SWIEPH|swe.FLG_EQUATORIAL|swe.FLG_TOPOCTR|swe.FLG_SPEED)[0]
def sep(a,b):
    r=math.radians; a1,d1,a2,d2=map(r,(a[0],a[1],b[0],b[1])); return math.degrees(math.acos(max(-1,min(1,math.sin(d1)*math.sin(d2)+math.cos(d1)*math.cos(d2)*math.cos(a1-a2)))))
def alt(j,e,lon,lat):
    ha=math.radians(swe.sidtime(j)*15+lon-e[0]); la,de=math.radians(lat),math.radians(e[1]); return math.degrees(math.asin(math.sin(la)*math.sin(de)+math.cos(la)*math.cos(de)*math.cos(ha)))
S={"Aldebaran":(69.79,-5.47),"Regulus":(149.83,0.46),"Spica":(203.84,-2.05),"Antares":(249.76,-4.57),"Pollux":(113.22,6.68),"Zubenelgenubi":(225.08,0.33),"Dschubba":(242.57,-1.99),"Acrab":(243.19,1.01),"Nunki":(282.39,-3.45),"Elnath":(82.58,5.39),"Alcyone":(60.0,4.05),"Asellus Australis":(128.72,0.08)}
ST=[k for k in S if k!="Asellus Australis"]
def star(j,n):
    l,b=S[n]; l-=(2451545-j)/365.25*0.01397; e=swe.calc_ut(j,swe.ECL_NUT)[0][0]; return swe.cotrans((l,b,1),-e)
def scan(lab,a,b,lon,lat,lim=0.6,cal=None):
    cal=cal or (swe.JUL_CAL if a<(1582,10,15) else swe.GREG_CAL)
    j=swe.julday(*a,0,cal); e=swe.julday(*b,0,cal); best={}
    while j<e:
        m=eq(j,1,lon,lat)
        if alt(j,m,lon,lat)>3 and alt(j,eq(j,0,lon,lat),lon,lat)<-3:
            for n,t in [(n,eq(j,p,lon,lat)) for n,p in P.items()]+[(n,star(j,n)) for n in ST]:
                s=sep(m,t)
                if s<lim:
                    k=(n,int(j)); 
                    if k not in best or s<best[k][0]: best[k]=(s,j)
        j+=1/96.
    for (n,_),(s,j) in best.items():
        r=swe.revjul(j+lon/360,cal); print(lab,n,"%.2f"%s,r[:3],"local %.1fh"%r[3],nm(j),"moon alt %.0f"%alt(j,eq(j,1,lon,lat),lon,lat))
if __name__=="__main__":
    scan("1523 7/5 Fujian",(1523,8,12),(1523,8,18),119.3,26.1,1.5)
    scan("1586 8th m Guangdong",(1586,9,12),(1586,10,13),113.3,23.1)
    scan("1624 6th m Jiangxi",(1624,7,14),(1624,8,14),115.9,28.7)
    # planets near Pleiades/Praesepe 1595
    j=swe.julday(1595,2,9,18,swe.GREG_CAL)
    for i in range(0,356,1):
        k=j+i; pl=star(k,"Alcyone"); pr=star(k,"Asellus Australis")
        for n,pn in P.items():
            t=swe.calc_ut(k,pn,swe.FLG_EQUATORIAL)[0]; el=swe.pheno_ut(k,pn)[2]
            for c,s in (("Pleiades",pl),("Praesepe",pr)):
                if sep(t,s)<4.5 and el>15: print("1595",swe.revjul(k,swe.GREG_CAL)[:3],n,c,"%.1f"%sep(t,s),"elong %.0f"%el)
    print("Venus on the days of stars seen by day")
    for d in ((1514,4,25),(1514,5,22),(1593,11,25),(1594,2,1),(1606,6,10),(1606,6,25),(1625,6,1),(1625,6,25),(1625,8,1)):
        j=swe.julday(*d,4,swe.JUL_CAL if d<(1582,10,15) else swe.GREG_CAL); q=swe.pheno_ut(j,3)
        print(d,"mag %.1f"%q[4],"elongation %.0f"%q[2])
