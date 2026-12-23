"""Dates the guest stars that the Dai Nihon yashi quotes from court diaries of 1596-1630, and lists the bright planets then.

Each date is a lunar month and day with a cyclic day name; the Moon's age must match the day of the month. For each, the
script prints the planets up at dusk (west or east) and at dawn, seen from Kyoto. Needs pyswisseph.
"""
import swisseph as swe, math
G="甲乙丙丁戊己庚辛壬癸";Z="子丑寅卯辰巳午未申酉戌亥"; LON,LAT=135.75,35.0
cyc=lambda j:int(j+0.5+9/24.+49)%60
P={"Mercury":2,"Venus":3,"Mars":4,"Jupiter":5,"Saturn":6}
def altaz(j,lon,lat):
    e=swe.calc_ut(j,swe.ECL_NUT)[0][0]; ra,de,_=swe.cotrans((lon,lat,1),-e)
    ha=math.radians(swe.sidtime(j)*15+LON-ra); la,d=math.radians(LAT),math.radians(de)
    al=math.asin(math.sin(la)*math.sin(d)+math.cos(la)*math.cos(d)*math.cos(ha))
    az=math.degrees(math.atan2(-math.cos(d)*math.sin(ha),math.sin(d)*math.cos(la)-math.cos(d)*math.sin(la)*math.cos(ha)))%360
    return math.degrees(al),az
def sky(j,al0):
    out=[]
    for n,p in P.items():
        r=swe.calc_ut(j,p)[0]; al,az=altaz(j,r[0],r[1]); q=swe.pheno_ut(j,p)
        if al>3: out.append("%s %.1f az%.0f alt%.0f"%(n,q[4],az,al))
    return "; ".join(out) or "none"
def twilight(jd,rise):
    a,b=(jd-9/24.+4/24.-0.5*0, None) if rise else (jd,None)
    j=jd+((3-9)/24. if rise else (16-9)/24.)
    prev=None
    for i in range(400):
        k=j+i/1440.*2; s=swe.calc_ut(k,0)[0]; al=altaz(k,s[0],s[1])[0]
        if prev is not None and (prev<-8)!=(al<-8): return k
        prev=al
R=[("Keicho 1.7.3",1596,7,20,"戊辰",3),("Keicho 13.5.21",1608,6,25,"丁未",21),("Genna 3.9.3",1617,9,20,"乙丑",3),("Genna 4.5.22",1618,7,1,"庚戌",22),
("Genna 4.7.3",1618,8,10,"己丑",3),("Genna 5.1.18",1619,2,15,"癸卯",18),("Genna 5.11.27",1619,12,15,"丙午",27),("Genna 6.2.13",1620,3,1,"辛酉",13),
("Genna 8.2.10",1622,3,5,"丙子",10),("Genna 8.5.27",1622,6,20,"丙辰",27),("Kan'ei 7.7.8",1630,8,1,"丙戌",8)]
if __name__=="__main__":
    for lab,y,m,d,nm,day in R:
        k=next(i for i in range(60) if G[i%10]+Z[i%12]==nm); j0=swe.julday(y,m,d,3)  # local noon
        for i in range(60):
            j=j0+i
            if cyc(j)==k:
                age=((swe.calc_ut(j,1)[0][0]-swe.calc_ut(j,0)[0][0])%360)/12.19
                if abs(age-(day-0.5))<2.2:
                    r=swe.revjul(j); j=math.floor(j+0.5)-0.5
                    print(f"{lab} {nm} = {r[0]}-{r[1]:02d}-{r[2]:02d} (moon age {age:.1f})\n   dusk: {sky(twilight(j,False),3)}\n   dawn: {sky(twilight(j,True),3)}")
    print("1601, month by month")
    for y,m,d in ((1601,8,28),(1601,9,12),(1601,9,26),(1601,10,10),(1601,10,25)):
        j=swe.julday(y,m,d,0); print(y,m,d,"\n   dusk:",sky(twilight(j,False),3),"\n   dawn:",sky(twilight(j,True),3))
    print("\nMore dates, already converted (Julian before 1582)")
    for d in ((1366,10,26),(1469,2,17),(1470,3,5),(1471,5,20),(1476,2,21),(1607,9,25),(1608,7,4),(1608,7,8),(1614,2,10),(1618,8,22),(1618,10,18),(1619,1,20),(1619,3,12)):
        j=swe.julday(*d,0,swe.GREG_CAL if d[0]>1582 else swe.JUL_CAL); e=twilight(j,False)
        print(d,"\n  dusk:",sky(e,3),"\n  dusk + 3 h:",sky(e+3/24,3),"\n  dawn:",sky(twilight(j,True),3))
