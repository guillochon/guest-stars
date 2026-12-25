"""Argelander's 1848-49 steps for Nova Ophiuchi (V841 Oph) turned into V. AN 28, 33 and 28, 393."""
import json, urllib.request, urllib.parse
def vt(src, idc, idv, cols):
    q = [('-source', src), (idc, idv)] + [('-out', c) for c in cols]
    u = 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?' + urllib.parse.urlencode(q)
    t = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script/1.0'}), timeout=40).read().decode()
    return [l.split('\t') for l in t.splitlines() if l and l[0] != '#'][3]
S = {k: float(vt('I/239/hip_main', 'HIP', h, ['Vmag'])[0]) for k, h in
     dict(nuSer=84880, a=82369, b=83962, c=82979, m=83032).items()}
S['n'] = 9.278-0.09*(10.017-9.278)  # TYC 5655-6 = HIP 83126 (the Hipparcos V of 8.94 has no color and is less sure)
print(S)
ab, bc, nua = (S['b']-S['a'])/6, (S['c']-S['b'])/5.8, (S['a']-S['nuSer'])/7
print('mag per step  nu-a %.3f  a-b %.3f  b-c %.3f' % (nua, ab, bc))
s = (S['c']-S['a'])/11.8
p = lambda d, *v: print(d, ' '.join('%.2f' % x for x in v), ' mean %.2f' % (sum(v)/len(v)))
p('1848 May 7-11 ', S['a']+2*s, S['b']-4*s)
p('1848 May 21-23 opera glass', S['b']+1.75*s); p('1848 May 21-23 comet seeker', S['b']+.5*s)
p('1848 Jun 4    ', S['b']+4*s, S['c']-1*s)
g = (S['n']-S['m'])/6.5; print('m-n: %.3f mag per step' % g)
p('1848 Oct 22', S['m']-g); p('1848 Oct 25', S['m']); p('1848 Oct 26', S['m']+.5*g)
p('1849 Mar 20', S['m']+4*g, S['n']-2*g); p('1849 Mar 28', S['m']+3.75*g, S['n']-3*g); p('1849 Apr 13', S['n']-2*g)
