from halley_837_1145 import *
# altitude of a fixed place at dusk/dawn (Sun at -8 and -12) on the day; best dark altitude
def alt(ra,dec,J,lat,lon):
    H=(swe.sidtime(J)*15+lon-ra); return math.degrees(math.asin(math.sin(D(lat))*math.sin(D(dec))+math.cos(D(lat))*math.cos(D(dec))*math.cos(D(H))))
def run(n,y,m,d,lat,lon,stars):
    J0=jd(y,m,d,12,lon); T=[J0-0.5+k/288 for k in range(289*1)] ; T=[J0-.5+k/288 for k in range(288)]
    sun=[]
    for J in T:
        s=swe.calc_ut(J,swe.SUN,FLAGS|swe.FLG_EQUATORIAL)[0]; sun.append(alt(s[0],s[1],J,lat,lon))
    print(n,y,m,d)
    for nm,ra,dec in stars:
        p=star(ra,dec,J0); a=[alt(*p,J,lat,lon) for J in T]
        out=[]
        for lim in (-6,-10,-15): out.append('Sun<%d: best alt %.0f'%(lim,max(x for x,s in zip(a,sun) if s<lim)))
        print('   %-14s RA %.1f dec %.1f  %s'%(nm,p[0],p[1],'; '.join(out)))
TM=[('theta Pyx',140.37,-25.97),('alpha Pyx',130.90,-33.19),('gamma Pyx',132.63,-27.71),('epsilon Ant',142.31,-35.95),('iota Ant',164.2,-37.1)]
import sys
if __name__=='__main__':
    for dt in ((1065,8,1),(1065,9,11),(1065,9,25),(1065,10,10),(1065,5,20)):
        run('Tianmiao, Liao central capital lat 41.6',*dt,41.6,119.1,TM)
    run('below Dongjing',837,4,29,34.3,108.9,[('gam Gem',99.43,16.4),('xi Gem',101.32,12.9),('IC443',94.3,22.6),('eps Mon',95.9,4.6)])
    run('below Dongjing',837,5,21,34.3,108.9,[('gam Gem',99.43,16.4),('xi Gem',101.32,12.9),('IC443',94.3,22.6),('eps Mon',95.9,4.6)])
    run('Duanmen',837,6,17,34.3,108.9,[('nu Vir',176.46,6.5),('eta Vir',184.98,-.67)])
    run('Wei 1203',1203,7,28,30.3,120.2,[('mu1 Sco',252.97,-38),('lam Sco',263.4,-37.1)])
    run('Wei 1203',1203,8,6,30.3,120.2,[('mu1 Sco',252.97,-38),('lam Sco',263.4,-37.1)])
    run('Wei 1240',1240,8,17,30.3,120.2,[('mu1 Sco',252.97,-38),('lam Sco',263.4,-37.1)])
    run('Kang',1139,3,23,30.3,120.2,[('kap Vir',213.2,-10.3)])
    run('Lou',1138,6,20,30.3,120.2,[('bet Ari',28.66,20.8)])
    run('Nandou',1011,2,8,34.8,114.3,[('phi Sgr',281.4,-27)])
    run('Ji',1069,7,23,34.8,114.3,[('eps Sgr',276.0,-34.4)])
    run('Shuiwei',829,11,15,34.3,108.9,[('Shuiwei',114.9,1.9)])
