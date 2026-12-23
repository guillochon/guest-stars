# Do guest-star records repeat 60 or 120 years later or earlier (wrong cycle, same cyclic year)? Season, place and cyclic day, against other offsets.
import csv,re,sys
import swisseph as swe
MO='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(); SE={'spring':(35,130),'summer':(125,220),'autumn':(215,315),'winter':(305,400)}
EA=re.compile('China|Korea|Japan|Vietnam|Ryukyu')
R=[r for r in csv.DictReader(open('data/timeline.csv',encoding='utf8')) if EA.search(r['cultures']) and 1<=int(r['year'])<=1960]
PL='''Dizuo Xuanyuan Hu Tianshi Yulin Taiwei Ziwei Zigong Dipper Beidou Nanmen Nandou Bi Mao Wei Dongjing Shen Yi Gedao Shuiwei Duanmen Pingxing Tianyue Di Qiguan Tianguan Nanhe Beihe Tiancang Tianmiao Ji Yingshi Dongbi Lou Kang Qigong Chuanshe Kui Huagai Wangliang Niandao Zongzheng Zongren Tianjiu Fang Xin Jiao Zhen Zhang Liu Gui Yugui Niu Qianniu Nü Xu Shi Tianjin Tianjiang Tianyuan Hegu Santai Zhongtai Shangtai Wenchang Wuche Juanshe Daling Tianchuan Zhinü Dajiao Sheti Tengshe Leibi Nanji Canopus Langhu Lang Junshi Tianjun Zi Qixing Changsha Guansuo Hebi Beiji Cexing Sangong Wudizuo Langwei Xuanyuan Jiuzhou Tianlang Tianji Tianhun Tianlin Moon moon Venus Libra Scorpius Sagittarius Capricornus Aquarius Pisces Aries Taurus Gemini Cancer Leo Virgo Cassiopeia Andromeda Pegasus Auriga Perseus Orion Hydra Ophiuchus Corvus Crater Bootes Draco Cygnus Cetus Eridanus Hercules Lyra Aquila Centaurus'''.split()
def season(r):
    w=r['when'].lower(); m=re.findall(r'(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*(\d+)?',w); y=int(r['year'])
    if m:
        g=1 if y>=1583 else 0
        def d(i,x,last=False):
            j=swe.julday(y,MO.index(i.capitalize())+1,int(x) if x else (28 if last else 1),12,g)
            s=swe.calc_ut(j,0,swe.FLG_MOSEPH)[0][0]; return s,j
        a,ja=d(*m[0]); b,jb=d(*m[-1],last=True)
        exact=bool(m[0][1]) and len(m)==1
        if len(m)==1 and not m[0][1]: pass
        if jb<ja: b+=0
        return a,(b-a)%360 if (b-a)%360<200 else 0,int(ja+.5) if exact else None
    for k,(a,b) in SE.items():
        if k in w: return (a-80)%360,b-a,None
def places(r):
    t=r['title']+' '+re.split('Hasegawa|Stephenson|Pingré|Europe',r['detail'])[0]
    return {p for p in PL if re.search(r'\b'+p+r'\b',t)}
for r in R: r['s']=season(r); r['p']=places(r); r['y']=int(r['year'])
def close(a,b,tol=12):
    if not a or not b: return False
    d=(b[0]-a[0]+180)%360-180
    return -b[1]-tol<=d<=a[1]+tol
by={}
for r in R: by.setdefault(r['y'],[]).append(r)
T=[r for r in R if r['type'] in('nova','uncertain','supernova')]
POOL=('comet','nova','uncertain','supernova')
def run(off,pool=POOL):
    o=[]
    for r in T:
        for q in by.get(r['y']+off,[]):
            if q['type'] in pool and q is not r and close(r['s'],q['s']): o.append((r,q))
    return o
if __name__=='__main__':
    print('targets',len(T),'with a season',sum(1 for r in T if r['s']))
    import statistics as st
    ctl=[k for k in range(30,151) if k%60 and k not in(76,77,75)]
    def cnt(o): 
        P=[x for x in run(o)+run(-o)]
        return len(P),sum(1 for a,b in P if a['p']&b['p']),sum(1 for a,b in P if a['s'][2] and b['s'][2] and (a['s'][2]-b['s'][2])%60==0)
    C=[cnt(k) for k in ctl]
    for i,n in enumerate(('season','season+place','season+cyclic day')): print(n,'control mean %.2f sd %.2f max %d'%(st.mean(c[i] for c in C),st.pstdev([c[i] for c in C]),max(c[i] for c in C)),'| 60:',cnt(60)[i],' 120:',cnt(120)[i])
    seen=set()
    for o in(60,-60,120,-120):
        for a,b in run(o):
            k=tuple(sorted([(a['y'],a['title']),(b['y'],b['title'])]))
            if k in seen: continue
            seen.add(k); cy=a['s'][2] and b['s'][2] and (a['s'][2]-b['s'][2])%60==0
            print(('*' if a['p']&b['p'] else ' ')+('D' if cy else ' '),a['year'],a['when'],a['type'][:3],a['title'][:48],'||',b['year'],b['when'],b['type'][:3],b['title'][:48],'|',' '.join(a['p']&b['p']))
