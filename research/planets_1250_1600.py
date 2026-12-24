"""Planets, Moon and Sun on the dates of the undecided records 1250-1600 (Julian before 1582-10-15)."""
import swisseph as swe, math
P={"Mer":2,"Ven":3,"Mar":4,"Jup":5,"Sat":6,"Moon":1}
def altaz(j,ra,de,lon,lat):
    ha=math.radians(swe.sidtime(j)*15+lon-ra);la,d=math.radians(lat),math.radians(de)
    al=math.asin(math.sin(la)*math.sin(d)+math.cos(la)*math.cos(d)*math.cos(ha))
    az=math.degrees(math.atan2(-math.cos(d)*math.sin(ha),math.sin(d)*math.cos(la)-math.cos(d)*math.sin(la)*math.cos(ha)))%360
    return math.degrees(al),az
def eq(j,p): r=swe.calc_ut(j,p,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0]; return r[0],r[1]
def dusk(j0,lon,lat,morning,dep=8):
    j=j0+((-lon/360)+ (0.1 if morning else 0.62)); prev=None
    for i in range(300):
        a=altaz(j,*eq(j,0),lon,lat)[0]
        if prev is not None and (prev<-dep)!=(a<-dep): return j
        prev=a; j+=2/1440
def show(tag,y,m,d,lon,lat):
    j0=swe.julday(y,m,d,0,swe.JUL_CAL if (y,m,d)<(1582,10,15) else swe.GREG_CAL)
    print("##",tag,y,m,d)
    for mo in (False,True):
        j=dusk(j0,lon,lat,mo); o=[]
        for n,p in P.items():
            al,az=altaz(j,*eq(j,p),lon,lat); mg=swe.pheno_ut(j,p,swe.FLG_MOSEPH)
            o.append("%s m%.1f az%.0f alt%.0f"%(n,mg[4],az,al)+(" ill%.2f"%mg[1] if p==1 else "")) if al>-5 else None
        print("  dawn" if mo else "  dusk","; ".join(o))
K=(135.75,35);S=(127,37.6);B=(116.4,39.9);N=(118.8,32);H=(105.8,21);W=(120.7,28)
if __name__=="__main__":
    for a in [("Japan",1273,4,12,K),("Japan",1349,2,5,K),("Japan",1397,12,25,K),("Japan",1399,10,7,K),("Japan",1408,7,14,K),("Japan evil",1414,4,8,K),
      ("Japan",1421,12,27,K),("Nanhe",1430,9,3,B),("Nanhe",1430,9,9,B),("Nanhe end",1430,9,29,B),("Wei",1437,3,11,S),("Wei end",1437,3,24,S),("Japan",1438,3,16,K),("Vietnam",1460,3,7,H),
      ("Zongzheng",1461,7,30,B),("broom",1461,8,5,B),("Japan",1469,2,17,K),("Japan 3/5",1469,4,16,K),("Japan",1470,3,5,K),("Aizu",1471,5,20,(139.9,37.5)),("Japan",1476,2,21,K),("Japan",1482,7,12,K),
      ("Tianjiu",1497,9,20,N),("Rostock",1556,3,13,(12.1,54.1)),("Rostock",1556,3,12,(12.1,54.1)),("Cebu",1566,11,20,(123.9,10.3)),("Fang",1584,7,11,B),("Japan",1587,8,30,K),("Tiancang",1592,11,28,(124.6,40.2)),("Kui",1592,12,12,(124.6,40.2)),("Kui2",1593,1,18,(124.6,40.2)),("Wenzhou",1526,8,31,W)]:
        show(a[0],*a[1:4],*a[4])
