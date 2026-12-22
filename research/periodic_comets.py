"""Take four short-period comets back to 100 CE and ask whether the register has them.

12P/Pons-Brooks, 13P/Olbers, 23P/Brorsen-Metcalf and 273P/Pons-Gambart keep their dates to within weeks over many centuries. We start from
the elements of their earliest linked return (K. Kinoshita, https://jcometobs.web.fc2.com/), add the pull of the planets Venus to Neptune
(Swiss Ephemeris, built-in Moshier mode) and the comet's own jets (Marsden's law), and integrate backward: one nominal orbit and eight with
slightly different jets. Each return bright enough for the eye gives a window of dates. The test counts the windows that hold a dated comet of
the register, and compares with the same windows moved by 4 to 40 years.

Needs: pip install numpy scipy pyswisseph   (or  pip install -e .[ephemeris])
Run:   python research/periodic_comets.py        (some minutes on 12 cores, at low priority)
"""
import csv,math,os,re,time
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, swisseph as swe
from scipy.integrate import solve_ivp
from concurrent.futures import ProcessPoolExecutor
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K2=.01720209895**2; C=173.1446   # light, AU per day
PL=[(swe.VENUS,408523.72,4),(swe.EARTH,328900.56,4),(swe.MARS,3098703.6,6),(swe.JUPITER,1047.3486,20),(swe.SATURN,3497.898,20),(swe.URANUS,22902.98,40),(swe.NEPTUNE,19412.24,40)]
MS=1+1/6023600
GM=np.array([K2/m for _,m,_ in PL]); F=swe.FLG_MOSEPH|swe.FLG_HELCTR|swe.FLG_J2000|swe.FLG_XYZ|swe.FLG_SPEED|swe.FLG_NOABERR|swe.FLG_NOGDEFL|swe.FLG_TRUEPOS
T0,T1=1757000,2461500   # ~98 CE to 2027
def tables():
    return [np.array([swe.calc(float(t),b,F)[0] for t in range(T0,T1+h,h)]) for b,_,h in PL]
def init():
    global TB; TB=tables()
def planets(t):
    P=np.empty((7,3))
    for i,(_,_,h) in enumerate(PL):
        x=(t-T0)/h; k=int(x); u=x-k; a,b=TB[i][k],TB[i][k+1]; u2=u*u;u3=u2*u
        P[i]=(2*u3-3*u2+1)*a[:3]+(u3-2*u2+u)*h*a[3:]+(3*u2-2*u3)*b[:3]+(u3-u2)*h*b[3:]
    return P
def rhs(t,y,A1,A2):
    r=y[:3];v=y[3:];R2=r@r;R=math.sqrt(R2);p=planets(t);d=p-r
    acc=-K2*MS*r/(R2*R)+(GM/((d*d).sum(1)**1.5))@d-(GM/((p*p).sum(1)**1.5))@p
    if R<4:
        x=R/2.808; g=.111262*x**-2.15*(1+x**5.093)**-4.6142
        tr=v-(v@r)*r/R2; tr=tr/math.sqrt(tr@tr); acc=acc+g*(A1*r/R+A2*tr)
    return np.concatenate([v,acc])
def state(T,q,e,w,O,i,t):
    a=q/(1-e);n=math.sqrt(K2*MS/abs(a)**3);M=n*(t-T);E=M+ e*math.sin(M)
    for _ in range(100): E-=(E-e*math.sin(E)-M)/(1-e*math.cos(E))
    w,O,i=map(math.radians,(w,O,i));cw,sw,cO,sO,ci,si=math.cos(w),math.sin(w),math.cos(O),math.sin(O),math.cos(i),math.sin(i)
    P=np.array([cw*cO-sw*sO*ci,cw*sO+sw*cO*ci,sw*si]);Q=np.array([-sw*cO-cw*sO*ci,-sw*sO+cw*cO*ci,cw*si])
    b=a*math.sqrt(1-e*e);k=n/(1-e*math.cos(E))
    return np.concatenate([a*(math.cos(E)-e)*P+b*math.sin(E)*Q,-a*math.sin(E)*k*P+b*math.cos(E)*k*Q])
def elements(t,y):
    r,v=y[:3],y[3:];mu=K2*MS;R=math.sqrt(r@r);h=np.cross(r,v);ev=np.cross(v,h)/mu-r/R;e=math.sqrt(ev@ev);q=(h@h)/mu/(1+e)
    i=math.degrees(math.acos(h[2]/math.sqrt(h@h)));O=math.degrees(math.atan2(h[0],-h[1]))%360
    nn=np.array([-h[1],h[0],0]);w=math.degrees(math.acos(max(-1,min(1,(nn@ev)/math.sqrt(nn@nn)/e))));w=360-w if ev[2]<0 else w
    return [t,q,e,w,O,i]
def peri(t,y,*a): return y[:3]@y[3:]
peri.direction=-1   # going backward the comet reaches perihelion with r.v going + -> -, i.e. sign falls
def run(job):
    name,el,ep,A1,A2,tend,cl=job
    y=state(el[0],*el[1:],ep)
    s=solve_ivp(rhs,(ep,max(tend,T0+100)),y,method='DOP853',rtol=1e-10,atol=1e-13,args=(A1*1e-8,A2*1e-8),events=peri)
    return name,cl,A1,A2,[elements(t,y) for t,y in zip(s.t_events[0],s.y_events[0])]
def J(s):
    y,m,d=int(s[:4]),int(s[4:6]),float(s[6:]); return swe.julday(y,m,int(d),(d%1)*24,swe.GREG_CAL if y>1582 else swe.JUL_CAL)
# name: T, q, e, peri, node, incl, epoch, A1, A2, relative scatter of A2, scatter of period (days per orbit)
COM={'12P':('18120915.82987',.7771073,.9553174,199.28924,255.63897,73.95632,'18120830',.60,-.0270,.15),
'13P':('18150426.49552',1.2129084,.9317103,65.59079,86.03280,44.49801,'18150417',.54,.0645,.15),
'23P':('18470910.04730',.4879260,.9720883,129.34472,311.97364,19.14907,'18470916',.17,-.0533,.15),
'273P':('18270608.08143',.8079653,.9754193,20.05349,320.30002,136.40935,'18270613',0,0,0)}


# Brightness at 1 AU from Sun and Earth, and how fast it falls with distance from the Sun. That of 273P is a guess.
LIGHT = {'12P': (4.5, 12), '13P': (4.7, 12), '23P': (7.5, 10), '273P': (6.5, 10)}
LIMIT = 4.6
XF = swe.FLG_MOSEPH | swe.FLG_J2000 | swe.FLG_XYZ | swe.FLG_NOABERR | swe.FLG_TRUEPOS | swe.FLG_NOGDEFL
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
SEASONS = {'spring': (3.5, 6), 'summer': (6, 9), 'autumn': (9, 12), 'winter': (11.5, 14.5)}


def day(t):
    y, m, d, _ = swe.revjul(t, swe.GREG_CAL if t > 2299160 else swe.JUL_CAL)
    return f'{y}-{m:02}-{d:02}'


def year(t):
    y, m, d, _ = swe.revjul(t, swe.JUL_CAL)
    return y + (m - 1) / 12 + d / 365


def light(el, name, step=6):
    """(best magnitude, its date, distance from the Earth) and the dates when the eye could see the comet away from the Sun."""
    H, n = LIGHT[name]
    best, seen = None, []
    for k in range(-150, 181, step):
        t = el[0] + k
        s = np.array(swe.calc(t, swe.SUN, XF)[0][:3])
        y = state(*el, t)[:3]
        g = y + s
        r, d = np.linalg.norm(y), np.linalg.norm(g)
        if math.degrees(math.acos((g @ s) / d / np.linalg.norm(s))) > 18:
            m = H + 5 * math.log10(d) + n * math.log10(r)
            if best is None or m < best[0]:
                best = (m, t, d)
            if m < LIMIT + .6:
                seen.append(t)
    return best, seen


def span(r):
    """First and last date of a register entry, in years."""
    y, w = int(r['year']), r['when']
    m, d = [MONTHS.index(x) for x in re.findall('|'.join(MONTHS), w)], re.findall(r'[A-Z][a-z]{2} (\d+)', w)
    if m:
        a = y + m[0] / 12 + (int(d[0]) / 365 if d else 0)
        b = y + m[-1] / 12 + (int(d[-1]) / 365 if d else 1 / 12)
        return a, b if b >= a else b + 1
    for k, (a, b) in SEASONS.items():
        if k in w:
            return y + (a - 1) / 12, y + (b - 1) / 12
    return y, y + 1


def main():
    rng, jobs = np.random.default_rng(1), []
    for c, (T, q, e, w, O, i, ep, A1, A2, scatter) in COM.items():
        for k in range(9):
            z = rng.normal() if k else 0
            jobs.append((c, (J(T), q, e, w, O, i), J(ep), A1, A2 * (1 + scatter * z) if A2 else .02 * z, T0 + 100, k))
    with ProcessPoolExecutor(min(12, max(1, (os.cpu_count() or 2) - 2)), initializer=init) as ex:
        runs = list(ex.map(run, jobs))
    windows = []
    for c in COM:
        rr = [r for r in runs if r[0] == c]
        print(f'\n{c}: perihelion, earliest and latest of nine orbits, best magnitude, distance then')
        for k in range(min(len(r[4]) for r in rr)):
            ts = sorted(r[4][k][0] for r in rr)
            el = tuple(rr[0][4][k])
            if ts[-1] - ts[0] > 420 or not 110 < year(el[0]) < 1660:
                continue
            best, seen = light(el, c)
            print(f'  {day(el[0])}  {day(ts[0])} to {day(ts[-1])}  {best[0]:4.1f}  {best[2]:.2f} AU')
            if best[0] <= LIMIT and seen:
                windows.append((c, day(el[0]), year(min(seen) + ts[0] - el[0]), year(max(seen) + ts[-1] - el[0])))
    with open(os.path.join(ROOT, 'data', 'timeline.csv'), encoding='utf-8') as f:
        comets = [span(r) for r in csv.DictReader(f) if r['type'] == 'comet' and 100 < int(r['year']) < 1680]
    for label, S in (('dated comets', [s for s in comets if s[1] - s[0] < .35]), ('all comets', comets)):
        def hits(shift):
            return [w[:2] for w in windows if any(q >= w[2] + shift and p <= w[3] + shift for p, q in S)]
        moved = [len(hits(d)) for d in [*range(-40, -3), *range(4, 41)]]
        n = len(hits(0))
        print(f'\n{label}: {len(windows)} returns, {n} match, {sum(moved) / len(moved):.1f} by chance,'
              f' share of shifts that do as well {sum(x >= n for x in moved) / len(moved):.2f}')
        print('  ', hits(0))


if __name__ == '__main__':
    main()
