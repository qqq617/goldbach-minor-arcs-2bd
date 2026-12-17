#!/usr/bin/env python3
"""Exact part: Gram repeated labels, genuine hit progression, endpoint powers."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random
rng=Random(61068)
checks=0
for _ in range(70):
    K=[[rng.randrange(-3,4)+1j*rng.randrange(-3,4) for p in range(5)] for x in range(7)]
    G=[[sum(K[x][p].conjugate()*K[x][q] for x in range(7)) for q in range(5)] for p in range(5)]
    repeated=sum(G[p][q]*G[q][s]*G[s][p] for p,q,s in product(range(5),repeat=3)
                 if len({p,q,s})<3)
    DG2=sum(G[p][p]*sum((G[p][q]*G[p][q].conjugate()) for q in range(5)) for p in range(5))
    D3=sum(G[p][p]**3 for p in range(5))
    assert repeated == 3*DG2-2*D3
    assert repeated.real>=0
    checks+=1
for u,r,p,A in ((11,17,19,20),(17,23,29,32),(23,31,37,42)):
    c=u*r
    assert gcd(A,c)==1 and gcd(p,c)==1
    for g,d,h in product(range(1,5),range(2,2*u),range(-4*c,4*c+1,7)):
        if gcd(c,d)>1 or (u-d)%g or d==u: continue
        x=A*g*pow(d,-1,c)%c
        if (p*h-x)%c: continue
        k=(d*p*h-A*g)//c
        assert d*p*h==A*g+c*k and A*g+c*k!=0
        assert k%p==(-A*g*pow(c,-1,p))%p
        checks+=1
corner=max(2*(z+s-q)+3*(z+s+q-1)-2*s
           for z,s,q in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),
                                map(F,('.5624','.5625'))))
assert corner==F('-.086695')
print(checks,'exact local checks; worst diagonal exponent',float(corner))
