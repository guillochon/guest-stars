"""Where was Venus on 2 July 1604, when Korea saw it "like a half moon" beside Xuanyuan (Leo)? Needs pyswisseph."""
import swisseph as swe
G="甲乙丙丁戊己庚辛壬癸";Z="子丑寅卯辰巳午未申酉戌亥"
for d in range(1,5):
    j=swe.julday(1604,7,d,12,swe.GREG_CAL); c=int(j+0.5+8/24.+49)%60
    o={n:swe.calc_ut(j,p)[0][:2] for n,p in dict(Sun=0,Ven=3,Mar=4,Jup=5,Sat=6,Mer=2,Moon=1).items()}; q=swe.pheno_ut(j,3)
    print(d,G[c%10]+Z[c%12],"Regulus %.1f"%(149.83-396*0.01397),{n:(round(v[0],1),round(v[1],1)) for n,v in o.items()},"Venus lit %.2f mag %.1f elong %.0f diam %.0f\""%(q[1],q[4],q[2],q[3]*3600))
