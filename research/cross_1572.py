"""Did SN 1572 make a cross with alpha, beta, gamma Cas? J2000 places, gnomonic projection about the crossing; proper motion ignored (under 0.1 deg)."""
from math import *
S={'SN':(0+25.3/60,64.14),'alpha':(0+40.51/60,56.537),'beta':(0+9.18/60,59.150),'gamma':(0+56.71/60,60.717),'delta':(1+25.82/60,60.235),'kappa':(0+33.0/60,62.932),'eps':(1+54.4/60,63.67),'eta':(0+49.1/60,57.816)}
def xy(n,a0=radians(8.3),d0=radians(60.0)):
    a,d=radians(S[n][0]*15),radians(S[n][1]); c=sin(d0)*sin(d)+cos(d0)*cos(d)*cos(a-a0)
    return degrees(-cos(d)*sin(a-a0)/c),degrees((cos(d0)*sin(d)-sin(d0)*cos(d)*cos(a-a0))/c)
P={n:xy(n) for n in S}
def cross(a,b,c,d):
    (x1,y1),(x2,y2),(x3,y3),(x4,y4)=P[a],P[b],P[c],P[d]; D=(x2-x1)*(y4-y3)-(y2-y1)*(x4-x3)
    t=((x3-x1)*(y4-y3)-(y3-y1)*(x4-x3))/D; u=((x3-x1)*(y2-y1)-(y3-y1)*(x2-x1))/D
    A=degrees(atan2(y2-y1,x2-x1)-atan2(y4-y3,x4-x3))%180
    return dict(lines=f'{a}-{b} x {c}-{d}',len1=round(hypot(x2-x1,y2-y1),1),len2=round(hypot(x4-x3,y4-y3),1),at1=round(t,2),at2=round(u,2),angle=round(A))
print({k:(round(v[0],1),round(v[1],1)) for k,v in P.items()}); print(cross('SN','alpha','beta','gamma'))
