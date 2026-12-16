from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

n = 0
for p0 in (5, 7, 11, 13):
    for d, c, v0 in product(range(-20, 21), range(-12, 13), range(p0)):
        if d % p0 == 0:
            continue
        a = v0*d+p0*c
        assert (gcd(d,a) == 1) == (gcd(d,c) == 1)
        assert a*pow(d,-1,p0) % p0 == v0
        n += 1
assert n == 33100
n = 0
for p0, p in product((5,7,11),(13,17,19)):
    local = {v:F(2*v-p+1) for v in range(p)}
    local[None] = F(0)
    for v0 in range(p0):
        im = [None if v is None else (v0+p0*v)%p for v in local]
        assert set(im) == set(local) and sum(local[v] for v in im)==0
        assert sum(local[v]**2 for v in im)==sum(b*b for b in local.values())
        n += 1
    for D,A in ((13,21),(5,39),(17,12)):
        assert F(D*A,p0)*F(1,D)*F(p0,A)==1
assert n == 69
labels = list(product(range(3),repeat=3))
for j in range(1,7):
    b = {x:complex((i+3*j)%7-3,(2*i+j)%9-4) for i,x in enumerate(labels)}
    def gram(J):
        d = {}
        for x,k in b.items():
            key=tuple(x[i] for i in J)
            d[key]=d.get(key,0j)+k
        return sum((z*z.conjugate()).real for z in d.values())
    via = sum((-1)**(s+1)*gram(J) for s in (1,2,3) for J in combinations(range(3),s))
    direct = sum((b[x]*b[y].conjugate()).real for x,y in product(labels,repeat=2) if any(a==c for a,c in zip(x,y)))
    assert via==direct
mx={}
for z,s,q,g in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625')),map(F,('.2895','.29010'))):
    p=q-s; h=z+s+q-1; v=s-h; U=h+5*s-2*g
    assert 3*s<U<4*s and 2*v>z>v
    E={1:(p-z)/2+U-F('4.5')*s+F('1.5')*v,2:p/2+U/2-F('2.5')*s+v/2,3:p/2+U/2-F('3.5')*s+2*v}
    assert all(e<F('-.006') for e in E.values())
    E['full-crude']=E[1]+s/2
    for k,e in E.items():
        mx[k]=max(mx.get(k,-1),e)
expected={1:'-.068765',2:'-.00825',3:'-.086715','full-crude':'+.0813275'}
assert mx=={k:F(v) for k,v in expected.items()}
print('33100 primitive line positions; 69 full projective means; 6 shared IE tests; corners:',expected)
