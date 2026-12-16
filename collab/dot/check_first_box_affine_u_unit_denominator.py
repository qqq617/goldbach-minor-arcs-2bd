"""Finite unit pullback, double counting, and exact corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng=Random(20261216)
tests=0
for u,p in ((5,11),(7,13),(11,17),(13,19)):
    vals={v:F(v,p) for v in range(p)}
    def B(d,x):
        return vals[x*pow(d,-1,p)%p] if d%p else F(0)
    assert sum(B(u*u,-z) for z in range(p)) == sum(B(1,z) for z in range(p))
    assert sum(B(u*u,-z)**2 for z in range(p)) == sum(B(1,z)**2 for z in range(p))
    for _ in range(2000):
        d=rng.randint(-10**4,10**4) or 1
        x=rng.randint(-10**4,10**4)
        if x%u==0:
            continue
        rho=gcd(d,x)
        d0,z=d//rho,x//rho
        assert rho==gcd(u*u*d,x) and gcd(d0,z)==1 and u%p
        assert B(u*u*d,-x)==(B(u*u*d0,-z) if rho%p else 0)
        h,A=rng.randrange(1,u),rng.randrange(1,u)
        R=rng.randrange(1,4*u)
        S=rng.randrange(1,u)
        pairs=[(r,s) for r,s in product(range(R,2*R),range(1,S+1))
               if (h*r*z-A*s)%u==0]
        assert len(pairs) <= min(R,S*(1+R/u))
        tests+=1

wc=[F(-2)]*6
m0,r0=F('.0212'),F('.0243')
for z,s,q in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))):
    f,v=z+s-q,1-z-q
    g=F('.2895')
    vals=(-f,r0-f+2*s-2*g-v,m0-2*r0,m0-z-r0,
          2*s-2*g-v,3*s-2*z-g-v)
    wc=[max(a,b) for a,b in zip(wc,vals)]
assert wc==list(map(F,('-.02734','-.129515','-.0274','-.29305','-.12608','-.116395')))
print(f'{tests} affine unit-pullback and short-lock count checks')
print('Worst bounds: '+', '.join(str(float(v)) for v in wc))
