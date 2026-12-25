"""Schoenfeld's step comparisons of T CrB, 1866-1875, on the scale of modern V.

The notes are printed in Veroeffentlichungen der Grossherzoglichen Sternwarte zu Heidelberg 1 (1900), pp. 70-72 and 265;
tcrb_schonfeld.txt is our typed copy. Usage: python research/tcrb_schonfeld.py [nights.csv]
V = VT - 0.090 (BT - VT), Tycho-2, for the comparison stars. T is placed between two stars in proportion to the steps."""
import sys,statistics as st,csv
from pathlib import Path
from collections import defaultdict
TY={'m':(11.198,9.924),'l':(10.452,9.327),'n':(11.264,10.597),'g':(9.754,7.961),'h':(8.402,7.937),'e':(7.890,6.681),'k':(9.487,8.318),'f':(8.058,7.188)}
V={k:v-.09*(b-v) for k,(b,v) in TY.items()}
R=[];mode=None
def add(d,lo,a,hi,b): R.append((d,lo,a,hi,b))
for L in open(Path(__file__).with_name("tcrb_schonfeld.txt"),encoding="utf-8"):
    L=L.split('#')[0].strip()
    if not L: continue
    if L[0]=='@': mode=L[1:]; continue
    p=L.split(None,2) if mode else L.split()
    if not mode:
        d='%s-%02d-%02d'%(p[0],int(p[1]),int(p[2])); lo=hi=a=b=None
        for t in p[3:]:
            s,n=t[1],float(t[2:]); 
            if t[0]=='>': lo,a=s,n
            else: hi,b=s,n
        add(d,lo,a,hi,b)
    else:
        for e in p[2].split(';'):
            q=e.split(); d='%s-%02d-%02d'%(p[0],int(p[1]),int(q[0]))
            if mode.startswith('eq'): add(d,q[1],0,None,None)
            else: add(d,'m' if mode=='ml' else 'n',float(q[1]),'l' if mode=='ml' else 'm',float(q[2]))
R.sort()
# size of one step, from the nights with two stars
S=defaultdict(list)
for d,lo,a,hi,b in R:
    if lo and hi: S[lo+hi].append(a+b)
STEP={}
print('comparison stars, V:',{k:round(v,2) for k,v in V.items()})
for k,v in S.items():
    STEP[k]=(V[k[0]]-V[k[1]])/st.mean(v); print(k,len(v),'steps between',round(st.mean(v),2),'+-',round(st.pstdev(v),2),'one step = %.3f mag'%STEP[k])
one=st.median([STEP[k] for k in STEP if len(S[k])>5]); print('typical step',round(one,3))
O=[]
for d,lo,a,hi,b in R:
    if lo and hi: m=V[lo]-(V[lo]-V[hi])*a/(a+b) if a+b else (V[lo]+V[hi])/2
    else: m=V[lo]-a*one
    O.append((d,round(m,2),lo or '',a,hi or '',b if b is not None else ''))
if len(sys.argv)>1: csv.writer(open(sys.argv[1],'w',newline='')).writerows([('date','V','fainter star','steps','brighter star','steps')]+O)
print(len(O),'estimates on',len({o[0] for o in O}),'nights')
def show(key):
    G=defaultdict(list)
    for o in O: G[key(o[0])].append(o[1])
    for k,v in sorted(G.items()): print(k,len(v),'%.2f'%st.mean(v),'sd %.2f'%(st.stdev(v) if len(v)>1 else 0))
show(lambda d:d[:4]); print(); show(lambda d:d[:7] if d<'1868' else d[:4]+(' a' if d[5:7]<'07' else ' b'))
# by the pair of stars, where both pairs were in use
for k in('ml','nm','nl'): 
    v=[o[1] for o in O if o[2]+o[4]==k and '1870-04'<=o[0]<='1871-11']
    if v: print(k,len(v),'%.2f'%st.mean(v))
