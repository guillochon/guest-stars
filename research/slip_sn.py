# reverse test: known supernovae against every lone record a whole number of cycles away; and duplicates with the same cyclic day at any offset
from slip60 import *
import statistics as st
# name: year, months visible as solar-longitude window (first record to end, at most a year), place words of the record and its neighbours
SN={185:((250,75),'Nanmen Tianji Kulou'),386:((10,110),'Nandou Dou Ji'),393:((340,200),'Wei Ji Fang Xin Scorpius'),1006:((35,400),'Di Qiguan Kulou Kang Fang Libra'),1054:((100,460),'Tianguan Bi Zi Dongjing Taurus Wuche'),1181:((135,315),'Chuanshe Huagai Wangliang Kui Gedao Cassiopeia'),1572:((225,585),'Gedao Cexing Wangliang Kui Dongbi Cassiopeia'),1604:((197,560),'Wei Tianjiang Ji Ophiuchus Scorpius Sagittarius')}
ty=('comet','nova','uncertain','meteor','sky')
def inwin(s,w):
    if not s: return False
    a,b=w; L=b-a if b>a else b-a+360
    d=(s[0]-a)%360
    return d<=L+10 or d>=350 or d+s[1]>=360
def scan(offs,show=False):
    n=0
    for N,(w,p) in SN.items():
        P=set(p.split())
        for o in offs:
            for add in((0,1) if (w[1]>360 or w[1]<w[0]) else (0,)):
                for r in by.get(N+o+add,[]):
                    t=set(re.findall(r'[A-ZÀ-Ý]\w+',r['title']+' '+re.split('Hasegawa|Stephenson|Pingré|Europe',r['detail'])[0]))
                    if r['type'] in ty and r['type']!='supernova' and inwin(r['s'],w) and P&t:
                        n+=1
                        if show: print(N,'%+d'%o,r['year'],r['when'],r['type'],r['cultures'][:14],'|',r['title'],'|',' '.join(P&t),'|',r['detail'][:170])
    return n
C=[scan((k,-k,2*k,-2*k,3*k,-3*k)) for k in range(35,90) if k not in(60,)]
print('control mean %.1f sd %.1f; found'%(st.mean(C),st.pstdev(C)),scan((60,-60,120,-120,180,-180),True))
print('--- same cyclic day, season within 40 deg and a shared star name, any year offset; and same-year wrong month')
E2=[r for r in R if r['type'] in('nova','uncertain','supernova','comet') and r['s'] and r['s'][2]]
gen={'Moon','moon','Venus','Dipper','Ziwei','Taiwei'}
def pairs(sh=0):
    o=[]
    for i,a in enumerate(E2):
        for b in E2[i+1:]:
            if a['type']=='comet' and b['type']=='comet': continue
            dj=abs(a['s'][2]-b['s'][2])
            if dj and (dj+sh)%60==0 and (a['p']&b['p'])-gen and (close(a['s'],b['s'],35) or dj<800): o.append((a,b))
    return o
print('found',len(pairs()),'control (day shifted by 1..59) mean %.1f'%st.mean(len(pairs(k)) for k in range(1,60,3)))
for a,b in pairs(): print(a['year'],a['when'],a['type'],a['title'],'||',b['year'],b['when'],b['type'],b['title'],(a['p']&b['p'])-gen)
