"""How close must one comet pass to stand beside Zongzheng on 30 Jul and 2 Aug 1461 and be in the dawn sky on 5 Aug?
Straight-line pass by the Earth at parabolic speed; all directions; closest approach 0.005-0.3 AU."""
import numpy as np,math
D=math.pi/180; rng=np.random.default_rng(2); n=6_000_000
lon=(139.0-1.397*-0+7.5)  # Sun, 2 Aug 1461 Julian, J2000 longitude about 146.5
E=np.array([-math.cos(lon*D),-math.sin(lon*D),0]); VE=0.0172*np.array([math.sin(lon*D),-math.cos(lon*D),0])
def rnd(n): z=rng.uniform(-1,1,n);p=rng.uniform(0,2*np.pi,n);s=np.sqrt(1-z*z);return np.c_[s*np.cos(p),s*np.sin(p),z]
V=rnd(n)*0.02433-VE; v=np.linalg.norm(V,axis=1)
r=rnd(n); r-= (np.sum(r*V,1)/v**2)[:,None]*V; r/=np.linalg.norm(r,axis=1)[:,None]
d=rng.uniform(.002,.3,n); tp=rng.uniform(-2,6,n)   # days after 30.55 Jul
Z=np.array([math.cos(27*D)*math.cos(265.6*D),math.cos(27*D)*math.sin(265.6*D),math.sin(27*D)]); sunv=-E
def at(t): P=r*d[:,None]+V*(t-tp)[:,None]; return P/np.linalg.norm(P,axis=1)[:,None]
a=np.arccos(np.clip(at(0)@Z,-1,1))/D; b=np.arccos(np.clip(at(3)@Z,-1,1))/D
for R in (4,8,12):
    m=(a<R)&(b<R); P=at(5.3)[m]; l=np.arctan2(P[:,1],P[:,0])/D%360; el=(l-lon+180)%360-180; la=np.arcsin(P[:,2])/D
    ok=(el<-12)&(el>-110)&(abs(la)<45); dd=d[m][ok]
    print('within %d deg both nights: %d; then in the dawn sky 5 Aug: %d; closest approach (AU) %s'%(R,m.sum(),ok.sum(), np.round(np.percentile(dd,[0,50,100]),3) if ok.any() else '-'))
