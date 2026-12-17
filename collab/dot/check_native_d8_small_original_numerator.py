#!/usr/bin/env python3
"""Finite affine-line/B0 normalization checks and exact scale corners."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
cases=0
# Small analogue SY<p u and pR, including right nonunits.
for p,u,R,S,Y in ((11,13,16,13,2),(17,19,24,17,4),(23,17,25,23,4)):
    for m in (u,R):
        assert 4*S*Y < p*m
        for a,l in product(range(-Y,Y+1),range(m)):
            pts=[(q,n) for q in range(S,2*S+1) for n in range(-Y,Y+1)
                 if n and gcd(q,n)==1 and (n-a*q)%p==0 and (n-l*p*q)%m==0]
            assert len(pts)<=1
            cases+=1
# Exact centered line integral for Gaussian-free polynomial model via
# orthogonality of the -pq v xi factor: the only accepted residue of n is pq xi.
for c,p,q in ((35,11,13),(77,13,17)):
    assert gcd(c,p*q)==1
    for n,x in product(range(-2*c,2*c+1),range(c)):
        assert ((n*pow(p*q,-1,c)-x)%c==0)==((n-p*q*x)%c==0)
        cases+=1
best=[None,None]
for z,s,q in product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))):
    h=z+s+q-1
    vals=(z-s+Q(".0053"),2*h-s+Q(".0106"))
    best=[v if b is None else max(v,b)for v,b in zip(vals,best)]
assert best==[Q("-.00454"),Q(".015885")]
print(cases,"lattice/residue checks; exact worst exponents",*[float(x)for x in best])
