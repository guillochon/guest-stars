"""Where the stars named for the long star of January 1529 stood, and the Moon; equator precessed to 1529"""
import swisseph as s, math
def altaz(lon,lat,J,glon,glat):
    e=s.calc_ut(J,s.ECL_NUT,s.FLG_MOSEPH)[0][0]
    a=s.azalt(J,s.ECL2HOR,(glon,glat,50),0,10,(lon,lat,1)); return (a[0]+180)%360,a[1]
# ecliptic J2000 lon/lat, then precession in longitude 50.29"/yr
S={"beta And (Kui)":(30.41,25.94),"beta Ari (Lou)":(33.97,8.49),"Pleiades (Mao)":(59.99,4.05),"eps Tau (Bi)":(68.46,-2.57),"lambda Ori (Zi)":(83.71,-13.37),"delta Ori (Shen)":(82.36,-23.56)}
for place,glon,glat in (("Beijing",116.4,39.9),("Haiyan",120.9,30.5),("Seoul",127,37.5)):
  for d in (24,26):
    for h in (18.5,20,22,23):
        J=s.julday(1529,1,d,h-glon/15,s.JUL_CAL); p=(1529-2000)*50.29/3600
        m=s.calc_ut(J,1,s.FLG_MOSEPH)[0]; su=s.calc_ut(J,0,s.FLG_MOSEPH)[0]
        print(place,d,h,"Sun %.0f"%altaz(su[0],0,J,glon,glat)[1],"Moon lon %.0f alt %.0f phase-angle %.0f"%(m[0],altaz(m[0],m[1],J,glon,glat)[1],(m[0]-su[0])%360),"|"," ".join("%s az%.0f alt%.0f;"%(n.split("(")[1][:-1],*altaz(a+p,b,J,glon,glat)) for n,(a,b) in S.items()))
J=s.julday(1529,1,26,12,s.JUL_CAL); print("Sun lon",s.calc_ut(J,0,s.FLG_MOSEPH)[0][0], [ (n,round(s.calc_ut(J,b,s.FLG_MOSEPH)[0][0])) for n,b in (("Me",2),("Ve",3),("Ma",4),("Ju",5),("Sa",6))])
