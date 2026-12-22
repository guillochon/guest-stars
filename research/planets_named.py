"""Where the planets stood for three texts: the "new star" over Prague (1131, 1136, 1137) and Venus "by day" in 117.

Low-precision geocentric longitudes of the date (JPL approximate elements, good to a fraction of a degree); Julian dates.
In brackets: degrees east (+, evening) or west (-, morning) of the Sun. Run: python research/planets_named.py
"""
import math
E={ # a,e,I,L,peri,node and rates/century
'Me':(0.38709843,0.20563661,7.00559432,252.25166724,77.45771895,48.33961819,0,0.00002123,-0.00590158,149472.67486623,0.15940013,-0.12214182),
'Ve':(0.72332102,0.00676399,3.39777545,181.97970850,131.76755713,76.67261496,-0.00000026,-0.00005107,0.00043494,58517.81560260,0.05679648,-0.27274174),
'Ea':(1.00000018,0.01673163,-0.00054346,100.46691572,102.93005885,-5.11260389,-0.00000003,-0.00003661,-0.01337178,35999.37306329,0.31795260,-0.24123856),
'Ma':(1.52371243,0.09336511,1.85181869,-4.56813164,-23.91744784,49.71320984,0.00000097,0.00009149,-0.00724757,19140.29934243,0.45223625,-0.26852431),
'Ju':(5.20248019,0.04853590,1.29861416,34.33479152,14.27495244,100.29282654,-0.00002864,0.00018026,-0.00322699,3034.90371757,0.18199196,0.13024619),
'Sa':(9.54149883,0.05550825,2.49424102,50.07571329,92.86136063,113.63998702,-0.00003065,-0.00032044,0.00451969,1222.11494724,0.54179478,-0.25015002)}
T5={'Ju':(-0.00012452,0.06064060,-0.35635438,38.35125),'Sa':(0.00025899,-0.13434469,0.87320147,38.35125)}
def pos(p,T):
    v=E[p];a,e,I,L,w,O=[v[i]+v[i+6]*T for i in range(6)]
    M=L-w
    if p in T5:
        b,c,s,f=T5[p];M+=b*T*T+c*math.cos(math.radians(f*T))+s*math.sin(math.radians(f*T))
    M=math.radians((M+180)%360-180);x=M
    for _ in range(30): x=x-(x-e*math.sin(x)-M)/(1-e*math.cos(x))
    X=a*(math.cos(x)-e);Y=a*math.sqrt(1-e*e)*math.sin(x)
    o=math.radians(w-O);O=math.radians(O);I=math.radians(I)
    c,s,C,S,i,j=math.cos(o),math.sin(o),math.cos(O),math.sin(O),math.cos(I),math.sin(I)
    return ((c*C-s*S*i)*X+(-s*C-c*S*i)*Y,(c*S+s*C*i)*X+(-s*S+c*C*i)*Y,s*j*X+c*j*Y)
def jd(y,m,d):
    a=(14-m)//12;y=y+4800-a;m=m+12*a-3  # Julian calendar
    return d+(153*m+2)//5+365*y+y//4-32083
def show(y,m,d):
    T=(jd(y,m,d)-2451545)/36525;e=pos('Ea',T)
    prec=1.3969713*T
    lon=lambda p:(math.degrees(math.atan2(p[1],p[0]))+prec)%360
    sun=lon([-q for q in e]);out=[f'{y}-{m:02}-{d:02} sun {sun:5.1f}']
    for p in ('Me','Ve','Ma','Ju','Sa'):
        q=pos(p,T);l=lon([q[k]-e[k] for k in range(3)])
        out.append(f'{p} {l:5.1f} ({(l-sun+180)%360-180:+6.1f})')
    print('  '.join(out))
if __name__ == "__main__":
    for title, days in (("Prague", [(1131, 2, 22), (1131, 7, 25), (1131, 12, 26), (1132, 1, 12), (1136, 7, 16), (1136, 8, 5),
                                    (1136, 8, 20), (1136, 9, 15), (1137, 9, 11)]),
                        ("Venus by day, 117", [(117, 2, 21), (117, 3, 11), (117, 3, 31)])):
        print(title)
        for t in days:
            show(*t)
