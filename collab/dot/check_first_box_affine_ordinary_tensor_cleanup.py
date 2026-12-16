"""Finite projection cleanup and exact near-N corners (not a large-sieve test)."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

ps = (3, 5, 7, 11)
pts = list(product(*(range(p) for p in ps)))
center = lambda x, p: (x+p//2)%p-p//2
B = []
for p in ps:
    w = [F(center(v, p)**2-2*center(v, p), p) for v in range(p)]
    B.append([t-sum(w)/p for t in w])
assert all(not sum(w) for w in B)

def projection(table, indices):
    out = table
    for i in indices:
        new = {}
        for x in pts:
            avg = sum(out[x[:i]+(v,)+x[i+1:]] for v in range(ps[i]))/ps[i]
            new[x] = out[x]-avg
        out = new
    return out

full = {x:prod(B[i][v] for i,v in enumerate(x)) for x in pts}
assert projection(full, range(4)) == full
good = {x:full[x] if abs(center(x[0],ps[0])-center(x[1],ps[1])) > 1 and abs(center(x[2],ps[2])) > 1
        else F(0) for x in pts}
edge = {x:full[x] if abs(center(x[0],ps[0])-center(x[1],ps[1])) <= 1 else F(0) for x in pts}
vertex = {x:full[x] if abs(center(x[2],ps[2])) <= 1 else F(0) for x in pts}
intersection = {x:edge[x] if abs(center(x[2],ps[2])) <= 1 else F(0) for x in pts}
Cg, Ce, Cv, Ci = [projection(tab, range(4)) for tab in (good, edge, vertex, intersection)]
for x in pts:
    assert Cg[x] == full[x]-Ce[x]-Cv[x]+Ci[x]
for tab,Ptab in ((edge,Ce),(vertex,Cv),(intersection,Ci)):
    assert sum(w*w for w in Ptab.values()) <= sum(w*w for w in tab.values())
    assert projection(projection(tab,(0,1)),(2,3)) == Ptab

collinear = 0
for p,i in zip(ps, range(4)):
    for mk,v in product(range(-10,11),range(-5,6)):
        d,a=mk,mk*v
        exact=B[i][a*pow(d,-1,p)%p] if gcd(d,p)==1 else F(0)
        assert exact == (B[i][v%p] if mk%p else 0)
        collinear += 1
for eta in map(F,('1','.5','.07','.002')):
    V, V0 = F(27), F(27)/eta
    assert eta*V0 == V and eta**2*V0 <= V

worst = [F(-2)]*4
for z,s,q in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))):
    h,f,v=z+s+q-1,z+s-q,1-z-q
    g,dl=F('.2895'),F('.0025')
    np=F('1.5')*q+F('3.5')*s-z-1-2*g
    d0=h+2*s-g
    vals=(np+(dl-v)/2,s+h-f+2*dl-2*g,-f-v,(z-f)/2+d0-2*z-v)
    worst=[max(a,b) for a,b in zip(worst,vals)]
assert worst==list(map(F,('-.0470775','-.148815','-.17489','-.1327875')))
print(f'{len(pts)} projected IE points and {collinear} collinear extension checks')
print('Worst pair graph, connected, true line, artificial line: '+', '.join(str(float(a)) for a in worst))
