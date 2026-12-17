#!/usr/bin/env python3
"""Heavy/short lattice shell interpolation and the widened ratio endpoints."""
from fractions import Fraction as F
from itertools import product

checks=0
for V,rho,z in product((8,17,31,79),range(1,9),range(1,25)):
    lhs=min(F(V**4,z),F(V**3*rho*z))
    assert lhs*lhs<=V**7*rho
    checks+=1

t=F('.0618')
out=[F(-10)]*5
for q,n,p in product(map(F,('.5624','.5625')),
                     map(F,('.28995','.29005')),
                     map(F,('.262265','.26306'))):
    sigma,f=q-p,n-p
    h=2*q+f-1
    assert 2*sigma-t>F('.470') and h+t+f<n and t<h
    at_zero=None
    for w in (F(0),f):
        start=h-(sigma+f)/2-2*w
        raw=(w+sigma+2*t-p-n/2,
             2*w+2*h+2*t-p-n/2,
             3*w/2+sigma/2+h+2*t-p-n/2,
             w+h+2*t-p-n/2,
             w+2*h-n)
        vals=[start+x/2 for x in raw]
        if w==0:
            at_zero=vals
        else:
            assert all(y<x for x,y in zip(at_zero,vals))
        out=[max(x,y) for x,y in zip(out,vals)]
assert out==list(map(F,('-.0029525','-.000285','-.00161875','-.0766775','-.003465')))
print(f"{checks} exact shell interpolations")
print("16 correlated corners:",", ".join(f"{float(x):.8f}" for x in out))
