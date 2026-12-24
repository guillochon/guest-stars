import sys
import math, swisseph as swe
from ephemeris import FLAGS, jd
sys.stdout.reconfigure(encoding='utf8')
D=math.radians
def prec(v,J):          # J2000 -> mean equator of date (Lieske 1977)
    T=(J-2451545)/36525
    ze=D((2306.2181*T+.30188*T*T+.017998*T**3)/3600);z=D((2306.2181*T+1.09468*T*T+.018203*T**3)/3600);th=D((2004.3109*T-.42665*T*T-.041833*T**3)/3600)
    x,y,w=v
    x,y=x*math.cos(ze)-y*math.sin(ze),x*math.sin(ze)+y*math.cos(ze)
    x,w=x*math.cos(th)-w*math.sin(th),x*math.sin(th)+w*math.cos(th)
    return x*math.cos(z)-y*math.sin(z),x*math.sin(z)+y*math.cos(z),w
def rd(v): 
    r=math.dist(v,(0,0,0)); return math.degrees(math.atan2(v[1],v[0]))%360,math.degrees(math.asin(v[2]/r))
def star(ra,dec,J,pmra=0,pmde=0):
    t=(J-2451545)/365.25; dec2=dec+pmde*t/3.6e6; ra2=ra+pmra*t/3.6e6/math.cos(D(dec))
    a,d=D(ra2),D(dec2); return rd(prec((math.cos(d)*math.cos(a),math.cos(d)*math.sin(a),math.sin(d)),J))
def sep(p,q): return math.degrees(math.acos(max(-1,min(1,math.sin(D(p[1]))*math.sin(D(q[1]))+math.cos(D(p[1]))*math.cos(D(q[1]))*math.cos(D(p[0]-q[0]))))))
def comet(J,T,q,e,w,O,i):
    dt=J-T
    for _ in range(2):
        a=q/(1-e); M=.01720209895*dt/a**1.5; E=M if abs(M)>.1 else (6*M)**(1/3) if M>=0 else -(-6*M)**(1/3)
        for k in range(60): E-=(E-e*math.sin(E)-M)/(1-e*math.cos(E))
        nu=2*math.atan2(math.sqrt(1+e)*math.sin(E/2),math.sqrt(1-e)*math.cos(E/2)); r=a*(1-e*math.cos(E))
        u=nu+D(w);o=D(O+.6982);I=D(i)
        x=r*(math.cos(o)*math.cos(u)-math.sin(o)*math.sin(u)*math.cos(I));y=r*(math.sin(o)*math.cos(u)+math.cos(o)*math.sin(u)*math.cos(I));z=r*math.sin(u)*math.sin(I)
        eps=D(23.4392911); X=(x,y*math.cos(eps)-z*math.sin(eps),y*math.sin(eps)+z*math.cos(eps))
        s=swe.calc_ut(J,swe.SUN,(FLAGS&~swe.FLG_SPEED)|swe.FLG_J2000|swe.FLG_EQUATORIAL|swe.FLG_XYZ|swe.FLG_NONUT)[0]
        g=[X[k]+s[k] for k in range(3)]; de=math.dist(g,(0,0,0)); dt=J-T-de*.00577552
    ss=prec(s[:3],J); return rd(prec(g,J)),r,de,sep(rd(prec(g,J)),rd(ss)),(rd(prec(g,J))[0]-rd(ss)[0]+180)%360-180
if __name__=='__main__':
    H837=(swe.julday(837,2,28,.27*24,0),.5823182,.9678055,100.08403,44.21516,163.44258)
    H1145=(swe.julday(1145,4,18,.56*24,0),.5747921,.9687853,103.68573,48.33830,163.22004)
    J=jd(837,5,3,20,109)
    print('Stars 837:',{n:tuple(round(x,1) for x in star(a,d,J)) for n,a,d in [('Regulus',152.09,11.97),('nu Vir (Pingxing)',176.46,6.53),('xi Vir',176.32,8.26),('beta Vir',177.67,1.76),('eta Vir',184.98,-.67),('nu1 Hya Zhang',148,-14.8),('alp Crt Yi',164.94,-18.30),('mu Gem Dongjing',95.74,22.51)]})
    for lab,H,days in (('837',H837,[(4,6),(4,8),(4,9),(4,11),(4,13),(4,17),(4,21),(4,28),(4,29),(5,3),(5,10),(5,21),(6,5),(6,20),(6,26),(7,5),(7,17)]),('1145',H1145,[(4,26),(5,14),(5,20),(6,3),(6,14),(6,22),(6,27),(7,1),(7,9)])):
        print(lab)
        for m,d in days:
            J=jd(int(lab),m,d,20 if lab=='1145' or (m,d)>(4,11) else 4,109)
            p,r,de,el,dr=comet(J,*H); print('  %d-%02d RA %.1f (%.2fh) dec %.1f r %.2f delta %.2f elong %.0f%s  m~%.1f'%(m,d,p[0],p[0]/15,p[1],r,de,el,'E' if dr>0 else 'W',4+5*math.log10(de)+9*math.log10(r)))
