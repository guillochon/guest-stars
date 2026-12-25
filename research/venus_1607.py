"""Planets over Kronstadt (Brasov) in autumn 1607, for the bright "third comet" of late October. Needs pyswisseph (Moshier)."""
import swisseph as swe
F=swe.FLG_MOSEPH; geo=(25.6,45.65,600)
for cal,name in ((swe.GREG_CAL,'Gregorian'),(swe.JUL_CAL,'Julian')):
    for m,d in ((9,28),(10,21),(10,31),(11,11)):
        j0=swe.julday(1607,m,d,12-geo[0]/15,cal)
        ev=lambda p,c,j=j0: swe.rise_trans(j,p,c,geo,1013,10,F)[1][0]
        ss=ev(0,swe.CALC_SET); sr=ev(0,swe.CALC_RISE); out=[]
        for n,p in (('Venus',3),('Mars',4),('Jupiter',5),('Saturn',6)):
            out.append(f"{n} {swe.pheno_ut(ss,p,F)[4]:.1f} elong {swe.pheno_ut(ss,p,F)[2]:.0f} sets {(ev(p,swe.CALC_SET)-ss)*24:+.1f}h after sunset, rises {(ev(p,swe.CALC_RISE)-sr)*24:+.1f}h from sunrise")
        print(name,m,d,*out,sep='\n   ')
